# Audit cybersécurité

## 1. Contexte de l'audit

Le traitement des déchets est une activité sensible : la directive européenne **NIS2** range la gestion
des déchets parmi les secteurs dont la cybersécurité doit être renforcée, et la plateforme radioactive
manipule des informations dont la diffusion intéresse la sûreté et la sécurité nucléaires. Les menaces
principales sont le rançongiciel (arrêt de la prise en charge des déchets, perte des registres de
traçabilité), l'espionnage industriel (recherche et développement du tri sélectif, contrats clients) et
l'hameçonnage ciblé (*spear phishing*). L'audit cybersécurité évalue le niveau de maturité de Solaris
au regard de ces menaces et des exigences applicables (RGPD et CNIL, sûreté nucléaire, traçabilité des
déchets dangereux, secret des affaires, NIS2), en s'appuyant sur les recommandations de l'**ANSSI**.

## 2. Audit organisationnel et physique

### 2.1 Organisation de la sécurité

Un RSSI est en poste au sein de la Direction QSE, mais ne dispose ni d'équipe dédiée,
ni d'outillage de supervision (pas de SOC/SIEM). Aucune politique de sécurité des systèmes
d'information (PSSI) formalisée et diffusée n'a été retrouvée ; les pratiques de sécurité reposent
largement sur des habitudes non documentées.

### 2.2 Audit physique

| Élément | Constat |
|---|---|
| Accès à la salle serveurs | Contrôle par badge, sans registre de traçabilité horodaté exploité |
| Vidéosurveillance | Présente aux entrées du bâtiment, absente en salle serveurs |
| Gestion des visiteurs | Pas de procédure formalisée d'accompagnement des prestataires externes |

## 3. Audit technique

| Thème | Constat |
|---|---|
| Moyens d'accès à Internet | Ligne unique par site, sans proxy de filtrage web centralisé ; connexions 4G par smartphone qui contournent totalement le pare-feu |
| Contrôle des accès | Authentification AD simple, **absence de MFA**, pas de gestion des comptes à privilèges (PAM) |
| Périmètre DMZ | Non formalisé (cf. audit réseau) |
| Sécurité et cloisonnement du LAN | Segmentation faible, données des plateformes sensibles non isolées |
| Gestion du parc informatique et mise à jour | Pas de supervision centralisée des correctifs (cf. audit systèmes) |
| Sécurité des postes de travail | Antivirus non centralisé, absence d'EDR/XDR |
| Sauvegarde / PRA / PCA | Absence de PRA/PCA formalisé (cf. audit systèmes §1.2) |
| Gestion des identifiants et mots de passe | Politique de mots de passe basique, pas de coffre-fort de mots de passe, pas de SSO |
| Réaction aux incidents | Aucune procédure de gestion de crise cyber documentée, pas de SOC |
| Sécurité du personnel & sensibilisation | Sensibilisation ponctuelle, pas de programme régulier ni d'exercices de phishing simulé |
| Gestion documentaire sensible | Documents sensibles (dossiers de la plateforme radioactive, bordereaux de suivi des déchets dangereux, contrats avec les hôpitaux, rapports de R&D) stockés sur le serveur de fichiers classique, sans classification ni traçabilité des accès (pas de GED sécurisée) |
| Partages non maîtrisés | Partages FTP temporaires réservés aux liens de secours, utilisés pour échanger des fichiers ; partage « sauvage » de Lyon ; fichiers conservés localement sur les smartphones et les postes, hors sauvegarde |
| Conformité RGPD / CNIL | Pas de registre des traitements à jour, durées de conservation non définies, pas de procédure de notification des violations de données à la CNIL sous 72 h |

## 4. Analyse de l'audit — niveau de maturité

Le niveau de maturité cybersécurité de Solaris est jugé **insuffisant** au regard de la confidentialité
extrême de ses données : absence de détection (pas de SOC/SIEM), absence de plan de continuité formalisé,
authentification faible (pas de MFA), absence de gestion sécurisée des documents sensibles, usages
parallèles (4G, FTP, partage « sauvage ») hors de tout contrôle. Comme le souligne le cahier des charges,
le non-respect des règles de la CNIL expose Solaris à de lourdes sanctions financières et réputationnelles ;
s'y ajoutent les obligations de NIS2 et le risque d'atteinte à la sûreté nucléaire en cas de fuite.

## 5. Constats de l'audit cybersécurité

| # | Constat | Risque associé | Criticité |
|---|---|---|---|
| C1 | Absence de SOC/SIEM | Détection tardive ou absente des incidents de sécurité | Élevée |
| C2 | Absence de MFA | Compromission de comptes facilitée, écart aux recommandations de l'ANSSI et aux exigences de NIS2 | Élevée |
| C3 | Absence de PRA/PCA formalisé | Incapacité à garantir la continuité d'activité en cas de sinistre | Élevée |
| C4 | Pas d'EDR/XDR centralisé sur les postes | Détection et réponse limitées face aux malwares avancés | Élevée |
| C5 | Documents sensibles non classifiés, sans GED sécurisée | Fuite d'informations nucléaires ou industrielles, non-conformité RGPD, perte de traçabilité des déchets | Élevée |
| C6 | Absence de PSSI formalisée et diffusée | Pratiques de sécurité non homogènes, absence de référentiel opposable | Moyenne |
| C7 | Sensibilisation des utilisateurs insuffisante | Vulnérabilité accrue au phishing/ingénierie sociale | Moyenne |
| C8 | Absence de gestion des comptes à privilèges (PAM) | Risque d'abus ou de compromission de comptes administrateurs | Élevée |
| C9 | Informatique parallèle : connexions 4G, partages FTP temporaires, fichiers stockés localement | Fuite de données hors de tout contrôle, fichiers hors sauvegarde | Élevée |
| C10 | Non-conformité RGPD/CNIL : registre des traitements, durées de conservation et notification des violations absents | Sanctions financières et réputationnelles de la CNIL | Élevée |

Ces constats sont consolidés dans la [conclusion de l'audit](conclusion-audit.md) et traités par les lots
[D (antivirus/EDR)](../05-solutions/), [E (IDS/IPS)](../05-solutions/), [F (audit de sécurité)](../05-solutions/),
[G (PRA/PCA)](../05-solutions/), ainsi que par la [préparation de la cybersecurity framework et la mise en
place du SOC](../05-solutions/).
