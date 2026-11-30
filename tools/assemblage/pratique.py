"""Mise en forme Word du dossier de pratique en entreprise (stage ARCHIA365).
Usage : python3 tools/assemblage/pratique.py <entree.docx> <sortie.docx>
Réutilise les styles du mémoire (finition.py) avec une page de garde et un en-tête propres au stage."""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import docx
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.shared import Pt, RGBColor
import finition as f


def page_de_garde(d):
    body = d.element.body
    titre = [p for p in d.paragraphs if p.style.name == "Title"][0]._p
    x = titre
    while x is not None:
        suivant = x.getnext()
        br = x.find(".//" + qn("w:br"))
        if x.tag == qn("w:p") and br is not None and br.get(qn("w:type")) == "page":
            break
        body.remove(x)
        x = suivant
    P = f.para
    blocs = [
        P("INSTITUT EUROPÉEN F2I", 11, True, f.GRIS, espace=40, avant=600),
        P("Titre RNCP de niveau 7 — Ingénieur Systèmes, Réseaux et Cybersécurité", 10.5, couleur=f.GRIS, avant=60),
        P("", avant=2400, filet=f.OR),
        P("DOSSIER DE PRATIQUE EN ENTREPRISE", 12.5, True, f.OR, espace=30, avant=240),
        P("Architecte cloud chez ARCHIA365", 27, True, f.MARINE, avant=200),
        P("Microsoft 365, SharePoint, Purview et Azure — protection des informations sensibles", 13, couleur=f.GRIS, avant=200, apres=240, filet=f.OR),
        P("Entreprise", 10, True, f.GRIS, avant=1300, espace=20),
        P("ARCHIA365 — formation aux certifications Microsoft, prestations cloud et IA, Paris", 12, couleur=f.MARINE, apres=200),
        P("Période", 10, True, f.GRIS, espace=20),
        P("Stage du 1er avril au 31 juillet 2026", 12, couleur=f.MARINE, apres=200),
        P("Tuteur", 10, True, f.GRIS, espace=20),
        P("M. Yengo Rodrigue, CEO", 12, couleur=f.MARINE, apres=200),
        P("Candidat", 10, True, f.GRIS, espace=20),
        P("NGONO MESSI Julien Joël", 12, couleur=f.MARINE),
        P("Session 2026", 10.5, couleur=f.GRIS, avant=800, italique=True),
    ]
    for b in blocs:
        x.addprevious(b)


def en_tete(d):
    s = d.sections[0]
    s.different_first_page_header_footer = True
    s.first_page_header.is_linked_to_previous = False
    s.first_page_footer.is_linked_to_previous = False
    h = s.header
    h.is_linked_to_previous = False
    p = h.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r = p.add_run("Dossier de pratique en entreprise — NGONO MESSI Julien Joël / ARCHIA365")
    r.font.size = Pt(8.5)
    r.font.color.rgb = RGBColor.from_string(f.GRIS)
    pPr = p._p.get_or_add_pPr()
    b = f.el("w:pBdr"); b.append(f.el("w:bottom", **{"w:val": "single", "w:sz": "4", "w:space": "4", "w:color": "BFBFBF"})); pPr.append(b)


def main(entree, sortie):
    d = docx.Document(entree)
    f.styles(d)
    f.alignements(d)
    f.tableaux(d)
    f.legendes(d)
    page_de_garde(d)
    en_tete(d)
    d.settings.element.append(f.el("w:updateFields", **{"w:val": "true"}))
    d.save(sortie)
    print(sortie)


if __name__ == "__main__":
    main(*sys.argv[1:3])
