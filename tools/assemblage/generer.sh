#!/usr/bin/env bash
# Régénère les figures puis les documents Word du dossier (dossier complet et documents séparés).
# Prérequis : python3 + python-docx, pandoc, node + playwright (Chromium), police Carlito.
set -euo pipefail
cd "$(dirname "$0")/../.."
TMP=$(mktemp -d)

# 1. Figures (HTML/SVG -> PNG haute résolution dans docs/figures)
(cd tools/figures && python3 gantt.py && python3 gestion.py && python3 technique.py && python3 flux.py && node rendu.mjs)

# 2. Dossier complet
python3 tools/assemblage/build.py
pandoc tools/assemblage/dossier.md -o "$TMP/dossier.docx" --reference-doc=tools/assemblage/khs-template.docx --toc-depth=3
# premier rendu pour relever la page de chaque figure, puis version finale avec la table des figures remplie
python3 tools/assemblage/finition.py "$TMP/dossier.docx" "$TMP/passe1.docx"
(cd "$TMP" && soffice --headless --convert-to pdf passe1.docx >/dev/null 2>&1)
python3 tools/assemblage/pages_figures.py "$TMP/passe1.pdf" "$TMP/pages.json"
PAGES_FIGURES="$TMP/pages.json" python3 tools/assemblage/finition.py "$TMP/dossier.docx" export/Dossier_de_mise_en_situation_Solaris_MOM-TECH.docx

# 3. Documents séparés
python3 tools/assemblage/build_subdocs.py
pandoc tools/assemblage/Presentation_des_societes_Solaris_MOM-TECH.md -o "$TMP/pres.docx" --reference-doc=tools/assemblage/khs-template.docx --toc-depth=3
python3 tools/assemblage/finition.py "$TMP/pres.docx" export/Presentation_des_societes_Solaris_MOM-TECH.docx \
  "Présentation des sociétés" "Client : Solaris · Prestataire : MOM-TECH"
pandoc tools/assemblage/Etude_cahier_des_charges_et_evaluation_du_besoin.md -o "$TMP/etude.docx" --reference-doc=tools/assemblage/khs-template.docx --toc-depth=3
python3 tools/assemblage/finition.py "$TMP/etude.docx" export/Etude_cahier_des_charges_et_evaluation_du_besoin.docx \
  "Étude du cahier des charges|et évaluation du besoin" "Évolution et sécurisation du système d'information de Solaris"
rm -rf "$TMP"
echo "Documents régénérés dans export/."
