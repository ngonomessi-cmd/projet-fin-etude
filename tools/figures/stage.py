"""Figures du dossier de pratique en entreprise (stage ARCHIA365)."""
from commun import C, page
from technique import CSS
from flux import Flux


def architecture():
    d = Flux(1120, 410)
    d.boite(20, 60, 230, 74, "Apprenant", "navigateur web\n(ordinateur ou téléphone)", fond=C["gris_pale"], bord=C["gris"])
    d.boite(20, 230, 230, 74, "Formateur / administrateur", "gestion des questions,\ndes examens et des comptes", fond=C["gris_pale"], bord=C["gris"])
    d.fond.append(f'<rect x="340" y="30" width="320" height="330" rx="8" fill="{C["bleu_pale"]}" stroke="{C["bleu"]}" stroke-width="1.4"/>')
    d.texte(500, 56, "Application Next.js / React", 16, C["marine"], gras=True)
    d.texte(500, 74, "hébergée sur Vercel (réseau de diffusion mondial)", 12.5, C["gris"])
    for k, (t, s) in enumerate([("Pages et composants React", "entraînement, examens blancs,\ntableau de progression"),
                                ("Actions et routes serveur", "clé de service jamais exposée\nau navigateur"),
                                ("HTTPS et en-têtes de sécurité", "certificat automatique,\nHSTS, anti-framing")]):
        d.boite(360, 92 + k * 86, 280, 74, t, s, titre_taille=13.5)
    d.fleche([(250, 97), (340, 97)], texte="HTTPS", tx=295, ty=89)
    d.fleche([(250, 267), (340, 267)], texte="HTTPS", tx=295, ty=259)
    d.fond.append(f'<rect x="760" y="30" width="340" height="330" rx="8" fill="{C["marine"]}"/>')
    d.texte(930, 56, "Supabase", 16, "#fff", gras=True, halo=False)
    d.texte(930, 74, "région Union européenne", 12.5, "#D9E2F3", halo=False)
    for k, (t, s) in enumerate([("Auth", "e-mail et mot de passe,\ndouble authentification (TOTP)"),
                                ("PostgreSQL + RLS", "chaque apprenant ne lit\nque ses propres résultats"),
                                ("Storage", "illustrations des questions,\nattestations")]):
        d.boite(780, 92 + k * 86, 300, 74, t, s, fond="#fff", bord="#9DC3E6", titre_taille=13.5)
    d.fleche([(660, 200), (760, 200)], texte="jeton signé", tx=710, ty=192)
    d.texte(560, 395, "Les droits d'accès sont vérifiés par la base de données à chaque requête, et non seulement par l'interface.", 13, C["gris"], italique=True)
    page("stage-architecture", d.svg(), CSS)


def deploiement():
    d = Flux(1120, 230)
    etapes = [("Branche Git", "une fonctionnalité\n= une branche", C["gris_pale"], C["gris"]),
              ("Pull request GitHub", "relecture du code,\ncontrôles automatiques", C["bleu_pale"], C["bleu"]),
              ("Préversion Vercel", "URL de test dédiée,\nvalidation fonctionnelle", C["bleu_pale"], C["bleu"]),
              ("Fusion sur main", "migrations SQL\nappliquées à Supabase", C["or_clair"], C["or"]),
              ("Production", "déploiement automatique,\nretour arrière en un clic", C["vert_clair"], C["vert"])]
    W, G = 196, 30
    for k, (t, s, f, b) in enumerate(etapes):
        x = 20 + k * (W + G)
        d.boite(x, 40, W, 96, t, s, fond=f, bord=b, titre_taille=14)
        if k < len(etapes) - 1:
            d.fleche([(x + W, 88), (x + W + G, 88)])
    d.texte(560, 180, "Aucune modification n'atteint la production sans relecture, contrôles automatiques et validation sur une préversion.", 13, C["gris"], italique=True)
    page("stage-deploiement", d.svg(), CSS)


if __name__ == "__main__":
    architecture(); deploiement()
