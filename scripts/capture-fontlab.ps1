# capture-fontlab.ps1 v2: the main window plus FontLab's floating panels and dialogs.
# Windows only: it uses Windows system calls (user32.dll) and has no macOS version.
# Captures FontLab to a PNG: the main window plus every visible window of the
# FontLab process on top of it (floating panels such as OUTPUT, KERNING and
# CLASSES, and dialogs), each drawn with PrintWindow and composited in
# FontLab's own stacking order. No mouse moves, focus changes or keys, and
# other apps' windows never appear in the image, even where they cover FontLab.
# Windows cannot capture a minimized window: -Restore shows FontLab without
# taking focus, captures it and minimizes it again. Usage (Windows PowerShell 5.1):
#   powershell -NoProfile -ExecutionPolicy Bypass -File scripts\capture-fontlab.ps1 [-Out <png>] [-Restore]
param([string]$Out = "$env:TEMP\fontlab.png", [switch]$Restore)

Add-Type -AssemblyName System.Drawing
Add-Type @"
using System;
using System.Collections.Generic;
using System.Runtime.InteropServices;
public static class W {
  public delegate bool CB(IntPtr h, IntPtr l);
  [StructLayout(LayoutKind.Sequential)] public struct RECT { public int L, T, R, B; }
  [DllImport("user32.dll")] public static extern bool SetProcessDPIAware();
  [DllImport("user32.dll")] public static extern bool EnumWindows(CB cb, IntPtr l);
  [DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr h, out uint pid);
  [DllImport("user32.dll")] public static extern bool IsWindowVisible(IntPtr h);
  [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr h, out RECT r);
  [DllImport("user32.dll")] public static extern bool IsIconic(IntPtr h);
  [DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr h, int cmd);
  [DllImport("user32.dll")] public static extern bool PrintWindow(IntPtr h, IntPtr hdc, uint flags);
  // Visible top-level windows of one process, topmost first (EnumWindows order).
  public static List<IntPtr> OfProcess(uint pid) {
    var l = new List<IntPtr>();
    EnumWindows((h, x) => { uint p; GetWindowThreadProcessId(h, out p);
      if (p == pid && IsWindowVisible(h)) l.Add(h); return true; }, IntPtr.Zero);
    return l;
  }
}
"@
[W]::SetProcessDPIAware() | Out-Null

$p = Get-Process | Where-Object { $_.ProcessName -like "FontLab*" -and $_.MainWindowHandle -ne 0 } | Select-Object -First 1
if (-not $p) { Write-Error "FontLab window not found"; exit 1 }
$main = $p.MainWindowHandle
$wasMin = [W]::IsIconic($main)
if ($wasMin) {
  if (-not $Restore) { Write-Error "FontLab is minimized; run with -Restore"; exit 2 }
  [W]::ShowWindow($main, 4) | Out-Null   # 4 = SW_SHOWNOACTIVATE: restore without taking focus
  Start-Sleep -Milliseconds 800          # let Qt repaint
}

function Get-Rect($h) { $r = New-Object W+RECT; [W]::GetWindowRect($h, [ref]$r) | Out-Null; $r }
function Get-Shot($h, $r) {
  $bmp = New-Object System.Drawing.Bitmap ($r.R - $r.L), ($r.B - $r.T)
  $g = [System.Drawing.Graphics]::FromImage($bmp); $hdc = $g.GetHdc()
  $ok = [W]::PrintWindow($h, $hdc, 2)    # 2 = PW_RENDERFULLCONTENT
  $g.ReleaseHdc($hdc); $g.Dispose()
  if (-not $ok) { $bmp.Dispose(); return $null }
  $bmp
}

# Main window last in the list = drawn first; others on top, bottom-most first.
$wins = @([W]::OfProcess([uint32]$p.Id) | Where-Object { $_ -ne $main -and -not [W]::IsIconic($_) })
[array]::Reverse($wins)
$order = @($main) + $wins

# Canvas: the union of all rectangles, so a panel moved outside the main window is kept whole.
$items = foreach ($h in $order) { $r = Get-Rect $h; [pscustomobject]@{ H = $h; L = $r.L; T = $r.T; R = $r.R; B = $r.B } }
$minX = [int]($items | Measure-Object -Property L -Minimum).Minimum
$minY = [int]($items | Measure-Object -Property T -Minimum).Minimum
$maxX = [int]($items | Measure-Object -Property R -Maximum).Maximum
$maxY = [int]($items | Measure-Object -Property B -Maximum).Maximum

$canvas = New-Object System.Drawing.Bitmap ($maxX - $minX), ($maxY - $minY)
$cg = [System.Drawing.Graphics]::FromImage($canvas)
$cg.Clear([System.Drawing.Color]::FromArgb(40, 40, 40))
$drawn = 0; $failed = 0
foreach ($r in $items) {
  if (($r.R - $r.L) -le 0 -or ($r.B - $r.T) -le 0) { continue }
  $shot = Get-Shot $r.H $r
  if ($shot) { $cg.DrawImageUnscaled($shot, $r.L - $minX, $r.T - $minY); $shot.Dispose(); $drawn++ } else { $failed++ }
}
$cg.Dispose()
$canvas.Save($Out, [System.Drawing.Imaging.ImageFormat]::Png)
$size = "$($canvas.Width)x$($canvas.Height)"; $canvas.Dispose()
if ($wasMin) { [W]::ShowWindow($main, 7) | Out-Null }   # 7 = SW_SHOWMINNOACTIVE: minimize again
"saved $Out $size windows=$drawn failed=$failed"
