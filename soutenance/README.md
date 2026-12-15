# Supports de soutenance

- `Soutenance_Solaris_MOM-TECH.pptx` — diaporama (25 diapositives, dont 5 intercalaires de partie ; transitions et apparitions automatiques des blocs, notes orales dans le mode présentateur) ; `.pdf` = copie de secours.
- `Trame_orale_et_scenario_demo.docx` / `.md` — durées, trame orale, scénario de démonstration minuté, plan B, check-list de la veille, questions probables du jury.
- Régénérer le diaporama : `pip install python-pptx` puis `python3 tools/soutenance/diapos.py soutenance/Soutenance_Solaris_MOM-TECH.pptx`. Les notes orales sont dans `tools/soutenance/notes.json` ; les icônes (Lucide, licence ISC) dans `tools/soutenance/icones/`.
- `Recette_maquette_Packet_Tracer.docx` / `.md` — recette de la maquette Packet Tracer : chaque test expliqué (objectif, commande, résultat réel, interprétation), les 11 anomalies trouvées et corrigées, les limites, le PV, les questions du jury et un glossaire de tous les sigles. Journal brut : `docs/10-packet-tracer/07-journal-de-recette.md`.
- `Procedure_demo_HSRP.docx` / `.md` — procédure pas à pas pour démontrer la bascule HSRP en 6 secondes dans Packet Tracer : où taper chaque commande, résultats attendus, retour à la normale, dépannage, réponses au jury.
- `Renommage_Solaris_Packet_Tracer.docx` / `.md` — commandes à taper dans la maquette Packet Tracer pour remplacer KHS Bank par Solaris (bannières, domaine, VLAN 20, noms des postes, SSID).
- `Textes_moderateur_et_phrases_cles.docx` / `.md` — ouverture et clôture par le modérateur, passages de parole, phrases clés par thème, conduite de la séance de questions.
- `Preparation_gestion_de_projet.docx` / `.md` — partie gestion de projet de Julien Joël : essentiel à retenir avec les pages du dossier, définitions, questions probables du jury et réponses, points faibles à connaître.
- `Fiche_questions_cles.docx` / `.md` — réponses orales aux questions clés : RSE, PRA et PCA, RPO et RTO, SOC et SOC hybride, audit et outils d'audit, sauvegarde immuable.
