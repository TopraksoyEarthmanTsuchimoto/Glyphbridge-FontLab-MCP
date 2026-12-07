# fontlab-window.ps1 v1: list, minimize, restore and maximize FontLab, and move its panels.
# Windows only: it uses Windows system calls (user32.dll) and has no macOS version.
# Acts on FontLab's windows from outside: no clicks or keystrokes inside FontLab,
# and nothing in the font changes. Usage (Windows PowerShell 5.1):
#   powershell -NoProfile -ExecutionPolicy Bypass -File scripts\fontlab-window.ps1 list
#   ... fontlab-window.ps1 minimize | restore | maximize
#   ... fontlab-window.ps1 move -Id <id from list> -X <screen x> -Y <screen y>
# list gives each window's id, kind (main, panel, dialog), state (minimized,
# maximized, normal), its rectangle on screen and its top-left corner in the image
# that capture-fontlab.ps1 makes now (image = screen - origin). Ids change
# between FontLab sessions: run list before move. minimize and restore never
# take focus. maximize of a window already maximized changed nothing, focus
# included (2026-12-07); whether it takes focus from a normal or minimized
# window is not tested. move changes neither size, stacking order nor focus,
# never moves the main window and refuses a position that is not wholly on the screen.
param(
  [Parameter(Position = 0)][ValidateSet("list", "minimize", "restore", "maximize", "move")][string]$Command = "list",
  [long]$Id = 0, [Nullable[int]]$X = $null, [Nullable[int]]$Y = $null
)

Add-Type @"
using System;
using System.Text;
using System.Collections.Generic;
using System.Runtime.InteropServices;
public static class FW {
  public delegate bool CB(IntPtr h, IntPtr l);
  [StructLayout(LayoutKind.Sequential)] public struct RECT { public int L, T, R, B; }
  [DllImport("user32.dll")] public static extern bool SetProcessDPIAware();
  [DllImport("user32.dll")] public static extern bool EnumWindows(CB cb, IntPtr l);
  [DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr h, out uint pid);
  [DllImport("user32.dll")] public static extern bool IsWindowVisible(IntPtr h);
  [DllImport("user32.dll")] public static extern bool IsIconic(IntPtr h);
  [DllImport("user32.dll")] public static extern bool IsZoomed(IntPtr h);
  [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr h, out RECT r);
  [DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr h, int cmd);
  [DllImport("user32.dll")] public static extern bool SetWindowPos(IntPtr h, IntPtr after, int x, int y, int cx, int cy, uint flags);
  [DllImport("user32.dll")] public static extern int GetSystemMetrics(int i);
  [DllImport("user32.dll", CharSet = CharSet.Unicode)] public static extern int GetClassName(IntPtr h, StringBuilder s, int n);
  // Visible top-level windows of one process, topmost first (EnumWindows order).
  public static List<IntPtr> OfProcess(uint pid) {
    var l = new List<IntPtr>();
    EnumWindows((h, x) => { uint p; GetWindowThreadProcessId(h, out p);
      if (p == pid && IsWindowVisible(h)) l.Add(h); return true; }, IntPtr.Zero);
    return l;
  }
  public static string ClassOf(IntPtr h) { var s = new StringBuilder(256); GetClassName(h, s, 256); return s.ToString(); }
}
"@
[FW]::SetProcessDPIAware() | Out-Null

$p = Get-Process | Where-Object { $_.ProcessName -like "FontLab*" -and $_.MainWindowHandle -ne 0 } | Select-Object -First 1
if (-not $p) { Write-Error "FontLab window not found"; exit 1 }
$main = $p.MainWindowHandle

function Get-Windows {
  # The main window first, then the others topmost first, as capture-fontlab.ps1 sees them.
  $hs = @($main) + @([FW]::OfProcess([uint32]$p.Id) | Where-Object { $_ -ne $main })
  foreach ($h in $hs) {
    $r = New-Object FW+RECT; [FW]::GetWindowRect($h, [ref]$r) | Out-Null
    $kind = if ($h -eq $main) { "main" } elseif ([FW]::ClassOf($h) -like "*ToolSaveBits") { "panel" } else { "dialog" }
    $state = if ([FW]::IsIconic($h)) { "minimized" } elseif ([FW]::IsZoomed($h)) { "maximized" } else { "normal" }
    [pscustomobject]@{ Id = [long]$h; Kind = $kind; State = $state; L = $r.L; T = $r.T; R = $r.R; B = $r.B }
  }
}

function Write-Windows($ws) {
  # Image origin: the top-left of the union of the windows a capture draws (not minimized).
  $shown = @($ws | Where-Object { $_.State -ne "minimized" })
  if ($shown.Count -gt 0) {
    $ox = [int]($shown | Measure-Object -Property L -Minimum).Minimum
    $oy = [int]($shown | Measure-Object -Property T -Minimum).Minimum
    "image origin on screen: $ox,$oy"
  } else { "image origin on screen: none (FontLab minimized; capture with -Restore)" }
  foreach ($w in $ws) {
    $img = if ($w.State -eq "minimized") { "-" } else { "$($w.L - $ox),$($w.T - $oy)" }
    "id=$($w.Id) kind=$($w.Kind) state=$($w.State) screen=$($w.L),$($w.T),$($w.R),$($w.B) size=$($w.R - $w.L)x$($w.B - $w.T) image=$img"
  }
}

switch ($Command) {
  "list" { Write-Windows (Get-Windows) }
  { $_ -in "minimize", "restore", "maximize" } {
    "before:"; Write-Windows (Get-Windows)
    $iconic = [FW]::IsIconic($main)
    if ($Command -eq "minimize") { [FW]::ShowWindow($main, 7) | Out-Null }      # SW_SHOWMINNOACTIVE
    elseif ($Command -eq "restore") {
      if ($iconic) { [FW]::ShowWindow($main, 4) | Out-Null }                   # SW_SHOWNOACTIVATE: previous size and place
      else { "not minimized: nothing to restore" }
    }
    else { [FW]::ShowWindow($main, 3) | Out-Null }                              # SW_MAXIMIZE
    Start-Sleep -Milliseconds 500
    "after:"; Write-Windows (Get-Windows)
  }
  "move" {
    if ($Id -eq 0 -or $null -eq $X -or $null -eq $Y) { Write-Error "move needs -Id, -X and -Y"; exit 3 }
    $ws = @(Get-Windows)
    $w = $ws | Where-Object { $_.Id -eq $Id } | Select-Object -First 1
    if (-not $w) { Write-Error "id $Id is not a visible FontLab window: run list"; exit 4 }
    if ($w.Kind -eq "main") { Write-Error "the main window is not moved"; exit 5 }
    $vx = [FW]::GetSystemMetrics(76); $vy = [FW]::GetSystemMetrics(77)
    $vw = [FW]::GetSystemMetrics(78); $vh = [FW]::GetSystemMetrics(79)
    $wd = $w.R - $w.L; $ht = $w.B - $w.T
    if ($X -lt $vx -or $Y -lt $vy -or ($X + $wd) -gt ($vx + $vw) -or ($Y + $ht) -gt ($vy + $vh)) {
      Write-Error "refused: $($wd)x$ht at $X,$Y is not wholly on the screen ($vx,$vy to $($vx + $vw),$($vy + $vh))"; exit 6
    }
    "before:"; Write-Windows $ws
    # SWP_NOSIZE 0x1 | SWP_NOZORDER 0x4 | SWP_NOACTIVATE 0x10
    $ok = [FW]::SetWindowPos([IntPtr]$Id, [IntPtr]::Zero, $X, $Y, 0, 0, 0x15)
    Start-Sleep -Milliseconds 300
    "moved=$ok"; "after:"; Write-Windows (Get-Windows)
  }
}
