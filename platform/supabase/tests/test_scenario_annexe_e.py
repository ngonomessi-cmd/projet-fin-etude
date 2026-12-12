#!/usr/bin/env python3
"""Rejoue, sur la base locale de rejouer.sh, le scénario de démonstration de la GED
(annexe E du dossier) : chaque étape est jouée avec le compte du personnage concerné."""
import json
import subprocess
import sys

BASE = ["psql", "-h", "/var/tmp/pgged", "-p", "5499", "-U", "postgres", "-d", "ged", "-At", "-q", "-v", "ON_ERROR_STOP=1"]
RITA, VICTOR, ALICE, AUDE, LEO = (f"11111111-0000-0000-0000-00000000000{i}" for i in (1, 2, 3, 4, 5))
MARC, CAMILLE, NOUVEAU = "44444444-0000-0000-0000-000000000001", "44444444-0000-0000-0000-000000000002", "44444444-0000-0000-0000-000000000003"
ok = ko = 0


def sql(q, uid=None, aal="aal2", role="authenticated"):
    if uid:
        q = (f"set role {role}; set test.uid = '{uid}';"
             f"set request.jwt.claims = '{{\"sub\":\"{uid}\",\"aal\":\"{aal}\"}}';" + q)
    elif role != "authenticated":
        q = f"set role {role};" + q
    r = subprocess.run(BASE + ["-c", q], capture_output=True, text=True)
    lignes = [l for l in r.stdout.strip().splitlines() if l]
    return r.returncode == 0, (lignes[-1] if lignes else ""), r.stderr.strip()


def verifier(etape, nom, cond, detail=""):
    global ok, ko
    if cond:
        ok += 1
        print(f"✓ [{etape}] {nom}")
    else:
        ko += 1
        print(f"✗ [{etape}] {nom}  {detail}")


# --- Comptes complémentaires : Marc (Directeur général), Camille (courrier), un compte neuf
sql(f"""insert into auth.users (id, email, raw_user_meta_data) values
  ('{MARC}', 'marc@sol', '{{"nom_complet":"Marc Directeur","departement":"Direction"}}'),
  ('{CAMILLE}', 'camille@sol', '{{"nom_complet":"Camille Courrier","departement":"Finance"}}'),
  ('{NOUVEAU}', 'nouveau@sol', '{{"nom_complet":"Nouvel Agent","departement":"Finance"}}');""")
verifier("comptes", "un compte neuf reçoit le rôle lecteur", sql(f"select role from profiles where id='{NOUVEAU}'")[1] == "lecteur")
r = sql(f"select changer_role_utilisateur('{MARC}', 'administrateur')", ALICE)
verifier("comptes", "Alice (administratrice) attribue le rôle administrateur à Marc", r[0], r[2])
r = sql(f"select changer_role_utilisateur('{CAMILLE}', 'redacteur')", ALICE)
verifier("comptes", "Alice attribue le rôle rédacteur à Camille", r[0], r[2])
r = sql(f"select definir_role_courrier('{CAMILLE}', 'agent')", ALICE)
verifier("comptes", "Alice désigne Camille agent du courrier", r[0], r[2])
r = sql(f"select designer_titulaire_signature('DG', '{MARC}')", ALICE)
verifier("comptes", "Alice désigne Marc Directeur général (titulaire de la signature DG)", r[0], r[2])

# --- Étape 0 : Rita crée un document dans l'atelier
r = sql(f"""insert into documents (titre, classification, statut, departement, owner_id, format_atelier)
  values ('Rapport de conformité', 'confidentiel', 'brouillon', 'Finance', '{RITA}', 'texte') returning id || '|' || reference""", RITA)
verifier("0", "Rita crée un document confidentiel dans l'atelier texte", r[0], r[2])
DOC, REF = (r[1].split("|") + [""])[:2]
verifier("0", f"la référence est attribuée par la base avec le préfixe SOL ({REF})", REF.startswith("SOL-"))
r = sql(f"""select enregistrer_contenu_document('{DOC}', '{{"type":"doc","content":[]}}'::jsonb)""", RITA)
verifier("0", "Rita enregistre le contenu rédigé", r[0], r[2])

# --- Étape 1 : dépôt pour vérification
r = sql(f"select statut from transition_statut_document('{DOC}', 'en_verification', null)", RITA)
verifier("1", "Rita dépose le document : statut « en vérification »", r[0] and r[1] == "en_verification", r[2])
r = sql(f"select statut from transition_statut_document('{DOC}', 'valide', null)", RITA)
verifier("1", "Rita ne peut pas valider son propre document", not r[0])

# --- Étape 2 : Léo ne voit pas le document confidentiel
verifier("2", "Léo (lecteur) : le document n'apparaît pas", sql(f"select count(*) from documents where id='{DOC}'", LEO)[1] == "0")
r = sql(f"select count(*) from documents where id='{DOC}'", LEO)
verifier("2", "Léo : la lecture directe de la fiche ne renvoie rien (la page affiche « introuvable »)", r[1] == "0", r[2])
r = sql(f"select statut from transition_statut_document('{DOC}', 'valide', null)", LEO)
verifier("2", "Léo ne peut pas agir sur le document", not r[0])

# --- Étape 3 : Victor valide puis publie
r = sql(f"select statut from transition_statut_document('{DOC}', 'valide', 'Conforme')", VICTOR)
verifier("3", "Victor (validateur Finance) valide", r[0] and r[1] == "valide", r[2])
r = sql(f"select statut from transition_statut_document('{DOC}', 'publie', null)", VICTOR)
verifier("3", "Victor publie", r[0] and r[1] == "publie", r[2])
verifier("3", "le document publié reste invisible pour Léo (confidentiel)", sql(f"select count(*) from documents where id='{DOC}'", LEO)[1] == "0")

# --- Étape 4 : Marc signe
SPEC = f"specimens/{MARC}/00000000-0000-0000-0000-0000000000aa.png"
sql(f"insert into storage.objects (bucket_id, name) values ('signatures', '{SPEC}')")
r = sql(f"select specimen_definir('{SPEC}', 300, 100)", MARC)
verifier("4", "Marc enregistre son spécimen de signature (page Signatures)", r[0], r[2])
r = sql(f"select signer_preparer('{DOC}', 'DG', 'fr')", MARC)
verifier("4", "Marc signe le document au titre de Directeur général", r[0], r[2])
SIG = json.loads(r[1]) if r[0] else {}
verifier("4", f"le numéro de signature porte SOL ({SIG.get('numero')})", "/SOL/DG/" in SIG.get("numero", ""))
r = sql(f"select signer_preparer('{DOC}', 'DG', 'fr')", VICTOR)
verifier("4", "Victor, non titulaire, ne peut pas signer au titre du Directeur général", not r[0])
r = sql(f"select signature_sceller('{SIG.get('id')}', 'signatures/doc.pdf', '2d711642b726b04401627ca9fbac32f5c8530fb1903cc4db02258717921a4881')", role="service_role")
verifier("4", "le serveur scelle le PDF signé", r[0], r[2])

# --- Étape 5 : vérification publique, sans compte
r = sql(f"select verifier_signature('{SIG.get('code')}', 'ip-test')", role="service_role")
V = json.loads(r[1]) if r[0] else {}
verifier("5", "la page publique reconnaît la signature (code du QR)", V.get("trouve") is True and V.get("statut") == "valide", r[2])
verifier("5", "le titre du document n'est pas divulgué", "titre" not in json.dumps(V).replace("titre_delegataire", ""))
verifier("5", "un code inventé n'est pas reconnu", json.loads(sql("select verifier_signature('ABCDEFGHJKLM', 'ip-test')", role="service_role")[1]).get("trouve") is False)

# --- Étape 6 : archivage
r = sql(f"select archive_le is not null from archiver_document('{DOC}', 'Fin de validité')", VICTOR)
verifier("6", "Victor archive le document", r[0] and r[1] == "t", r[2])
verifier("6", "l'empreinte SHA-256 est scellée", sql(f"select empreinte_sha256 is not null from documents where id='{DOC}'")[1] == "t")
r = sql(f"update documents set titre = 'modifié' where id='{DOC}' returning id", ALICE)
verifier("6", "même un administrateur ne peut plus modifier le document archivé",
         not r[0] or r[1] == "" or sql(f"select titre from documents where id='{DOC}'")[1] == "Rapport de conformité", r[2])

# --- Étape 7 : Camille enregistre un courrier arrivé
r = sql("""select enregistrer_courrier('Autorité de sûreté nucléaire', 'ASN/2026/42', current_date, 'poste', 'lettre', 1,
  'Inspection annuelle', 'ordinaire', 'Finance', null, null)""", CAMILLE)
verifier("7", "Camille enregistre le courrier arrivé", r[0], r[2])
COUR = r[1]
num = sql(f"select numero from courriers where id='{COUR}'", CAMILLE)[1]
verifier("7", f"la base attribue le numéro ARR ({num})", num.startswith("ARR-"))
sql(f"insert into storage.objects (bucket_id, name) values ('courrier', '{COUR}/scan.pdf')")
r = sql(f"select ajouter_piece_courrier('{COUR}', '{COUR}/scan.pdf', 'scan.pdf', 1000, '2d711642b726b04401627ca9fbac32f5c8530fb1903cc4db02258717921a4881', 'scan')", CAMILLE)
verifier("7", "Camille joint la numérisation, avec son empreinte", r[0], r[2])
r = sql(f"select declarer_remise_courrier('{COUR}')", CAMILLE)
verifier("7", "Camille déclare la remise au destinataire", r[0], r[2])
r = sql("""select enregistrer_courrier('X', 'Y', current_date, 'poste', 'lettre', 1, 'Z', 'ordinaire', 'Finance', null, null)""", LEO)
verifier("7", "un agent hors service du courrier ne peut pas enregistrer de courrier", not r[0])

# --- Étape 8 : Aude consulte le journal
r = sql(f"select string_agg(distinct action, ',') from audit_log where document_id='{DOC}'", AUDE)
verifier("8", f"Aude voit les actions du document dans le journal ({r[1]})", r[0] and "transition_statut" in r[1], r[2])
r = sql(f"update documents set titre = 'x' where id='{DOC}'", AUDE)
verifier("8", "Aude ne peut rien modifier", not r[0] or sql(f"select titre from documents where id='{DOC}'")[1] == "Rapport de conformité")

# --- Étape 9 : journal immuable, y compris pour la clé de service
r = sql("delete from audit_log", role="service_role")
verifier("9", "suppression du journal refusée (clé de service)", not r[0], r[2])
r = sql("update audit_log set action = 'x'", role="service_role")
verifier("9", "modification du journal refusée (clé de service)", not r[0], r[2])

# --- Variante de l'étape 2 et double authentification
r = sql(f"select changer_role_utilisateur('{RITA}', 'administrateur')", RITA)
verifier("variante", "Rita ne peut pas se donner le rôle administrateur", not r[0])
verifier("MFA", "sans second facteur (aal1), Rita ne lit aucun document",
         sql("select count(*) from documents", RITA, aal="aal1")[1] == "0")

print(f"\n{ok} vérifications conformes, {ko} en échec")
sys.exit(1 if ko else 0)
