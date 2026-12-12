#!/usr/bin/env python3
"""Relève la page de chaque légende « Figure n : » dans un PDF (rendu LibreOffice) et l'écrit en JSON.

Usage : python3 tools/assemblage/pages_figures.py <document.pdf> <sortie.json>
La dernière occurrence est retenue : la première est celle de la table des figures elle-même.
"""
import json
import re
import subprocess
import sys

pdf, sortie = sys.argv[1:3]
nb = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", pdf], capture_output=True, text=True).stdout).group(1))
pages = {}
for i in range(1, nb + 1):
    texte = subprocess.run(["pdftotext", "-f", str(i), "-l", str(i), "-layout", pdf, "-"], capture_output=True, text=True).stdout
    for m in re.finditer(r"^\s*Figure (\d+)\s*:", texte, re.M):
        pages[m.group(1)] = i
with open(sortie, "w", encoding="utf-8") as f:
    json.dump(pages, f)
print(f"{len(pages)} figures repérées")
