"""Glyphbridge-FontLab-MCP - build glyphbridge_letter_pairs.json, the letter-pair tables of scan_kerning_collisions.

Counts adjacent letters inside words in 24 public-domain books from Project Gutenberg (every author died by 1955; DECISIONS.md,
2026-12-14). Only the counts are kept: no text of any book is written. The books are not downloaded by this script: fetch each
https://www.gutenberg.org/cache/epub/<N>/pg<N>.txt into one folder yourself, then run

    python -I scripts/build_letter_pairs.py <folder with pg<N>.txt files> glyphbridge_letter_pairs.json

Method (research R6 2902-2905, topics/spacing.md section 10): Gutenberg's header and licence text are left out (the text between
the "*** START OF" and "*** END OF" lines is counted); a word is a run of letters; Roman numerals (words of two or more of
I V X L C D M only, all capitals) are skipped, since chapter headings inflated capital pairs (R6b). "as_written" counts each pair
as it appears; "folded" counts its lower-case form, which stands for text set in capitals.
"""
import json
import re
import sys
from collections import Counter

BOOKS = {
    "en": [(1342, "Pride and Prejudice", "Jane Austen", 1817), (2701, "Moby Dick", "Herman Melville", 1891),
           (98, "A Tale of Two Cities", "Charles Dickens", 1870), (1661, "The Adventures of Sherlock Holmes", "Arthur Conan Doyle", 1930),
           (84, "Frankenstein", "Mary Shelley", 1851)],
    "fr": [(17489, "Les misérables, tome I", "Victor Hugo", 1885), (4650, "Candide", "Voltaire", 1778),
           (5711, "Germinal", "Émile Zola", 1902), (14155, "Madame Bovary", "Gustave Flaubert", 1880)],
    "de": [(22367, "Die Verwandlung", "Franz Kafka", 1924), (2229, "Faust I", "Johann Wolfgang von Goethe", 1832),
           (69327, "Der Prozess", "Franz Kafka", 1924), (34811, "Buddenbrooks", "Thomas Mann", 1955),
           (5323, "Effi Briest", "Theodor Fontane", 1898), (18148, "Casanovas Heimfahrt", "Arthur Schnitzler", 1931)],
    "es": [(2000, "Don Quijote", "Miguel de Cervantes", 1616), (15725, "Doña Perfecta", "Benito Pérez Galdós", 1920),
           (26983, "Sangre y arena", "Vicente Blasco Ibáñez", 1928), (18005, "Los pazos de Ulloa", "Emilia Pardo Bazán", 1921)],
    "it": [(45334, "I promessi sposi", "Alessandro Manzoni", 1873), (1012, "La Divina Commedia", "Dante Alighieri", 1321),
           (52484, "Le avventure di Pinocchio", "Carlo Collodi", 1890), (43226, "Dopo il divorzio", "Grazia Deledda", 1936),
           (56775, "Un cavallo nella luna", "Luigi Pirandello", 1936)],
}
ROMAN = re.compile(r"^[IVXLCDM]{2,}$")


def body(text):
    a = re.search(r"\*\*\* ?START OF[^\n]*\n", text)
    b = re.search(r"\*\*\* ?END OF", text)
    return text[a.end() if a else 0: b.start() if b else len(text)]


def main(folder, out_path):
    out = {"about": "Letter pairs inside words, counted by scripts/build_letter_pairs.py from public-domain books of Project Gutenberg; "
                    "counts only, no text. Used by scan_kerning_collisions to tell likely from unlikely collisions.",
           "method": "as_written: each pair as it appears; folded: its lower-case form (text set in capitals); Roman numerals skipped",
           "languages": {}}
    for lang, books in BOOKS.items():
        asis, folded, total = Counter(), Counter(), 0
        for num, _title, _author, _died in books:
            text = body(open(f"{folder}/pg{num}.txt", encoding="utf-8", errors="replace").read())
            for word in re.findall(r"[^\W\d_]+", text):
                if ROMAN.match(word):
                    continue
                for a, b in zip(word, word[1:]):
                    asis[a + b] += 1
                    folded[(a + b).lower()] += 1
                    total += 1
        out["languages"][lang] = {
            "books": [{"gutenberg": n, "title": t, "author": a, "died": d} for n, t, a, d in books],
            "total": total, "as_written": dict(sorted(asis.items())), "folded": dict(sorted(folded.items()))}
        print(lang, total, len(asis), len(folded))
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, ensure_ascii=False, separators=(",", ":"), sort_keys=False)
        fh.write("\n")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
