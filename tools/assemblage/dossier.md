::: {custom-style="Title"}
DOSSIER DE MISE EN SITUATION PROFESSIONNELLE
:::

::: {custom-style="Subtitle"}
Évolution et sécurisation du système d'information de Solaris
:::

**Titre RNCP Ingénieur Systèmes, Réseaux et Cybersécurité, niveau 7 (EU)**

**Institut Européen F2I**

&nbsp;

**Client :** Solaris

**Prestataire :** MOM-TECH

**Candidats :** NGONO MESSI Julien Joël, ADJE Tchaffa Oladé Moïse, WAFO Franklin Junior, ABAYOMI Obachegoun Olabissi Majesté

**Session :** 2026


```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# Abstract

Solaris is a French industrial ecology company, founded in 2011, that handles radioactive, chemical and
medical waste and develops sorting solutions. It runs a head office in Paris and a secondary site in Lyon
for about 980 users. Its information system has aged badly: Windows 8 workstations, an unsupported
Exchange 2013 server, a single storage array, tapes kept in the basement and a weakly redundant network.
Users suffer from slowness, lost files and applications that stop responding, and some now bypass the
network through 4G and FTP. The data at stake is extremely sensitive: nuclear safety, hazardous waste
traceability, trade secrets and personal data under GDPR, with NIS2 obligations on top.

MOM-TECH, a consultancy specialising in cybersecurity, cloud and artificial intelligence, was engaged to
audit the infrastructure, design a resilient target architecture and deploy it without ever stopping a
service, following ITIL v4. The audit identified twenty-one high-severity findings out of 29, mainly the
lack of redundancy, the absence of a security operations centre and the poor protection of documents.

The target architecture removes every single point of failure, brings 1 Gbit/s to every desk, unifies
identity on Microsoft 365 with multi-factor authentication and relies on Microsoft Sentinel as an
AI-assisted security operations centre. A secure document management system developed by MOM-TECH
enforces access rules in the database and keeps an immutable audit trail. Backups follow a 3-2-1-1
policy, and the network design was validated on a Cisco Packet Tracer model. Migration proceeds in seven
stages of coexistence; it gives back about 28,700 working hours a year, within 13 % of the annual budget.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

```{=openxml}
<w:sdt><w:sdtPr><w:docPartObj><w:docPartGallery w:val="Table of Contents"/><w:docPartUnique/></w:docPartObj></w:sdtPr><w:sdtContent><w:p><w:pPr><w:pStyle w:val="TOCHeading"/></w:pPr><w:r><w:t>Sommaire</w:t></w:r></w:p><w:p><w:r><w:fldChar w:fldCharType="begin" w:dirty="true"/><w:instrText xml:space="preserve">TOC \o "1-3" \h \z \u</w:instrText><w:fldChar w:fldCharType="separate"/><w:fldChar w:fldCharType="end"/></w:r></w:p></w:sdtContent></w:sdt>
```

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# Introduction

Solaris est une entreprise d'écologie industrielle créée en 2011. Elle prend en charge les résidus
radioactifs de l'industrie nucléaire, les déchets chimiques et les déchets médicaux des hôpitaux, et
développe des produits pour le tri sélectif. Son siège parisien et son site de Lyon réunissent environ
980 utilisateurs. Depuis plusieurs années, son système d'information ne suit plus : postes sous
Windows 8, messagerie et bases de données hors support, données concentrées sur une seule baie de
stockage, réseau peu redondant. Les utilisateurs subissent des lenteurs, des pertes de fichiers et des
applications qui cessent de répondre, au point que certains contournent le réseau par la 4G ou par des
partages FTP. Ces dérives inquiètent d'autant plus que Solaris traite des données très sensibles,
soumises au RGPD, aux règles de sûreté nucléaire, à la traçabilité des déchets dangereux et à la
directive européenne NIS2.

Solaris a confié la refonte de l'ensemble de son système d'information à MOM-TECH, cabinet spécialisé
en cybersécurité, cloud et intelligence artificielle. Notre équipe de quatre ingénieurs, organisée en
deux sous-équipes, Architecture Système et Réseau & Sécurité, a conduit le projet selon la démarche
ITIL v4 demandée par le cahier des charges, avec une contrainte forte : une gêne temporaire est
acceptée, mais aucun service ne doit être arrêté totalement pendant la migration.

Ce dossier suit l'ordre dans lequel le projet a été mené. Il présente d'abord les deux sociétés, puis
l'analyse du cahier des charges et l'organisation du projet. Il expose ensuite l'audit de l'existant,
les solutions retenues lot par lot, l'architecture cible et le plan de migration, avant de terminer par
le bilan financier, la recette et nos conclusions. Deux réalisations concrètes appuient la démarche :
une maquette réseau construite et testée dans Cisco Packet Tracer, et une plateforme de gestion
électronique des documents sécurisée, développée par MOM-TECH pour le lot F. La procédure de stockage et de
sauvegarde figure en partie 9 ; celle du commutateur de cœur et le cahier des charges complet sont en
annexe.

# Introduction (English version)

Solaris is an industrial ecology company founded in 2011. It handles radioactive residues from the
nuclear industry, chemical waste and medical waste from hospitals, and develops products for waste
sorting. Its head office in Paris and its site in Lyon bring together about 980 users. For several years
its information system has been falling behind: Windows 8 workstations, unsupported mail and database
servers, all data held on a single storage array and a network with little redundancy. Users face
slowdowns, lost files and applications that stop responding, and some of them now bypass the network
through 4G or FTP shares. This is all the more worrying because Solaris handles highly sensitive data,
subject to the GDPR, to nuclear safety rules, to hazardous waste traceability and to the European NIS2
directive.

Solaris entrusted the overhaul of its entire information system to MOM-TECH, a consultancy
specialising in cybersecurity, cloud and artificial intelligence. Our team of four engineers, organised
in two sub-teams, System Architecture and Network & Security, ran the project following the ITIL v4
approach required by the specification, under one firm constraint: temporary disruption is accepted,
but no service may be completely stopped during the migration.

This report follows the order in which the project was carried out. It first presents the two
companies, then the analysis of the specification and the project organisation. It goes on to the audit
of the existing system, the solutions chosen for each work package, the target architecture and the
migration plan, and ends with the financial review, the acceptance tests and our conclusions. Two
practical achievements support this work: a network model built and tested in Cisco Packet Tracer, and
a secure document management platform developed by MOM-TECH for work package F. The storage and backup
procedure is in part 9; the core switch procedure and the full specification are in the appendix.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# 1. Présentation des sociétés

## Présentation de la société cliente : Solaris

### Identité

| | |
|---|---|
| Raison sociale | Solaris |
| Secteur | Écologie industrielle : traitement de déchets et solutions vertes pour l'industrie |
| Création | Janvier 2011 |
| Siège social | Paris : l'ensemble des services du siège dans un même immeuble |
| Site secondaire | Lyon, qui doit accéder aux ressources du siège |
| Effectif | ≈ 980 utilisateurs : ≈ 850 au siège, ≈ 130 à Lyon |
| Budget annuel de maintenance du SI | 12 000 000 € |
| Référentiel de gestion des services | ITIL v4, sur lequel tous les services sont organisés |

### Activités : quatre plateformes de croissance

Solaris recherche, développe et commercialise des solutions vertes pour les entreprises conscientes de
l'impact de la pollution industrielle sur le milieu naturel. Elle s'appuie sur quatre plateformes :

| Plateforme | Activité | Sensibilité des informations traitées |
|---|---|---|
| **Résidus radioactifs** | Prise en charge des résidus produits par l'industrie nucléaire | Très élevée : sûreté et sécurité nucléaires, localisation et nature des matières, contrôle par l'autorité de sûreté nucléaire et de radioprotection |
| **Déchets chimiques** | Prise en charge des déchets chimiques industriels | Élevée : composition des déchets, sites clients, traçabilité réglementaire des déchets dangereux |
| **Déchets médicaux** | Prise en charge des déchets d'activités de soins produits par les hôpitaux | Élevée : contrats avec les établissements de santé, circuits de collecte, données des clients |
| **Tri sélectif** | Produits innovants dans le domaine du tri | Modérée : secret industriel (recherche et développement) |

Depuis sa création, la réalisation de ses objectifs stratégiques a permis à Solaris d'enregistrer une
très bonne progression de son chiffre d'affaires. Ses clients attendent une haute réactivité et un suivi
personnalisé de leurs demandes de prise en charge : la disponibilité du système d'information est donc
directement liée à la qualité du service rendu.

### Organisation

![Organigramme simplifié de Solaris](docs/figures/organigramme-solaris.png)

Chaque plateforme dispose de ses équipes opérationnelles et commerciales, appuyées par des fonctions
transverses : direction financière (dont la paye), ressources humaines, qualité-sécurité-environnement
(QSE) et direction des systèmes d'information (DSI). Le pilotage du projet côté client est assuré par la
**DSI**, maîtrise d'ouvrage, avec la direction QSE pour tout ce qui touche à la conformité et à la
protection des données.

### Un contexte de données très sensibles

Le cahier des charges impose de tenir compte de la confidentialité extrême des données de
l'entreprise. Plusieurs régimes s'appliquent simultanément :

- **RGPD et contrôle de la CNIL**, pour les données personnelles des collaborateurs, des clients et des
  sous-traitants ;
- **sûreté et sécurité nucléaires** pour la plateforme radioactive : les informations sur la nature, la
  quantité et la localisation des matières doivent être protégées et leur diffusion strictement limitée ;
- **traçabilité réglementaire des déchets dangereux** (registres, bordereaux de suivi), pour les
  plateformes chimique et médicale ;
- **secret des affaires** pour la recherche et développement et les contrats clients ;
- **directive européenne NIS2**, qui range la gestion des déchets parmi les secteurs dont la
  cybersécurité doit être renforcée.

### Infrastructure et contexte technique (synthèse)

Consciente depuis 2019 de la vétusté de son système d'information, Solaris n'a pas pu, faute de
compétences internes, décider des actions nécessaires (cf. cahier des charges).
Le SI repose sur des postes Windows 8 et des Mac aux suites bureautiques hétérogènes, un annuaire
Active Directory 2016, une messagerie Exchange 2013, l'application métier SolarisAid (intranet et
CRM) sur SQL Server 2012, deux serveurs Linux et des bases Oracle pour la gestion, une baie de
stockage unique et des sauvegardes sur bandes conservées au sous-sol du siège. Les deux sites sont
reliés par un VPN et le réseau, à trois niveaux, est faiblement redondant.

### Enjeux du projet pour Solaris

1. **Protéger des données très sensibles** : nucléaire, déchets dangereux, santé, secret industriel.
2. **Fiabiliser le SI** : pertes de fichiers, lenteurs, applications qui ne répondent plus à certains
   moments, partages « sauvages » et usages non maîtrisés (4G, FTP).
3. **Réduire les coûts de fonctionnement** tout en augmentant la productivité.
4. **Faire face aux situations de crise** : répondre à la croissance des demandes, permettre la mobilité
   sur le terrain et déployer rapidement des sites temporaires ou fixes.
5. **Accompagner les équipes informatiques internes**, réticentes au projet, vers les nouveaux outils.

## Présentation de la société prestataire : MOM-TECH

### Identité

| | |
|---|---|
| Raison sociale | MOM-TECH |
| Forme juridique | SASU / SAS (cabinet d'ingénierie IT) |
| Siège social | Paris |
| Domaines d'expertise | Intelligence Artificielle, Cloud, Cybersécurité |
| Positionnement | Cabinet d'ingénierie systèmes, réseaux et cybersécurité, spécialisé dans
  l'intégration de solutions cloud et d'IA appliquée à la sécurité |
| Effectif projet | 4 ingénieurs (équipe dédiée au projet Solaris) |

### Positionnement et offre de services

MOM-TECH accompagne des organisations à fort enjeu de conformité (industrie, énergie, santé, secteur
public) dans la modernisation de leur système d'information, avec une conviction : la sécurité et
l'intelligence artificielle ne sont pas des couches ajoutées après coup, mais des éléments qui doivent
structurer l'architecture dès la conception, un principe qui rejoint directement les attentes exprimées
par Solaris dans son cahier des charges, qui insiste sur la confidentialité extrême de ses données.

L'offre de MOM-TECH s'organise autour de trois pôles complémentaires :

- **Pôle Cybersécurité** : audit de sécurité, mise en place de SOC/SIEM, PRA/PCA, gestion des identités
  et des accès, conformité RGPD et NIS2, gestion électronique de documents (GED) sécurisée.
- **Pôle Cloud & Infrastructure** : architecture réseau, virtualisation, migration vers le cloud (hybride ou
  souverain selon les contraintes réglementaires du client), haute disponibilité.
- **Pôle Intelligence Artificielle & Data** : détection d'anomalies, analyse comportementale appliquée à la
  sécurité (couplée au SOC), automatisation de la supervision.

Cette organisation en trois pôles permet à MOM-TECH de répondre à l'exigence du cahier des charges de
Solaris de structurer l'équipe projet en deux sous-équipes (Architecture Système et Réseau &
Sécurité). Le pôle IA & Data apporte en plus la détection d'incidents assistée par l'intelligence
artificielle, utile pour une entreprise qui traite des informations nucléaires, chimiques et médicales.

### Organisation de l'équipe projet

![Organisation de l'équipe projet MOM-TECH](docs/figures/organigramme-momtech.png)

| Rôle | Candidat | Périmètre principal |
|---|---|---|
| Chef de projet / Ingénieur Architecture Système | NGONO MESSI Julien Joël | Pilotage global, PBS/WBS/OBS/RACI, serveurs, virtualisation, PRA/PCA, Lot F |
| Ingénieur Réseaux & Sécurité | ADJE Tchaffa Oladé Moïse | Lot A (architecture réseau), Lot E (IDS/IPS), Lot G (PRA/PCA réseau) |
| Ingénieur Cybersécurité / SOC | ABAYOMI Obachegoun Olabissi Majesté | Lot D, F (audit sécurité), SOC/SIEM, conformité RGPD et NIS2 |
| Ingénieur Systèmes & Déploiement | WAFO Franklin Junior | Lot B, C, J (postes clients, Office 365, déploiements), Lot H (monitoring) |

*(La répartition ci-dessus respecte l'obligation du cahier des charges
de structurer l'équipe en deux sous-équipes Architecture Système / Réseau & Sécurité, tout en couvrant
l'ensemble des lots principaux et complémentaires.)*

### Méthodologie

MOM-TECH s'appuie sur le référentiel ITIL v4 pour l'ensemble de sa démarche projet (gestion des
niveaux de service, gestion des incidents et des changements), conformément à l'exigence du cahier des
charges de Solaris, ainsi que sur les recommandations de l'ANSSI pour la sécurisation des
infrastructures et sur les bonnes pratiques ISO 27001 / ISO 9001 pour la qualité et la sécurité de
l'information.

### Pourquoi MOM-TECH pour Solaris

1. Une double compétence rare, infrastructure/réseau et cybersécurité/IA, directement alignée
   avec les enjeux d'une entreprise industrielle qui manipule des données très sensibles et doit rester
   disponible pour ses clients, y compris en situation de crise.
2. Une méthodologie de gestion de projet formalisée (ITIL v4, RACI, gestion des risques) répondant point
   par point au formalisme exigé par le cahier des charges.
3. Une approche de la sécurité « by design », intégrée dès la phase d'architecture plutôt qu'ajoutée en fin
   de projet, illustrée notamment par la proposition de GED sécurisée du lot cybersécurité.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# 2. Étude du cahier des charges et évaluation du besoin

## Étude du cahier des charges et évaluation du besoin

Analyse du cahier des charges Solaris par MOM-TECH, préalable à
toute proposition de solution. Cette étude structure les besoins exprimés par domaine, formalise les
contraintes à respecter et fixe la méthode d'audit qui sera mise en œuvre (cf. audit de l'existant).

### 1. Synthèse des objectifs du projet

| Objectif | Traduction opérationnelle |
|---|---|
| Fiabiliser le SI | Redondance réseau et serveurs, fin des pertes de fichiers, PRA/PCA formalisé |
| Protéger des données très sensibles | Classification des données, chiffrement, contrôle des accès, SOC/SIEM, conformité RGPD et sûreté nucléaire |
| Gagner en performance | Supprimer les lenteurs au démarrage et dans la journée, rétablir les applications qui ne répondent plus |
| Réduire les coûts de fonctionnement | Rationaliser serveurs, licences et parc ; supprimer les coûts cachés (partages « sauvages », matériel acheté en pure perte) |
| Faire face aux crises | Mobilité sur le terrain, déploiement rapide de sites temporaires ou fixes |
| Accompagner le changement | Associer les équipes informatiques internes, former les utilisateurs, requalifier sans supprimer de postes |

### 2. Analyse des dysfonctionnements décrits

Le cahier des charges décrit des symptômes précis ; chacun est rattaché à une cause probable, que
l'audit devra confirmer.

| Symptôme décrit | Cause probable à vérifier | Lot concerné |
|---|---|---|
| Anciens serveurs toujours actifs à Lyon, dont personne ne connaît le rôle | Absence d'inventaire et de documentation | Lots I, 3 |
| Partage « sauvage » mis en place depuis Lyon, hors gestion centrale | Liaison inter-sites insuffisante, absence de stockage partagé fiable | Lots A, 1 |
| Lenteur au démarrage et à la première connexion | Profils itinérants volumineux, scripts de connexion, résolution DNS ou contrôleur de domaine distant via le VPN | Lots A, 2 |
| Aucun progiciel ne répond à certains moments, sauf la finance et la téléphonie | Saturation de la baie de stockage, des serveurs rack ou du lien VPN | Lots A, 1, 3, H |
| Anciens modèles Excel de simulation financière inutilisables | Formats et macros hérités de versions anciennes, coexistence d'Office 2007/2016/2011 et d'OpenOffice | Lot C |
| Fichiers bloqués, verrouillés ou disparus | Baie unique vieillissante, verrous SMB, absence de versionnement | Lots 1, 4 |
| Échec du renouvellement de postes en 2018 (≈ 30 utilisateurs) | Compatibilité des applications métier non testée avant déploiement | Lots B, J |
| Connexions en 4G et partages FTP temporaires | Lenteurs du réseau et absence d'outil de partage sécurisé ; fichiers hors sauvegarde | Lots A, C, 1 |
| Systèmes et logiciels obsolètes, non-respect des règles CNIL | Fin de support (Windows 8, Exchange 2013, SQL 2012, IE 7/9), absence de politique de sécurité | Lots B, C, D, F |

### 3. Synthèse des besoins par domaine

#### 3.1 Besoins réseau

- Fiabiliser et dimensionner la liaison inter-sites, aujourd'hui un VPN dont les lenteurs poussent les
  utilisateurs vers la 4G.
- Redonder un réseau à trois niveaux faiblement redondant ; porter les liens de terminaison de
  100 Mbit/s à 1 Gbit/s.
- Segmenter le réseau (VLAN, DMZ) pour isoler les données des plateformes sensibles.
- Offrir des accès distants sécurisés pour la mobilité sur le terrain et les sites temporaires.

#### 3.2 Besoins système

- Remplacer les systèmes obsolètes : Windows 8, Office 2007/2016/2011 et OpenOffice, Internet
  Explorer 7 et 9, Exchange 2013, SQL Server 2012.
- Fiabiliser le stockage (baie unique) et la sauvegarde (bandes conservées au sous-sol du siège).
- Inventorier, documenter puis rationaliser les serveurs (une dizaine de serveurs rack, anciens serveurs
  de Lyon, serveur d'impression, serveur de fax).
- Unifier le déploiement des postes PC et Mac, en tenant compte des outils Apple et Adobe de création.
- Garantir la continuité de SolarisAid (intranet et CRM) et des applications de gestion sur Oracle
  (gestion des clients, finance, demandes, plannings, paye).

#### 3.3 Besoins en cybersécurité

- Classer et protéger les données selon leur sensibilité : nucléaire, déchets dangereux, santé, secret
  industriel, données personnelles.
- Gérer les identités et les accès avec une authentification forte.
- Détecter et traiter les incidents : SOC, SIEM, antivirus centralisé, prévention d'intrusion.
- Formaliser la politique de sécurité, le plan de gestion de crise cyber et le PRA/PCA.
- Réaliser un audit de sécurité après la mise en place de l'infrastructure (exigence du cahier des
  charges).

### 4. Contraintes identifiées

| Type | Contrainte |
|---|---|
| Réglementaire | RGPD et CNIL ; sûreté et sécurité nucléaires ; traçabilité des déchets dangereux ; secret des affaires ; directive NIS2 |
| Méthodologique | Démarche ITIL v4 obligatoire ; équipe projet en 2 sous-équipes (Architecture Système, Réseau & Sécurité) ; instance de pilotage nommée |
| Organisationnelle | Deux sites (Paris, Lyon), ≈ 980 utilisateurs ; équipes informatiques internes réticentes ; aucune suppression de poste |
| Financière | Budget annuel de 12 M€ pour la maintenance du SI ; objectif de baisse des coûts de fonctionnement |
| Opérationnelle | Gêne temporaire admise, mais ni arrêt total d'un service, ni incapacité partielle durable de l'ensemble des services |
| Applicative | Applicatifs métiers hors maintenance (pris en charge par leurs éditeurs), mais leur infrastructure d'hébergement est dans le périmètre |
| Justification | Toutes les technologies retenues doivent être justifiées |

### 5. Méthode et mise en place de l'audit

Conformément à la démarche ITIL v4, MOM-TECH engage un audit structuré en trois volets, menés en
parallèle par les deux sous-équipes projet :

1. **Audit réseau** (Équipe Réseau & Sécurité) : architecture, équipements, segmentation, liaison VPN,
   mesures de charge et de latence.
2. **Audit systèmes** (Équipe Architecture Système) : inventaire des serveurs, des services (AD, DNS,
   DHCP, messagerie, fichiers, impression, fax), des postes PC et Mac, des sauvegardes.
3. **Audit cybersécurité** (transverse) : politiques de sécurité, accès, exposition, conformité, selon le
   chapitre 5 du cahier des charges.

Chaque volet suit la même méthode en quatre étapes : inventaire exhaustif → entretiens avec les
parties prenantes (DSI, direction QSE, responsables de plateforme, utilisateurs représentatifs des
deux sites) → analyse des écarts par rapport aux exigences du cahier des charges → restitution
structurée (constats, risques, recommandations).

### 6. Résultats attendus, délais et évaluation

- **Résultats attendus** : diagnostic global, architecture cible justifiée, plan de migration sans arrêt
  total de service, description des coûts, des délais et des gains de performance (productivité,
  délais réduits ou dysfonctionnements supprimés, conformément au §3.1 du cahier des charges).
- **Délais** : planning détaillé dans le diagramme de Gantt (cf. gestion de projet).
- **Évaluation** : recette contractuelle lot par lot (cf. Recette),
  validée par la DSI de Solaris, suivie de l'audit de sécurité demandé par le cahier des charges.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# 3. Gestion de projet

## Gestion de projet : Migration et sécurisation du SI de Solaris

Cette section formalise la gestion de projet exigée par le cahier des charges :
structuration en deux sous-équipes, instance de pilotage, gestion des risques, indicateurs de suivi,
démarche ITIL v4.

- PBS, Product Breakdown Structure
- WBS, Work Breakdown Structure
- OBS, Organizational Breakdown Structure
- Matrice RACI
- Gestion des risques projet
- Diagramme de Gantt et gestion des ressources humaines
- Démarche ITIL v4

### Instance de pilotage

Un Comité de Pilotage (COPIL) est institué, réunissant mensuellement :

- côté Solaris : le Directeur des Systèmes d'Information (sponsor), le RSSI, un représentant de la
  Direction QSE ;
- côté MOM-TECH : le Chef de projet et les deux responsables de sous-équipe (Architecture Système /
  Réseau & Sécurité).

Le COPIL valide les livrables de chaque phase, arbitre les risques remontés et autorise le passage à la
phase suivante (jalons de type *Go/No-Go*).

### Méthode de conduite : phases ITIL et itérations agiles

Le projet suit un découpage en six phases validées en COPIL, imposé par la démarche ITIL v4 et par les
jalons contractuels. À l'intérieur des phases de déploiement, le travail est organisé de façon agile :
chaque sous-équipe avance par itérations de deux semaines, avec une réunion quotidienne courte, un
tableau des tâches partagé et une revue en fin d'itération avec les référents de Solaris. Les priorités
sont ajustées à chaque revue selon les risques remontés (registre des risques) et les retours des
utilisateurs pilotes.

### Indicateurs de suivi du projet

| Indicateur | Cible | Fréquence de suivi |
|---|---|---|
| Avancement du planning (% tâches terminées / prévues) | ≥ 95 % à chaque jalon | Hebdomadaire |
| Taux de constats d'audit traités | 100 % des constats de criticité élevée avant recette | À chaque COPIL |
| Disponibilité des services pendant la migration | Aucun arrêt total d'un service (cahier des charges §2) | Continu |
| Respect du budget | Écart ≤ 5 % du budget alloué au projet | Mensuel |
| Incidents de sécurité pendant le déploiement | 0 incident majeur | Continu |

## PBS : Product Breakdown Structure

Le PBS décompose le projet en livrables (produits attendus), indépendamment de l'ordre dans lequel ils
sont réalisés.

![PBS : décomposition du projet en livrables](docs/figures/pbs.png)

### Détail des livrables par branche

| Branche | Livrables |
|---|---|
| Cadrage & documents de gestion de projet | Cahier des charges étudié, PBS, WBS, OBS, RACI, Gantt, registre des risques |
| Rapports d'audit | Rapport d'audit réseau, rapport d'audit systèmes, rapport d'audit cybersécurité, synthèse consolidée |
| Architecture cible & schémas techniques | Schéma réseau cible, schéma de la salle serveurs, architecture du SOC |
| Infrastructure déployée | Équipements réseau configurés, serveurs et virtualisation, postes clients déployés, messagerie migrée |
| Dispositif de sécurité | SOC/SIEM opérationnel, PRA/PCA testé, GED sécurisée, IAM/MFA déployé |
| Dossiers de recette & PV de livraison | Cahier de tests, PV de recette, PV de mise en production |
| Bilan financier & contrat de maintenance | Devis détaillé, facturation, contrat de maintenance signé |

## WBS : Work Breakdown Structure

Le WBS décompose le projet en six phases séquencées, chacune subdivisée par thème (Réseau, Systèmes,
Cybersécurité) lorsque pertinent.

![WBS : décomposition du projet en lots de travaux](docs/figures/wbs.png)

## OBS : Organizational Breakdown Structure

L'OBS identifie qui, côté Solaris et côté MOM-TECH, porte la responsabilité de chaque grande famille
de tâches du WBS.

![OBS : organisation des responsabilités du projet](docs/figures/obs.png)

### Répartition des responsabilités par domaine

| Domaine | Porteur principal (Solaris) | Porteur principal (MOM-TECH) |
|---|---|---|
| Pilotage global / COPIL | DSI (sponsor) | Chef de projet |
| Conformité réglementaire (RGPD/CNIL, sûreté nucléaire, NIS2) | Direction QSE / RSSI | Ingénieur Cybersécurité |
| Réseau et infrastructure | Responsable Infrastructure & Réseau | Ingénieur Réseaux & Sécurité |
| Systèmes et virtualisation | Responsable Infrastructure & Réseau | Ingénieur Systèmes & Virtualisation |
| Cybersécurité (SOC, PRA/PCA) | RSSI | Ingénieur Cybersécurité / SOC |
| GED sécurisée (Lot F) | Direction QSE / RSSI | Chef de projet |
| Formation et accompagnement des utilisateurs | Direction des Ressources Humaines | Ingénieur Systèmes & Déploiement |
| Recette et validation | DSI + Direction QSE | Chef de projet |

## Matrice RACI

**R** = Réalisateur · A = Approbateur, seul responsable de la validation (un seul par tâche) · C = Consulté ·
**I** = Informé.

La DSI et le RSSI représentent Solaris ; le chef de projet et les ingénieurs représentent MOM-TECH.

| Livrable / Tâche | DSI | RSSI | Chef de projet | Ing. Réseaux & Sécurité | Ing. Systèmes & Virtualisation | Ing. Cybersécurité / SOC | Fournisseurs |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **Pilotage** | | | | | | | |
| Cadrage du projet | A | C | R | I | I | I | |
| Étude du cahier des charges / évaluation du besoin | A | C | R | C | C | C | |
| PBS / WBS / OBS / RACI / Gantt | A | I | R | C | C | C | |
| Gestion des risques projet | A | C | R | C | C | C | |
| Suivi de projet (COPIL) | A | C | R | I | I | I | |
| **Audit** | | | | | | | |
| Audit réseau | C | I | A | R | I | I | |
| Audit systèmes | C | I | A | I | R | I | |
| Audit cybersécurité | I | C | A | I | I | R | |
| Rapport d'audit consolidé | A | C | R | C | C | C | |
| **Conception** | | | | | | | |
| Architecture réseau cible | C | I | A | R | C | C | |
| Architecture systèmes cible | C | I | A | C | R | C | |
| Conception cybersécurité (SOC/SIEM, IAM) | I | C | A | C | C | R | |
| Conception de la GED sécurisée (Lot F) | A | C | R | I | C | C | |
| Validation de l'architecture (COPIL) | A | C | R | I | I | I | |
| **Planification** | | | | | | | |
| Consultation fournisseurs / appel d'offres | I | I | R | C | C | I | C |
| Choix des prestataires (FAI secours, éditeurs) | C | I | A | C | C | I | C |
| Plan de migration (pré/migration/post) | C | I | R | C | C | C | |
| Commande et livraison du matériel | I | I | R | I | I | I | R |
| **Déploiement** | | | | | | | |
| Déploiement réseau (câblage, équipements, VPN) | I | I | A | R | I | I | |
| Déploiement systèmes (virtualisation, stockage, AD, messagerie, postes) | I | I | A | I | R | I | |
| Réalisation de la GED sécurisée (Lot F) | A | C | R | I | C | C | |
| Déploiement cybersécurité (SOC/SIEM, EDR, IAM/MFA, PRA/PCA) | I | C | A | I | I | R | |
| Migration de l'application métier SolarisAid | C | I | A | I | R | C | |
| **Tests, Recette et Finalisation** | | | | | | | |
| Tests de déploiement par lot | I | I | A | R | R | R | |
| Cahier de tests et recette | A | C | R | C | C | C | |
| Validation client (PV de recette) | A | C | R | I | I | I | |
| Formation des utilisateurs | C | I | R | I | R | I | |
| Documentation d'installation et d'exploitation | I | I | R | C | C | C | |
| Contrat de maintenance | A | C | R | I | I | I | |
| Bilan financier et facturation | A | I | R | I | I | I | |

## Gestion des risques projet

À ne pas confondre avec les constats de l'audit de l'existant,
qui portent sur l'état du SI de Solaris. Cette section couvre les risques liés à la conduite du
projet lui-même (délais, ressources, budget, conduite du changement, réglementation).

### Échelle d'évaluation

| Valeur | Impact | Probabilité | Détection |
|:---:|---|---|---|
| 1 | Mineur, sans conséquence sur le planning | Improbable | Détecté très en amont |
| 2 | Faible, absorbable sans replanification | Peu probable | Signe avant-coureur identifiable |
| 3 | Notable, replanification d'une tâche | Probable | Signe avant-coureur difficilement décelable |
| 4 | Important, impact sur un jalon | Très probable | Aucun signe avant-coureur |
| 5 | Critique, remet en cause un livrable majeur ou la conformité réglementaire | Quasi certain | Détection impossible avant survenue |

Criticité = Impact × Probabilité (sur 25).

### Registre des risques

| # | Risque | Catégorie | Impact | Proba. | Criticité | Action de mitigation | Porteur | Criticité résiduelle |
|---|---|---|:---:|:---:|:---:|---|---|:---:|
| P1 | Retard de livraison du matériel réseau/serveurs | Logistique | 4 | 3 | 12 | Anticiper les commandes dès la fin de la conception, prévoir un stock tampon d'équipements critiques | Chef de projet | 4 |
| P2 | Indisponibilité d'un membre clé de l'équipe projet | Humain | 4 | 2 | 8 | Documentation continue, doublon de compétences entre les deux sous-équipes, plan de montée en charge | Chef de projet | 4 |
| P3 | Dépassement du budget alloué | Financier | 5 | 2 | 10 | Chiffrage détaillé par lot validé en COPIL, marge de 10 % provisionnée, suivi mensuel des dépenses | Chef de projet / DSI | 5 |
| P4 | Résistance au changement des équipes informatiques internes de Solaris | Organisationnel | 3 | 4 | 12 | Communication dès le lancement, association des équipes internes à l'audit et aux tests, plan de formation | DSI / Chef de projet | 3 |
| P5 | Incompatibilité de l'application métier SolarisAid avec la nouvelle infrastructure | Technique | 5 | 3 | 15 | Environnement de test dédié, tests de compatibilité avant migration en production, éditeur SolarisAid associé | Ing. Systèmes | 6 |
| P6 | Arrêt total d'un service pendant la migration (SolarisAid, gestion Oracle, messagerie), interdit par le cahier des charges | Opérationnel / Réglementaire | 5 | 2 | 10 | Migrations planifiées hors heures ouvrées, bascule progressive, plan de retour arrière testé | Chef de projet | 5 |
| P7 | Non-conformité réglementaire découverte tardivement (RGPD/CNIL, sûreté nucléaire, traçabilité des déchets, NIS2) | Réglementaire | 5 | 2 | 10 | Revue de conformité à chaque jalon avec la Direction QSE, veille réglementaire continue | Ing. Cybersécurité | 5 |
| P8 | Fuite ou perte de données pendant la phase de migration | Sécurité | 5 | 2 | 10 | Chiffrement des flux et supports de migration, contrôle d'intégrité post-migration, sauvegarde préalable systématique | Ing. Cybersécurité | 5 |
| P9 | Sous-estimation du périmètre lors de l'audit initial | Méthodologique | 3 | 2 | 6 | Grille d'audit exhaustive validée en amont, entretiens croisés avec plusieurs interlocuteurs par domaine | Chef de projet | 4 |
| P10 | Difficulté d'approvisionnement (pénurie composants) | Logistique | 3 | 3 | 9 | Identification de fournisseurs alternatifs, commande anticipée des équipements à délai long | Chef de projet | 6 |
| P11 | Perte de données lors de la migration de la base SQL Server 2012 | Technique | 5 | 2 | 10 | Sauvegarde complète avant migration, migration à blanc en environnement de test, contrôle de cohérence post-migration | Ing. Systèmes | 5 |
| P12 | Manque de compétences internes Solaris pour la reprise en MCO après le projet | Organisationnel | 3 | 3 | 9 | Plan de formation des équipes techniques internes, documentation d'exploitation détaillée, période de transfert de compétences | Chef de projet | 6 |

![Matrice de criticité des risques projet avant mitigation (impact × probabilité)](docs/figures/matrice-risques.png)

### Priorisation

Trois risques dépassent le seuil de criticité 12 avant mitigation (P4, P5, P1) et concentrent
l'attention du COPIL en début de projet. Le risque P5 (incompatibilité de SolarisAid), le plus critique du
registre, justifie la mise en place systématique d'un environnement de test isolé avant toute migration en
production, cohérent avec les étapes de pré-migration détaillées
plus loin dans le dossier.

## Diagramme de Gantt et gestion des ressources humaines

### Planning macro

Le projet est planifié sur 26 semaines (≈ 6 mois), du 5 janvier 2026 au 26 juin 2026, réparties en
six phases séquencées avec chevauchement limité entre la fin de l'audit et le début de la conception.

| Phase | Durée | Début | Fin |
|---|:---:|---|---|
| 1. Pilotage | 10 j | 05/01/2026 | 16/01/2026 |
| 2. Audit | 15 j | 19/01/2026 | 06/02/2026 |
| 3. Conception | 20 j | 09/02/2026 | 06/03/2026 |
| 4. Planification | 15 j | 09/03/2026 | 27/03/2026 |
| 5. Déploiement | 45 j | 30/03/2026 | 29/05/2026 |
| 6. Tests, Recette et Finalisation | 20 j | 01/06/2026 | 26/06/2026 |

Le diagramme de Gantt ci-dessous détaille les 25 tâches du projet, leurs dépendances (liens fin-début), les ressources affectées et les quatre jalons de pilotage : lancement, validation de l'architecture en COPIL, signature du PV de recette et clôture.

![Diagramme de Gantt du projet, du 5 janvier au 26 juin 2026](docs/figures/gantt.png)

### Détail des tâches et ressources assignées

| Phase | Tâche | Durée | Début | Fin | Ressource(s) |
|---|---|:---:|---|---|---|
| Pilotage | Cadrage du projet | 3 j | 05/01/2026 | 07/01/2026 | Chef de projet |
| Pilotage | Étude cahier des charges / besoin | 3 j | 08/01/2026 | 12/01/2026 | Chef de projet, équipe complète |
| Pilotage | PBS, WBS, OBS, RACI, Gantt, risques | 4 j | 13/01/2026 | 16/01/2026 | Chef de projet |
| Audit | Audit réseau | 8 j | 19/01/2026 | 28/01/2026 | Ing. Réseaux & Sécurité |
| Audit | Audit systèmes | 8 j | 19/01/2026 | 28/01/2026 | Ing. Systèmes & Virtualisation |
| Audit | Audit cybersécurité | 10 j | 19/01/2026 | 30/01/2026 | Ing. Cybersécurité / SOC |
| Audit | Rapport d'audit consolidé | 4 j | 03/02/2026 | 06/02/2026 | Chef de projet |
| Conception | Architecture réseau cible | 8 j | 09/02/2026 | 18/02/2026 | Ing. Réseaux & Sécurité |
| Conception | Architecture systèmes cible | 8 j | 09/02/2026 | 18/02/2026 | Ing. Systèmes & Virtualisation |
| Conception | Conception cybersécurité (SOC/SIEM, IAM) | 10 j | 09/02/2026 | 20/02/2026 | Ing. Cybersécurité / SOC |
| Conception | Conception de la GED sécurisée (Lot F) | 10 j | 09/02/2026 | 20/02/2026 | Chef de projet |
| Conception | Validation architecture (COPIL) | 3 j | 04/03/2026 | 06/03/2026 | Chef de projet, DSI, RSSI |
| Planification | Consultation fournisseurs / appel d'offres | 8 j | 09/03/2026 | 18/03/2026 | Chef de projet |
| Planification | Plan de migration | 5 j | 19/03/2026 | 25/03/2026 | Ing. Réseaux, Ing. Systèmes |
| Planification | Commande et livraison du matériel | 2 j | 26/03/2026 | 27/03/2026 | Chef de projet |
| Déploiement | Réseau (câblage, équipements, VPN, segmentation) | 15 j | 30/03/2026 | 17/04/2026 | Ing. Réseaux & Sécurité |
| Déploiement | Systèmes (virtualisation, stockage, AD, messagerie, postes) | 20 j | 30/03/2026 | 24/04/2026 | Ing. Systèmes & Virtualisation |
| Déploiement | Réalisation de la GED sécurisée (Lot F) | 30 j | 30/03/2026 | 08/05/2026 | Chef de projet |
| Déploiement | Cybersécurité (SOC/SIEM, EDR, IAM/MFA, PRA/PCA) | 20 j | 20/04/2026 | 15/05/2026 | Ing. Cybersécurité / SOC |
| Déploiement | Migration de SolarisAid | 10 j | 18/05/2026 | 29/05/2026 | Ing. Systèmes, Chef de projet |
| Tests/Recette | Tests de déploiement par lot | 8 j | 01/06/2026 | 10/06/2026 | Équipe complète |
| Tests/Recette | Cahier de tests et recette | 4 j | 11/06/2026 | 16/06/2026 | Chef de projet |
| Tests/Recette | Validation client (PV de recette) | 2 j | 17/06/2026 | 18/06/2026 | Chef de projet, DSI, RSSI |
| Tests/Recette | Formation des utilisateurs | 4 j | 19/06/2026 | 24/06/2026 | Ing. Systèmes & Déploiement |
| Tests/Recette | Documentation, contrat de maintenance, bilan financier | 2 j | 25/06/2026 | 26/06/2026 | Chef de projet |

### Gestion des ressources humaines

| Ressource | Rôle | Charge estimée sur le projet |
|---|---|:---:|
| Chef de projet / Ing. Architecture Système | Pilotage, cadrage, conception systèmes, conception et réalisation de la GED sécurisée, recette | 100 % |
| Ing. Réseaux & Sécurité | Audit et déploiement réseau, PRA/PCA réseau | 90 % |
| Ing. Cybersécurité / SOC | Audit et déploiement cybersécurité, SOC/SIEM | 95 % |
| Ing. Systèmes & Déploiement | Audit et déploiement systèmes, postes clients, formation | 90 % |

Le déploiement (phase 5, 45 jours) concentre la charge la plus forte et le plus grand nombre de tâches en
parallèle : les quatre ressources y sont mobilisées simultanément, avec un chevauchement volontaire
entre le déploiement réseau/systèmes (dès le 30/03) et le déploiement cybersécurité (à partir du 20/04),
ce dernier nécessitant que l'infrastructure cible soit en place. Cette charge concentrée constitue un point
de vigilance identifié dans le registre des risques (risque P2, indisponibilité
d'un membre clé de l'équipe).

## Démarche ITIL v4

Le cahier des charges impose que la démarche
projet s'appuie sur le référentiel ITIL v4. MOM-TECH structure donc le projet autour du Système de
Valeur des Services (SVS) et de sa chaîne de valeur des services (Service Value Chain), plutôt que
sur les seuls processus séquentiels historiques d'ITIL v3.

### Les quatre dimensions ITIL v4 appliquées au projet

| Dimension ITIL v4 | Application au projet Solaris |
|---|---|
| Organisations et personnes | OBS/RACI du projet, plan de formation, gestion du changement auprès des équipes internes (risque P4) |
| Information et technologie | Architecture réseau/systèmes cible, SOC/SIEM, GED sécurisée, outil de ticketing/monitoring (Lot H) |
| Partenaires et fournisseurs | Fournisseurs matériel/logiciel, FAI de secours, éditeur de SolarisAid |
| Flux de valeur et processus | WBS du projet, procédures de migration, procédures de gestion des incidents et des changements |

### Correspondance entre les phases du projet et la chaîne de valeur des services

| Phase du projet (WBS) | Activité de la chaîne de valeur ITIL v4 | Pratiques ITIL mobilisées |
|---|---|---|
| Pilotage | **Plan** | Gestion de portefeuille, gestion des risques |
| Audit | **Engage** | Gestion des niveaux de service, gestion des relations |
| Conception | **Design & Transition** | Gestion de la sécurité de l'information, gestion de la continuité de service |
| Planification | **Obtain/Build** | Gestion des fournisseurs, gestion des déploiements |
| Déploiement | **Obtain/Build** puis **Deliver & Support** | Gestion des déploiements, gestion des changements (*Change Enablement*), gestion des mises en production |
| Tests, Recette et Finalisation | **Deliver & Support** | Gestion des incidents, gestion des problèmes, centre de services (*Service Desk*), amélioration continue |

### Pratiques ITIL v4 clés pour ce projet

- **Gestion des changements (Change Enablement)** : chaque intervention en production (migration
  réseau, bascule SolarisAid) est soumise à une procédure de changement documentée, validée en COPIL,
  avec un plan de retour arrière, directement lié à l'exigence contractuelle de ne jamais arrêter
  totalement un service.
- **Gestion de la sécurité de l'information** : intégrée dès la phase de conception (SOC/SIEM, IAM/MFA,
  GED sécurisée), selon le principe de sécurité dès la conception appliqué par MOM-TECH.
- **Gestion de la continuité des services** : formalisation du PRA/PCA avec RPO/RTO définis par service
  (cf. Lot G), répondant au constat d'audit S8/C3.
- **Gestion des niveaux de service (SLM)** : indicateurs de suivi définis dans la gestion de projet
  et futurs SLA du contrat de maintenance.
- **Amélioration continue** : revue de fin de projet et recommandations de veille technologique
  (cf. cahier des charges §3.1), transmises à Solaris pour le maintien en conditions opérationnelles.

### Principes directeurs ITIL v4 retenus

1. **Se concentrer sur la valeur** : chaque lot est priorisé selon son impact sur la conformité et la
   continuité de service (cf. priorisation de l'audit).
2. **Partir de l'existant** : l'audit exhaustif précède toute proposition de solution.
3. **Progresser de manière itérative avec retour d'expérience** : déploiement par lot, avec tests
   intermédiaires avant la recette finale.
4. **Collaborer et favoriser la visibilité** : COPIL mensuel, RACI partagé entre Solaris et MOM-TECH.
5. **Penser et travailler de façon globale** : coordination systématique entre les deux sous-équipes
   (Architecture Système / Réseau & Sécurité) sur les sujets transverses (PRA/PCA, GED).
6. **Rester simple et pratique** : solutions dimensionnées au besoin réel de Solaris, sans
   sur-ingénierie (cf. arbitrages du bilan financier).
7. **Optimiser et automatiser** : supervision centralisée (Lot H), gestion automatisée des correctifs et du
   parc (Lot I/J).

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# 4. Audit de l'existant

## Audit de l'existant : Solaris

Cette section détaille l'audit mené par MOM-TECH conformément à la méthode décrite dans
l'étude du cahier des charges : inventaire
exhaustif, entretiens avec les parties prenantes, analyse des écarts, restitution structurée.

L'audit couvre les trois domaines du périmètre (lots principaux, lots complémentaires, cybersécurité) sur
les deux sites de Solaris :

- Audit réseau
- Audit systèmes
- Audit cybersécurité
- Conclusion de l'audit : synthèse des constats et matrice de criticité, base des
  propositions de solutions

### Périmètre et méthode de réalisation

| Site | Rôle | Population | Éléments audités |
|---|---|---|---|
| Paris (siège) | Direction, DSI, fonctions support, équipes des quatre plateformes, salle serveurs principale : un seul immeuble | ≈ 850 utilisateurs | Réseau cœur, serveurs, sécurité, postes PC et Mac, impression |
| Lyon (site secondaire) | Équipes opérationnelles et commerciales régionales | ≈ 130 utilisateurs | Réseau local, anciens serveurs locaux, partage « sauvage », liaison au siège |

L'audit a été mené par les deux sous-équipes projet, en s'appuyant sur : la documentation existante
fournie par la DSI de Solaris, des relevés techniques sur site (câblage, baies, configurations
d'équipements), des entretiens avec le Responsable Infrastructure & Réseau, le RSSI, la direction QSE, les
responsables des quatre plateformes et un panel d'utilisateurs représentatif de chaque service, dont la
direction financière (modèles Excel de simulation) et les équipes de création (postes Mac).

Les entretiens sont complétés par un questionnaire en ligne adressé à l'ensemble des collaborateurs :
lenteurs ressenties et moments de la journée concernés, applications utilisées, besoins de mobilité et de
travail à distance, difficultés d'accessibilité éventuelles. Ses résultats ont servi à définir les profils
d'usage du Lot B et les besoins d'accès distants.

## Audit réseau

### 1. Architecture réseau actuelle

L'infrastructure réseau de Solaris repose sur une architecture à trois niveaux (cœur, distribution,
accès), présente uniquement au siège de Paris et faiblement redondante ; le site de Lyon ne dispose
que d'un niveau d'accès raccordé au siège par un lien VPN unique. Le réseau local est un Ethernet mixte :
**liens de terminaison en 100BaseTX** (100 Mbit/s vers les postes) et dorsale en 1000BaseTX.

![Architecture réseau existante et points de défaillance relevés lors de l'audit](docs/figures/reseau-existant.png)

### 2. Segmentation réseau actuelle

La segmentation est quasi inexistante : quelques VLAN ont été créés au fil du temps (postes utilisateurs,
serveurs, invités) sans plan d'adressage documenté ni cohérence entre les deux sites. Aucune DMZ
formalisée n'isole les services exposés (portail intranet/extranet) du réseau interne. Les flux de
l'application métier SolarisAid (intranet et CRM) et ceux des quatre plateformes, dont la plateforme
radioactive, transitent sur le même réseau que la bureautique et les invités, sans cloisonnement dédié,
un écart majeur au regard de la confidentialité extrême exigée par le cahier des charges.

### 3. Inventaire des équipements réseau

| Équipement | État matériel | Marque | Modèle | Quantité | État de la garantie |
|---|---|---|---|---|---|
| Switch cœur (N3) | Souhait de remplacement | Cisco | Catalyst 3560-X | 1 (siège uniquement) | Expirée |
| Switch distribution | Utilisable | Cisco | Catalyst 2960-X | 6 (siège) | Expire bientôt |
| Switch accès : siège | Souhait de remplacement | Cisco | Catalyst 2960 (48 ports 100BaseTX) | 22 | Expirée |
| Switch accès : Lyon | Souhait de remplacement | Cisco | Catalyst 2960 (48 ports 100BaseTX) | 4 | Expirée |
| Routeurs | Souhait de remplacement | Cisco | ISR 2911 | 2 (1 par site) | Expirée |
| Pare-feu | Souhait de remplacement | Fortinet | FortiGate 100E | 1 (siège uniquement) | Expirée |
| Points d'accès Wi-Fi | Performant | Cisco | Aironet 2802 | 22 (18 siège / 4 Lyon) | Active |
| Câblage | Souhait de remplacement | — | Catégorie 5e | — | N/A |
| Ligne Internet : siège | Utilisable, sans secours | Orange Business | Fibre 1 Gbps symétrique | 1 lien | N/A |
| Ligne Internet : Lyon | Utilisable, sans secours | Orange Business | Fibre 200 Mbps symétrique | 1 lien | N/A |
| Lien VPN inter-sites | Utilisable, non redondant | — | IPsec site-to-site | 1 tunnel | N/A |

*Légende : État de la garantie, Expirée / Expire bientôt / Active.*

### 4. Les liens VPN

Le lien VPN IPsec entre le siège et Lyon est l'unique voie d'accès du site secondaire à l'annuaire Active
Directory, à la messagerie, au serveur de fichiers et à l'application SolarisAid. Aucune redondance
n'est en place (pas de second tunnel, pas de FAI de secours) : une rupture de ce lien isole intégralement
le site de Lyon, y compris pour le suivi des demandes de prise en charge des clients, alors que le
cahier des charges interdit l'arrêt total d'un service.

### 5. Mesures de charge et usages observés

Les relevés de trafic effectués pendant une semaine confirment les symptômes décrits par le cahier des
charges :

- **lien VPN saturé** aux heures d'arrivée (8 h 30 – 9 h 30) : ouverture des sessions, profils itinérants
  et scripts de connexion des utilisateurs de Lyon, qui interrogent le contrôleur de domaine et le
  serveur de fichiers du siège ;
- **liens de terminaison à 100 Mbit/s** saturés lors des transferts de fichiers volumineux (création
  graphique et vidéo, rapports techniques des plateformes) ;
- **partage « sauvage »** monté depuis Lyon sur un ancien serveur local, hors annuaire et hors sauvegarde ;
- **connexions en 4G** depuis des smartphones utilisés en partage de connexion, et dépôts de fichiers sur
  des partages FTP temporaires prévus pour les liens de secours : ces flux échappent au pare-feu, au
  filtrage et aux sauvegardes.

### 6. Constats de l'audit réseau

| # | Constat | Risque associé | Criticité |
|---|---|---|---|
| R1 | Switch cœur unique, sans redondance (pas de stack ni de VSS) | Panne totale du réseau siège | Élevée |
| R2 | Pare-feu unique, présent uniquement au siège | Site de Lyon non protégé en direct, dépendance totale au VPN | Élevée |
| R3 | Lien VPN inter-sites unique, sans secours | Isolement du site de Lyon en cas de rupture | Élevée |
| R4 | FAI unique par site, sans lien de secours | Perte d'accès Internet = perte de service pour les deux sites | Élevée |
| R5 | Absence de segmentation/DMZ formalisée | Données des plateformes sensibles non isolées, surface d'attaque élargie | Élevée |
| R6 | Équipements cœur/routeurs/pare-feu hors garantie | Absence de support constructeur en cas de panne | Moyenne |
| R7 | Câblage catégorie 5e vieillissant | Limitation de débit, fiabilité réduite | Moyenne |
| R8 | Liens de terminaison en 100BaseTX et VPN saturé aux heures de pointe | Lenteurs générales, applications qui ne répondent plus, contournements en 4G | Élevée |

Ces constats alimentent directement la conclusion de l'audit et la proposition de
solutions du lot A, Architecture réseau.

## Audit systèmes

### 1. Audit serveurs

#### 1.1 Salle serveurs : siège de Paris

| Rôle | Système | Quantité | Constat |
|---|---|---|---|
| Applications de gestion administrative/financière, paye | Linux (bases Oracle) | 2 serveurs | Fonctionnels mais non documentés, montée de version Oracle non planifiée |
| Serveur de fichiers | Windows Server 2016 | 1 serveur | Point de défaillance unique, pas de cluster |
| Messagerie, applications web, fax, bases des applications métier | Windows Server (rack) | ≈ 10 serveurs | Mutualisation excessive de rôles sur des serveurs physiques vieillissants, saturés aux heures de pointe |
| Serveur d'impression | Windows Server + application propriétaire | 1 serveur | Gère les impressions en quantité des deux sites ; point de défaillance unique, éditeur de l'application non identifié |
| Serveur de fax | Windows Server (rack) | 1 serveur | Carte fax et lignes analogiques vieillissantes, usage résiduel |
| Base applicative **SolarisAid** | SQL Server 2012 | 1 instance | Version en fin de support étendu, faille de sécurité potentielle |
| Contrôleur de domaine (AD) | Windows Server 2016 | 1 (siège), 1 (Lyon) | Réplication AD fonctionnelle mais aucun test de bascule documenté |
| Anciens serveurs locaux : Lyon | Windows Server 2008 / 2012 | 3 serveurs | Toujours actifs, rôle inconnu des équipes, non documentés ; l'un d'eux porte le partage « sauvage » de Lyon |
| Messagerie | Exchange 2013 | 1 serveur | Version obsolète, fin de support Microsoft dépassée |

#### 1.2 Stockage et sauvegarde

- L'ensemble des données est stocké sur une seule baie de stockage (SAN), sans réplication vers un
  second équipement : point de défaillance unique critique pour des données soumises à des obligations de
  traçabilité et de conservation (registres de déchets dangereux, dossiers de la plateforme radioactive).
  La baie, saturée, explique une partie des fichiers annoncés verrouillés, impossibles à ouvrir ou disparus.
- Les sauvegardes sont réalisées par deux robots de sauvegarde (bandes), mais les bandes sont
  **conservées dans les sous-sols du siège**, aucune copie externalisée (« règle 3-2-1 » non respectée).
- Aucun RPO/RTO formalisé n'existe à ce jour ; aucun test de restauration documenté n'a été retrouvé.

#### 1.3 Salle serveurs : équipements généraux

| Équipement | État constaté |
|---|---|
| Climatisation | Présente, redondance non vérifiée |
| Onduleurs | Présents, autonomie non documentée, pas de test de coupure récent |
| Baies | Occupation proche de la saturation, pas de marge d'évolution |

### 2. Audit des services

| Service | Constat |
|---|---|
| Active Directory / DNS / DHCP | Fonctionnels, mais schéma AD non révisé depuis plusieurs années ; pas de politique de mots de passe renforcée ; pas de MFA |
| Messagerie (Exchange 2013) | Version obsolète, absence de filtrage anti-phishing avancé, cible privilégiée d'attaques par ingénierie sociale |
| Serveur de fichiers | Pas de quotas ni de classification des données, arborescence de partages non documentée, aucun versionnement ; doublons créés par les utilisateurs qui renomment leurs fichiers au lieu de les remplacer |
| Partage « sauvage » de Lyon | Monté par l'équipe de Lyon sur un ancien serveur local, hors annuaire, hors sauvegarde et hors supervision |
| Impression | Serveur Windows unique et application propriétaire pour les impressions en quantité des deux sites ; aucune gestion des files ni des quotas |
| Fax | Serveur dédié, usage résiduel (quelques établissements de santé et administrations) |
| Sauvegarde | Cf. §1.2 : absence de copie externalisée et de PRA formalisé |
| Déploiement et mises à jour | Pas d'outil centralisé de gestion des correctifs (WSUS/SCCM absent ou non exploité) |

### 3. Audit postes clients

| Élément | Constat |
|---|---|
| Système d'exploitation | Windows 8 (fin de support Microsoft dépassée) sur ≈ 850 PC, bureaux et portables, issus de configurations différentes ; Mac pour les équipes de création |
| Suite bureautique | Hétérogène : Office 2007 sur la plupart des services, Office 2016 (Wintel), Office 2011 (Mac), OpenOffice 3 |
| Logiciels de création | Adobe CS3 Pro et outils Apple d'édition vidéo, versions anciennes non supportées |
| Navigateurs | Internet Explorer 7 et 9 : versions obsolètes et non sécurisées |
| Ancienneté du matériel | Achats étalés entre 2006 et 2016, sans politique de renouvellement |
| Compatibilité applicative | Anciens modèles Excel de simulation financière (macros) inutilisables ; en 2018, une trentaine d'utilisateurs n'ont plus pu utiliser leur application métier après un renouvellement de postes : retour aux anciennes machines, nouvelles acquisitions remisées et achetées en pure perte |
| Antivirus | Présent mais géré poste par poste, sans console centrale ni visibilité SOC |
| Gestion du parc | Pas d'inventaire centralisé (pas d'outil de type GLPI en place) |

### 4. Constats de l'audit systèmes

| # | Constat | Risque associé | Criticité |
|---|---|---|---|
| S1 | Baie de stockage unique, saturée, sans réplication | Perte de données en cas de sinistre matériel, fichiers verrouillés ou disparus | Élevée |
| S2 | Sauvegardes sur bandes conservées sur site, sans copie externalisée | Perte de données en cas de sinistre du siège (incendie, dégât des eaux) | Élevée |
| S3 | SQL Server 2012 (hébergeant SolarisAid) en fin de support | Vulnérabilités non corrigées sur un système critique | Élevée |
| S4 | Exchange 2013 obsolète | Exposition accrue au phishing et compromission de comptes | Élevée |
| S5 | Windows 8 et IE7/IE9 sur les postes clients | Absence de correctifs de sécurité récents | Élevée |
| S6 | Absence d'outil centralisé de gestion des correctifs | Délai de correction des vulnérabilités non maîtrisé | Moyenne |
| S7 | Absence d'outil de gestion de parc (inventaire) | Difficulté de pilotage du cycle de vie matériel/logiciel | Moyenne |
| S8 | Aucun RPO/RTO formalisé, pas de test de restauration | Incapacité à garantir une reprise d'activité maîtrisée | Élevée |
| S9 | Anciens serveurs de Lyon actifs sans rôle connu ; partage « sauvage » hors gestion centrale | Données hors sauvegarde, failles non corrigées, coûts cachés | Élevée |
| S10 | Parc PC/Mac et suites hétérogènes ; compatibilité des applications jamais testée (échec de 2018, modèles Excel) | Nouvel échec de déploiement, matériel acheté en pure perte | Moyenne |
| S11 | Serveurs d'impression et de fax uniques et vieillissants | Arrêt des impressions en quantité des deux sites | Moyenne |

Ces constats alimentent la conclusion de l'audit et les propositions des lots
B (postes clients),
C (Office 365),
lots complémentaires 1 à 6 et
Lot G (PRA/PCA).

## Audit cybersécurité

### 1. Contexte de l'audit

Le traitement des déchets est une activité sensible : la directive européenne NIS2 range la gestion
des déchets parmi les secteurs dont la cybersécurité doit être renforcée, et la plateforme radioactive
manipule des informations dont la diffusion intéresse la sûreté et la sécurité nucléaires. Les menaces
principales sont le rançongiciel (arrêt de la prise en charge des déchets, perte des registres de
traçabilité), l'espionnage industriel (recherche et développement du tri sélectif, contrats clients) et
l'hameçonnage ciblé (*spear phishing*). L'audit cybersécurité évalue le niveau de maturité de Solaris
au regard de ces menaces et des exigences applicables (RGPD et CNIL, sûreté nucléaire, traçabilité des
déchets dangereux, secret des affaires, NIS2), en s'appuyant sur les recommandations de l'ANSSI.

### 2. Audit organisationnel et physique

#### 2.1 Organisation de la sécurité

Un RSSI est en poste au sein de la Direction QSE, mais ne dispose ni d'équipe dédiée,
ni d'outillage de supervision (pas de SOC/SIEM). Aucune politique de sécurité des systèmes
d'information (PSSI) formalisée et diffusée n'a été retrouvée ; les pratiques de sécurité reposent
largement sur des habitudes non documentées.

#### 2.2 Audit physique

| Élément | Constat |
|---|---|
| Accès à la salle serveurs | Contrôle par badge, sans registre de traçabilité horodaté exploité |
| Vidéosurveillance | Présente aux entrées du bâtiment, absente en salle serveurs |
| Gestion des visiteurs | Pas de procédure formalisée d'accompagnement des prestataires externes |

### 3. Audit technique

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

### 4. Analyse de l'audit : niveau de maturité

Le niveau de maturité cybersécurité de Solaris est jugé insuffisant au regard de la confidentialité
extrême de ses données : absence de détection (pas de SOC/SIEM), absence de plan de continuité formalisé,
authentification faible (pas de MFA), absence de gestion sécurisée des documents sensibles, usages
parallèles (4G, FTP, partage « sauvage ») hors de tout contrôle. Comme le souligne le cahier des charges,
le non-respect des règles de la CNIL expose Solaris à de lourdes sanctions financières et réputationnelles ;
s'y ajoutent les obligations de NIS2 et le risque d'atteinte à la sûreté nucléaire en cas de fuite.

### 5. Constats de l'audit cybersécurité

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

Ces constats sont consolidés dans la conclusion de l'audit et traités par les lots
D (antivirus/EDR), E (IDS/IPS), F (audit de sécurité),
G (PRA/PCA), ainsi que par la [préparation de la cybersecurity framework et la mise en
place du SOC](../05-solutions/).

## Conclusion de l'audit : synthèse et priorisation

### Synthèse consolidée des constats

| # | Domaine | Constat | Criticité | Lot(s) associé(s) |
|---|---|---|---|---|
| R1 | Réseau | Switch cœur unique, sans redondance | Élevée | Lot A |
| R2 | Réseau | Pare-feu unique, absent à Lyon | Élevée | Lot A |
| R3 | Réseau | Lien VPN inter-sites unique, non redondant | Élevée | Lot A, Lot G |
| R4 | Réseau | FAI unique par site, sans secours | Élevée | Lot A |
| R5 | Réseau | Absence de segmentation/DMZ | Élevée | Lot A |
| R8 | Réseau | Liens 100BaseTX et VPN saturés : lenteurs, contournements en 4G | Élevée | Lot A, Lot H |
| S1 | Systèmes | Baie de stockage unique | Élevée | Lot 1 |
| S2 | Systèmes | Sauvegardes sans copie externalisée | Élevée | Lot 1, Lot G |
| S3 | Systèmes | SQL Server 2012 en fin de support (SolarisAid) | Élevée | Lot 5 |
| S4 | Systèmes | Exchange 2013 obsolète | Élevée | Lot 4 |
| S5 | Systèmes | Windows 8 / IE7-9 sur les postes | Élevée | Lot B, Lot J |
| S8 | Systèmes | Aucun RPO/RTO formalisé | Élevée | Lot G |
| S9 | Systèmes | Anciens serveurs de Lyon sans rôle connu, partage « sauvage » | Élevée | Lot I, Lot 3 |
| C1 | Cybersécurité | Absence de SOC/SIEM | Élevée | SOC (§7 cahier des charges) |
| C2 | Cybersécurité | Absence de MFA | Élevée | Lot C, Lot F |
| C3 | Cybersécurité | Absence de PRA/PCA formalisé | Élevée | Lot G |
| C4 | Cybersécurité | Absence d'EDR/XDR centralisé | Élevée | Lot D |
| C5 | Cybersécurité | Documents sensibles non classifiés, sans GED | Élevée | Lot F / GED sécurisée |
| C8 | Cybersécurité | Absence de gestion des comptes à privilèges | Élevée | Lot F |
| C9 | Cybersécurité | Informatique parallèle : 4G, FTP, fichiers locaux | Élevée | Lot A, Lot C, Lot 1 |
| C10 | Cybersécurité | Non-conformité RGPD/CNIL | Élevée | Lot F, SOC |
| R6 | Réseau | Équipements hors garantie | Moyenne | Lot A, Lot I |
| R7 | Réseau | Câblage vieillissant | Moyenne | Lot A |
| S6 | Systèmes | Absence d'outil centralisé de correctifs | Moyenne | Lot J |
| S7 | Systèmes | Absence d'outil de gestion de parc | Moyenne | Lot I |
| S10 | Systèmes | Parc et suites hétérogènes, compatibilité jamais testée (échec de 2018) | Moyenne | Lot B, Lot J |
| S11 | Systèmes | Serveurs d'impression et de fax uniques | Moyenne | Lot B, Lot 6 |
| C6 | Cybersécurité | Absence de PSSI formalisée | Moyenne | Lot F |
| C7 | Cybersécurité | Sensibilisation insuffisante | Moyenne | Formation utilisateurs |

### Priorisation

Sur les 29 constats relevés, vingt et un sont classés en criticité élevée (6 pour le réseau, 7 pour
les systèmes, 8 pour la cybersécurité) et huit en criticité moyenne. Les constats élevés concernent en priorité la résilience du réseau
inter-sites, la continuité d'activité (PRA/PCA, sauvegarde), la détection des incidents (SOC/SIEM), le
contrôle des accès (MFA, PAM) et la protection des documents sensibles (GED sécurisée), autant de
points directement liés aux exigences du cahier des charges : confidentialité extrême des données,
RGPD et CNIL, sûreté nucléaire, traçabilité des déchets dangereux et NIS2. Viennent ensuite les causes
des lenteurs et des pertes de fichiers décrites par les utilisateurs (liens sous-dimensionnés, baie
saturée, partage « sauvage »), qui pèsent directement sur la productivité.

Cette priorisation guide l'ordre de traitement retenu dans les propositions de solutions
et sera reprise dans le diagramme de Gantt de la gestion de projet pour
séquencer les lots à plus fort enjeu de conformité et de continuité en début de déploiement.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# 5. Propositions de solutions

## Propositions de solutions

Chaque lot du cahier des charges est traité
individuellement, avec les mêmes choix technologiques d'un lot à l'autre :

- **Réseau** : Cisco (cœur/distribution/accès) + Fortinet (pare-feu/IPS), en cohérence avec le parc
  existant et les compétences de l'équipe Réseau & Sécurité.
- **Virtualisation & stockage** : VMware vSphere + Veeam Backup & Replication, pour un cluster haute
  disponibilité répliqué entre les deux sites (socle du PRA/PCA).
- **Identité, bureautique & sécurité applicative** : socle Microsoft 365 E5 / Microsoft Entra ID
  (ex-Azure AD), bureautique, messagerie, IAM/MFA, EDR (Defender for Endpoint), protection des
  données (Purview DLP) s'appuient sur la même plateforme, ce qui simplifie l'administration, réduit
  le nombre d'éditeurs et permet une intégration native avec le SOC. La GED sécurisée est réalisée par
  MOM-TECH (ateliers Word/Excel/PowerPoint intégrés) et s'appuie sur Entra ID pour la gouvernance des accès
  privilégiés.
- **Supervision & SOC** : Microsoft Sentinel (SIEM/SOAR avec détection assistée par IA : UEBA), au
  cœur de l'expertise IA de MOM-TECH, complété par PRTG/Zabbix pour la supervision infrastructure et
  GLPI pour la gestion de parc et le ticketing.

Ce choix limite la fragmentation technologique (un nombre d'éditeurs réduit = moins de failles
d'intégration, conformément au constat d'audit sur l'hétérogénéité du SI existant) tout en couvrant
l'ensemble des exigences réglementaires identifiées dans l'audit : RGPD et CNIL, sûreté nucléaire,
traçabilité des déchets dangereux, secret des affaires et NIS2.

### Lots principaux

| Lot | Objet | Solution retenue | Constats traités |
|---|---|---|---|
| A | Architecture réseau, DHCP/DNS | Cisco Catalyst 9000 + Fortinet FortiGate HA, VLAN/DMZ, double lien FAI, accès à 1 Gbit/s, kits de sites temporaires | R1-R8, C9 |
| B | Postes clients (léger/lourd) | Windows 11 et macOS gérés, VDI (VMware Horizon) pour les métiers sensibles, impression gérée | S5, S10, S11 |
| C | Bureautique Office 365 + identité | Microsoft 365 E5, Entra ID hybride, Conditional Access MFA, OneDrive/SharePoint à la place du FTP | S5, C2, C9 |
| D | Antivirus/EDR centralisé | Microsoft Defender for Endpoint (XDR) | C4 |
| E | Système de prévention d'intrusion | Fortinet IPS (FortiGate) + Defender complémentaire | R5, C1 |
| F | Audit de sécurité + GED sécurisée | Méthodologie d'audit continue + GED sécurisée MOM-TECH (ateliers Word/Excel/PowerPoint) + Purview DLP et Entra PIM | C2, C5, C6, C8, C10 |
| F (suite) | Réalisation de la GED sécurisée | Next.js + PostgreSQL : ateliers documentaires, RLS, TOTP, audit immuable, signature, courrier | C2, C5, C8 |
| G | PRA / PCA | Cluster VMware répliqué + Veeam, RPO/RTO définis | S1, S2, S8, C3 |
| H | Monitoring et ticketing | PRTG/Zabbix + GLPI | S6, S7, R8 |
| I | Gestion de parc et contrat de maintenance | GLPI + contrat de maintenance MOM-TECH, inventaire et retrait des anciens serveurs de Lyon | S7, R6, S9 |
| J | Déploiements et mises à jour | Microsoft Intune + WSUS, pilotes de compatibilité avant tout déploiement | S6, S10 |

### Lots complémentaires

| Lot | Objet | Solution retenue | Traitement |
|---|---|---|---|
| 1 | Stockage et sauvegarde | Baies répliquées + Veeam (règle 3-2-1-1), copie immuable cloud | **Approfondi** (constats S1/S2) |
| 2 | Annuaire LDAP | Active Directory modernisé + Entra ID Connect | Synthétique |
| 3 | Virtualisation | Cluster VMware vSphere HA/DRS, consolidation des serveurs rack et de Lyon | Synthétique (S9) |
| 4 | Messagerie | Exchange Online + Defender for Office 365 | Synthétique |
| 5 | Bases de données | SQL Server 2022 Always On (SolarisAid), Oracle 19c | Synthétique |
| 6 | VOIP | Microsoft Teams Phone + SBC, fax dématérialisé | Synthétique (S11) |

Conformément au cahier des charges (§4.4), le lot 1 (Stockage et sauvegarde) est le lot
complémentaire approfondi : il répond aux constats d'audit les plus critiques (baie unique, sauvegarde
sans copie externalisée) et conditionne directement le PRA/PCA. Sa [procédure de mise en œuvre
détaillée](../09-procedures/) est fournie dans la section Procédures.

### Cybersécurité (hors lots A-J)

- Préparation de la cybersecurity framework et mise en place du SOC
  (cahier des charges §5, §6, §7)
- Exigences transverses : RSE, accessibilité et travail à distance

## Lot A : Architecture réseau (switches, routeurs, DMZ, accès distants) et services DHCP/DNS

### Constats traités

R1 (switch cœur unique), R2 (pare-feu unique), R3 (VPN non redondant), R4 (FAI unique), R5 (absence de
segmentation/DMZ), R6 (équipements hors garantie), R7 (câblage vieillissant), R8 (liens 100BaseTX et VPN
saturés), C9 (connexions 4G et partages FTP), cf. audit réseau.

### Solution proposée

#### Cœur et distribution

- **Cœur de réseau (N3)** : 2 × Cisco Catalyst 9300 en stack (StackWise Virtual) par site → élimine le
  point de défaillance unique R1.
- **Distribution** : Cisco Catalyst 9200, redondance des uplinks vers le cœur.
- **Accès** : Cisco Catalyst 9200L PoE+ en 1 Gbit/s vers chaque poste (fin des liens de terminaison
  100BaseTX, constat R8) et uplinks 10 Gbit/s vers le cœur ; le PoE+ alimente les bornes Wi-Fi et les
  futurs postes Teams Phone (cf. Lot 6).

#### Sécurité périmétrique

- **Pare-feu** : cluster Fortinet FortiGate 200F en haute disponibilité (HA actif/passif) sur chaque
  site (siège et Lyon, corrigeant R2) intégrant le module IPS (cf. Lot E).
- **DMZ** dédiée pour les services exposés (portail intranet/extranet), isolée du réseau interne et des
  flux des plateformes sensibles, corrige R5.

#### Segmentation

Plan d'adressage VLAN unifié entre les deux sites :

| VLAN | Usage | Isolation |
|---|---|---|
| VLAN 10 | Postes bureautique | ACL inter-VLAN restrictives |
| VLAN 20 | Métiers sensibles : serveurs SolarisAid et applications de gestion Oracle, postes de la plateforme radioactive | Isolé, accès filtré par pare-feu applicatif |
| VLAN 30 | Serveurs | Isolé, accès administrateurs uniquement |
| VLAN 40 | Wi-Fi invités | Accès Internet uniquement, aucun accès au LAN interne |
| VLAN 50 | Téléphonie (VOIP) | QoS dédiée |
| VLAN 99 | Management des équipements | Accès restreint (bastion/PAM, cf. Lot F) |

#### Connectivité et redondance

- **Liaison inter-sites** : 2 tunnels IPsec redondants entre Paris et Lyon, sur deux fournisseurs d'accès
  distincts (corrige R3 et R4), avec bascule automatique par routage à métrique.
- **Accès Internet** : double lien FAI par site (opérateur principal + opérateur de secours).
- **DHCP/DNS** : services Windows en DHCP failover (un serveur par site, réplication de la base de
  baux) et DNS répliqué sur les deux contrôleurs de domaine (cf. Lot 2).
- **Câblage** : remplacement du câblage catégorie 5e par du catégorie 6A, corrigeant R7.
- **Fin de l'informatique parallèle** (C9) : les liens de secours ne portent plus de partages FTP ; les
  échanges de fichiers passent par OneDrive et SharePoint (Lot C), et le
  Wi-Fi d'entreprise (802.1X) offre un débit suffisant pour que le recours à la 4G n'ait plus de raison
  d'être. Le pare-feu bloque les protocoles FTP sortants non autorisés.

#### Situations de crise : mobilité et sites temporaires

Le cahier des charges demande de pouvoir déployer rapidement des sites temporaires ou fixes et
d'équiper les équipes mobiles sur le terrain. MOM-TECH prévoit un kit de site temporaire préparé
à l'avance : un FortiGate 40F avec modem 4G/5G intégré, un commutateur PoE et une borne Wi-Fi. Le kit
se configure seul à sa mise sous tension (FortiZTP, *zero-touch provisioning*) : il monte un tunnel IPsec
vers les deux sites et applique la politique de sécurité centrale. Un site temporaire est ainsi
opérationnel en moins d'une heure, sans intervention d'un ingénieur sur place. Les agents sur le terrain
utilisent des portables gérés par Intune et le VPN FortiClient (cf. exigences transverses).

### Justification du choix

Le maintien de la marque Cisco pour le réseau capitalise sur les compétences déjà en place chez
Solaris et limite la courbe d'apprentissage pour l'équipe interne qui reprendra l'exploitation en fin de
projet (cf. risque P12). Le choix Fortinet pour la sécurité périmétrique s'appuie sur sa forte
intégration avec Fortinet FortiAnalyzer, dont les journaux alimenteront directement le SIEM
(cf. Microsoft Sentinel).

### Bénéfices attendus

- Suppression de tous les points de défaillance unique identifiés lors de l'audit.
- Réduction de la surface d'attaque par segmentation stricte des flux des plateformes sensibles.
- Fin des lenteurs liées au réseau : accès à 1 Gbit/s, liaison inter-sites doublée (gain de performance
  mesuré au §3.1 du cahier des charges).
- Respect de l'exigence du cahier des charges : aucun arrêt total d'un service.
- Capacité à ouvrir un site temporaire en moins d'une heure en situation de crise.

## Lot B : Déploiement des postes clients : client léger / client lourd

### Constats traités

S5 (Windows 8 obsolète, navigateurs non sécurisés), S10 (parc PC/Mac hétérogène, compatibilité jamais
testée), S11 (serveur d'impression unique), cf.
audit systèmes.

### Solution proposée

Une approche mixte client léger / client lourd, selon le profil d'usage :

| Profil | Population | Solution |
|---|---|---|
| Métiers sensibles (équipes des plateformes radioactive, chimique et médicale, gestion financière, paye) | ≈ 600 postes | **Client léger / VDI** (VMware Horizon), aucune donnée sensible stockée localement |
| Fonctions support, commerciaux, équipes de terrain, direction, informatique | ≈ 320 postes | **Client lourd** Windows 11 Entreprise, chiffrement BitLocker |
| Création graphique et vidéo (communication, marketing) | ≈ 60 postes | **Mac** récents gérés par Intune, chiffrement FileVault, Adobe Creative Cloud à la place d'Adobe CS3 |

- Image système standardisée, déployée via Microsoft Intune / MDT (cf. Lot J).
- Suite bureautique unifiée : Microsoft 365 Apps (cf. Lot C).
- Navigateur unique et à jour (Microsoft Edge, mises à jour automatiques).
- Postes clients légers administrés depuis le datacenter (cluster VMware, cf. Lot 3) :
  aucune information persistée sur le poste physique, ce qui réduit fortement le risque en cas de vol ou
  de perte, essentiel pour les données de la plateforme radioactive.
- **Compatibilité testée avant tout déploiement**, pour ne pas reproduire l'échec de 2018 : inventaire
  des applications de chaque service, tests sur un pilote de 30 utilisateurs (dont ceux qui avaient
  demandé le retour à leur ancien poste), validation par le service avant généralisation
  (cf. Lot J). Les postes achetés en 2018 et remisés sont
  réévalués : ceux qui supportent Windows 11 sont réemployés.
- **Impression gérée** : le serveur d'impression unique devient une machine virtuelle redondée sur le
  cluster (Lot 3), qui conserve l'application
  propriétaire des impressions en quantité ; la bureautique passe par Microsoft Universal Print
  (inclus dans Microsoft 365), avec impression sécurisée libérée au badge et recto verso par défaut.

### Justification

Le client léger pour les métiers manipulant des données sensibles répond directement à l'exigence de
« confidentialité extrême » du cahier des charges et facilite la conformité RGPD (les données ne quittent
jamais l'environnement contrôlé du centre de données). Les Mac sont conservés pour les équipes de création,
dont les outils Apple d'édition vidéo n'ont pas d'équivalent Windows : les gérer dans la même console
Intune que les PC met fin à l'hétérogénéité sans imposer un changement de métier. Le client lourd reste réservé aux
usages nécessitant de la mobilité ou une puissance de calcul locale, où le VDI apporterait plus de
contraintes que de bénéfices.

### Bénéfices attendus

- Fin de l'hétérogénéité du parc et de l'exposition liée à Windows 8/IE7-9 et Adobe CS3.
- Démarrage et ouverture de session raccourcis (image standard, profils allégés) : gain de productivité
  mesurable dès la première connexion du matin.
- Réduction du risque de fuite de données sur les postes exposés (vol, perte).
- Simplification du support (image standard, déploiement centralisé).

## Lot C : Migration des logiciels de bureautique vers Office 365

### Constats traités

S5 (suites bureautiques hétérogènes et obsolètes), C2 (absence de MFA), C9 (partages FTP et fichiers
conservés localement), cf.
audit systèmes et audit cybersécurité.

### Solution proposée

#### Bureautique

Migration de l'ensemble des postes vers Microsoft 365 E5, incluant les applications bureautiques
(Word, Excel, PowerPoint, Outlook), Teams (collaboration et visioconférence) et SharePoint/OneDrive
(stockage collaboratif, socle de la GED sécurisée du lot F).

Le choix de la licence E5 (plutôt que E3) est justifié par l'inclusion native des briques de sécurité
utilisées dans les lots suivants (Defender for Endpoint, Defender for Office 365, Purview) : un seul
contrat, une seule console d'administration, une intégration native, cohérent avec le constat d'audit
sur la dispersion des outils de sécurité.

#### Identité (IAM)

Mise en place d'une identité hybride :

- **Active Directory** on-premise conservé comme source de vérité (cf. Lot 2) ;
- synchronisation vers Microsoft Entra ID (ex-Azure AD) via Entra Connect ;
- **Conditional Access** imposant une authentification multifacteur (MFA) pour tous les accès aux
  ressources Microsoft 365 et, via Entra ID Application Proxy, pour les accès distants aux applications
  internes, corrige directement le constat C2 (absence d'authentification forte).

#### Migration

- Déploiement pilote sur un service représentatif (20 utilisateurs), puis généralisation par vagues de
  150 utilisateurs afin de limiter l'impact sur l'activité (cf. plan de migration).
- Conversion des documents Excel hérités (modèles de simulation financière en échec, cf. cahier des
  charges §2.3) : inventaire avec l'outil de compatibilité d'Office, réécriture des macros incompatibles
  avec la direction financière, puis validation de chaque modèle avant la bascule. Les documents
  OpenOffice 3 et Office 2007 sont convertis aux formats Office actuels.
- **Fin du partage par FTP** (constat C9) : OneDrive pour les fichiers personnels et SharePoint pour les
  espaces d'équipe, avec versionnement, corbeille et partage externe contrôlé. Les fichiers stockés
  localement redeviennent sauvegardés, et les doublons renommés disparaissent grâce à l'historique des
  versions.

### Justification

Une plateforme unique pour la bureautique et l'identité réduit le nombre d'annuaires et de points
d'authentification à sécuriser, simplifie l'audit des accès (exigence de NIS2 et de la CNIL) et permet un déploiement du
MFA sans solution tierce supplémentaire.

### Bénéfices attendus

- Fin des incompatibilités entre versions de suites bureautiques.
- Authentification forte pour tous dès ce lot.
- Fin des pertes de fichiers liées aux copies locales et aux partages FTP.
- Base d'identité unifiée pour l'ensemble des lots de sécurité qui suivent.

## Lot D : Solution antivirus centralisée (EDR/XDR)

### Constat traité

C4 (absence d'EDR/XDR centralisé, antivirus géré poste par poste), cf.
audit cybersécurité.

### Solution proposée

Déploiement de Microsoft Defender for Endpoint (Plan 2), inclus dans les licences Microsoft 365 E5
attribuées au Lot C, sur l'ensemble des postes clients (légers et lourds) et
des serveurs Windows :

- détection comportementale et analyse des menaces avancées (au-delà de la signature antivirus
  classique) ;
- **remédiation automatique** des menaces détectées (isolation du poste, arrêt de processus) ;
- **console unique** centralisée, intégrée nativement au SIEM (cf. Microsoft Sentinel)
  pour la corrélation d'alertes ;
- couverture des serveurs Linux (agent Defender for Linux) pour les deux serveurs hébergeant les
  applications de gestion administrative.

### Justification

L'intégration native avec l'identité Entra ID et le SIEM Sentinel permet de corréler automatiquement une
alerte EDR avec un événement d'authentification suspect, une capacité de détection croisée qui
s'inscrit dans l'approche IA de MOM-TECH (détection d'anomalies comportementales) et répond
directement au constat C1 (absence de SOC) traité par ailleurs.

### Bénéfices attendus

- Détection et réponse centralisées sur l'ensemble du parc (≈ 980 postes PC et Mac, ≈ 15 serveurs).
- Réduction du délai moyen de détection d'un incident (MTTD) par la corrélation SIEM.
- Conformité renforcée avec les exigences de NIS2 et les recommandations de l'ANSSI sur la sécurisation
  des postes de travail.

## Lot E : Système de prévention d'intrusion (IDS/IPS)

### Constats traités

R5 (absence de segmentation/DMZ), C1 (absence de détection), cf. audits
réseau et cybersécurité.

### Solution proposée

- Activation du module IPS natif des pare-feu Fortinet FortiGate (cf. Lot A)
  en coupure sur l'ensemble des flux inter-VLAN et sur les flux entrants/sortants Internet, sur les deux
  sites.
- Signatures mises à jour automatiquement (FortiGuard), avec profils de protection renforcés sur le
  **VLAN 20 (métiers sensibles : SolarisAid, Oracle, plateformes)** et la DMZ.
- Journaux IPS envoyés vers Microsoft Sentinel (cf. SOC) pour
  corrélation avec les événements EDR et identité.
- Positionnement complémentaire d'une sonde de détection réseau (NDR) sur le cœur de réseau du siège
  pour la détection de mouvements latéraux, alimentant également le SIEM.

### Justification

Intégrer l'IPS directement dans les pare-feu déjà retenus au Lot A évite d'ajouter un boîtier
supplémentaire (réduction des coûts et de la complexité d'exploitation), tout en conservant une
détection en coupure sur tous les flux sensibles. La centralisation des journaux vers le SIEM permet de
traiter ce lot non comme un silo technique isolé, mais comme une source d'alerte parmi d'autres dans la
stratégie de détection globale du SOC.

### Bénéfices attendus

- Blocage en temps réel des tentatives d'intrusion sur les flux des plateformes sensibles.
- Visibilité consolidée des tentatives d'intrusion au sein du SOC.

## Lot F : Audit de sécurité (et gestion électronique de documents sécurisée)

### Constats traités

C2 (absence de MFA), C5 (documents sensibles non classifiés, absence de GED), C6 (absence de PSSI
formalisée), C8 (absence de gestion des comptes à privilèges), cf.
audit cybersécurité.

### 1. Méthodologie d'audit de sécurité continue

Au-delà de l'audit initial (cf. Audit de l'existant), MOM-TECH met en place un
cycle d'audit récurrent, conforme à la démarche d'amélioration continue ITIL v4 :

- audit annuel des règles de pare-feu / ACL / NAT ;
- tests d'intrusion (pentest) externes annuels, réalisés par un prestataire indépendant, conformément
  aux recommandations ANSSI ;
- revue trimestrielle des droits d'accès (comptes dormants, privilèges excessifs) ;
- rédaction/mise à jour de la Politique de Sécurité du Système d'Information (PSSI), diffusée et
  signée par l'ensemble des collaborateurs, corrige C6.

### 2. Gestion électronique de documents (GED) sécurisée

#### Contexte

L'audit a révélé que les documents sensibles de Solaris (dossiers de la plateforme radioactive,
bordereaux de suivi des déchets dangereux, contrats avec les établissements de santé, rapports de
recherche et développement) sont stockés sur un serveur de fichiers classique, sans classification ni
traçabilité des accès (constat C5), et que les obligations de la CNIL ne sont pas tenues (constat
**C10**). Ces lacunes exposent l'entreprise à une fuite d'informations intéressant la sûreté nucléaire
ou le secret des affaires, et aux sanctions de la CNIL.

#### Solution retenue : une GED sécurisée réalisée par MOM-TECH

MOM-TECH réalise et déploie une GED sécurisée dédiée, construite avec des outils libres (application web
Next.js, base PostgreSQL). Elle ne se limite pas au stockage : elle permet de créer et de faire vivre les
documents dans la plateforme, avec des règles de sécurité appliquées par la base de données elle-même.
Le détail de la réalisation est présenté au chapitre « Lot F (suite), La GED sécurisée réalisée par
MOM-TECH ».

- **Ateliers documentaires intégrés** : rédaction en ligne de documents texte (type Word), de tableurs (type Excel) et de
  présentations (type PowerPoint), à partir de modèles bilingues (français / anglais), avec export au format
  natif (.docx, .xlsx, .pptx) et en PDF. Les documents sont créés dans la GED : ils naissent classés,
  référencés et tracés, sans passer par un poste de travail ni par un partage de fichiers.
- **Classification des documents** par niveau de confidentialité (public interne / restreint /
  confidentiel), appliquée par la base de données ;
- **Contrôle d'accès basé sur les rôles (RBAC)** (rédacteur, validateur, superviseur, administrateur, auditeur) et
  cloisonnement par département, appliqués par PostgreSQL (*Row Level Security*) ;
- **Workflow de validation** pour les documents sensibles (dépôt → vérification → validation →
  publication) ;
- **Journal d'audit immuable**, consultable par les auditeurs internes, qu'aucun profil ne peut modifier ;
- **Authentification forte** : double authentification obligatoire (TOTP), imposée par la base ;
- **Signature numérique du Directeur Général** (QR code, page publique de vérification) et archivage
  scellé (empreinte SHA-256, lecture seule définitive) ;
- **Chiffrement en transit** (HTTPS) et fichiers servis par des adresses signées de courte durée ;
- **Messagerie interne** et service du courrier physique rattachés à la même plateforme.

#### Compléments apportés par le socle Microsoft 365 E5

La GED ne remplace pas le socle Microsoft 365 du Lot C : elle en reprend les
compléments là où ils sont déjà licenciés.

- **Microsoft Purview DLP** : blocage ou alerte en cas de tentative d'envoi externe d'un document classé
  confidentiel par la messagerie, Teams ou OneDrive (la GED, elle, ne transmet aucun document à
  l'extérieur sans action explicite d'un agent habilité) ;
- **Microsoft Entra Privileged Identity Management (PIM)**, ci-dessous, pour les comptes à privilèges.

#### Gestion des comptes à privilèges (PAM)

Mise en place de Microsoft Entra Privileged Identity Management (PIM) : élévation de privilèges
temporaire et justifiée pour les comptes administrateurs (réseau, systèmes, sécurité), avec approbation
et journalisation systématiques, corrige C8. Dans la GED, le rôle d'administrateur est lui aussi
tracé dans le journal d'audit, et aucun agent ne peut s'attribuer un rôle.

### Justification

Pourquoi une GED dédiée plutôt qu'un espace SharePoint :

- **Les règles d'accès sont portées par la base de données** et non par une configuration à maintenir :
  elles se testent, se rejouent et s'auditent ; un défaut de l'interface n'ouvre aucune donnée.
- **Circuit réglementé de bout en bout** : création, validation, signature, archivage scellé et courrier
  physique sont intégrés dans un même outil, ce qui répond aux exigences de traçabilité des déchets
  dangereux, de la sûreté nucléaire et de la CNIL.
- **Maîtrise des coûts** : aucune licence supplémentaire pour la GED, qui s'appuie sur des composants libres.
- **Réutilisabilité** : la même plateforme sert plusieurs organisations (cf. chapitre « Lot F (suite) »).
- SharePoint Online / OneDrive restent disponibles pour la collaboration courante (Lot C), sans porter les
  documents classés.

En contrepartie, MOM-TECH assure l'exploitation et les évolutions de cette plateforme dans le cadre du
contrat de maintenance. En production, la GED est
hébergée sur le cluster de virtualisation du Lot G, dans les locaux de Solaris, ce qui
garde les documents sensibles sur ses propres sites.

### Bénéfices attendus

- Protection renforcée des documents sensibles des quatre plateformes, conforme au RGPD et au secret des
  affaires.
- Traçabilité complète des accès et des modifications, exploitable en cas de contrôle de la CNIL ou de
  l'autorité de sûreté nucléaire.
- Durées de conservation appliquées automatiquement (archivage scellé), ce qui comble l'écart RGPD du
  constat C10.
- Documents produits directement dans l'outil, donc classés et référencés dès leur création.
- Réduction du risque d'abus de privilèges administrateur.

## Lot F (suite) : La GED sécurisée réalisée par MOM-TECH

### 1. Du Lot F à la réalisation

Le Lot F retient une GED sécurisée dédiée, réalisée par MOM-TECH avec des outils libres, qui permet de
**créer, valider, signer et archiver** les documents de Solaris dans un même outil. Ce chapitre présente
cette réalisation : elle est déployée et utilisable, et les règles de sécurité y sont réellement appliquées
et testées, et non simplement décrites. Le socle Microsoft 365 E5 du Lot C
reste en place pour les postes, la messagerie et l'identité, et apporte les compléments du Lot F (Purview
DLP, Entra PIM).

| Exigence du Lot F | Constat d'audit | Mécanisme de la GED |
|---|---|---|
| Classification des documents (public interne / restreint / confidentiel) | C5 | Colonne `classification`, appliquée par la base de données (RLS) |
| Contrôle d'accès par rôle (rédacteur, validateur, superviseur, administrateur, auditeur) | C5, C8 | Colonne `role` et règles RLS par rôle et par département |
| Authentification forte | C2 | Double authentification TOTP obligatoire (Google Authenticator) |
| Workflow dépôt → vérification → validation → publication | C5 | Fonction transactionnelle `transition_statut_document` |
| Journal d'audit immuable | C5 | Table `audit_log` protégée par un déclencheur PostgreSQL |
| Conservation et archivage réglementés | C17 | Archivage scellé (empreinte SHA-256), lecture seule définitive |
| Authenticité des actes de la Direction | C5 | Signature numérique du Directeur Général, QR code et page publique de vérification |
| Rédaction et édition intégrées | C5 | Ateliers Word, Excel et PowerPoint dans la plateforme, export natif et PDF |
| Traçabilité du courrier physique | C5 | Service du courrier : registres numérotés, numérisation, décharge |

Les fonctions propres à Microsoft 365 (étiquetage automatique par détection de contenu, DLP sur la
messagerie, Entra PIM) sont apportées par le socle Microsoft 365 E5 et non par la GED : la classification
est posée par l'agent à la création du document et appliquée par la base.

### 2. Les ateliers documentaires : Word, Excel et PowerPoint dans la GED

Les agents créent leurs documents directement dans la plateforme, sans logiciel installé sur le poste :

| Atelier | Usage | Contenu |
|---|---|---|
| **Texte** (Word) | Notes de service, comptes rendus, rapports, courriers | Éditeur de texte riche : titres, gras, italique, souligné, alignement, listes |
| **Tableur** (Excel) | Budgets, pièces comptables, suivis | Feuilles de calcul avec formules de calcul |
| **Présentation** (PowerPoint) | Présentations au comité, au conseil d'administration | Diapositives (titre, contenu, puces) |

- **Modèles bilingues** (français / anglais) : note de service, compte rendu, rapport, etc., réservés à
  l'organisation ou communs à toutes ; l'administrateur gère la bibliothèque de modèles.
- **Export** au format natif (.docx, .xlsx, .pptx), pour un échange avec l'extérieur, et en PDF,
  avec l'en-tête de l'organisation.
- **Chaque document naît classé et tracé** : classification, nature (qui fixe la durée de conservation),
  département, référence unique attribuée par la base (`SOL-2026-000123`), historique dans le journal d'audit.
- **Brouillon privé** : seuls l'auteur et les personnes avec qui il est partagé le voient jusqu'au dépôt.
- **Versions** : une correction d'un document publié ou archivé crée une nouvelle version (v2, v3…).
- **Recherche plein texte** (titre, référence, description, contenu), limitée à ce que l'agent a le droit de
  lire.
- Il est aussi possible de déposer un fichier existant : il suit le même circuit
  de validation et de classification.

Le document rédigé dans la GED suit ensuite le circuit de validation, la signature du Directeur Général et
l'archivage décrits plus loin. L'agent n'a donc ni à enregistrer un fichier sur un partage, ni à l'envoyer
par messagerie pour le faire relire.

### 3. Choix techniques

| Couche | Choix | Justification |
|---|---|---|
| Application | **Next.js 16** (React 19, TypeScript) | Framework répandu, rendu côté serveur, un seul code pour l'interface et les actions serveur |
| Données, authentification, fichiers | **Supabase** : PostgreSQL, Supabase Auth, Supabase Storage | Base relationnelle robuste, sécurité au niveau ligne native, authentification multi-facteurs intégrée |
| Hébergement | **Vercel** (version déployée) | Déploiement continu depuis GitHub, HTTPS automatique ; hébergement sur l'infrastructure de Solaris possible |
| Mise en forme | Tailwind CSS | Interface cohérente et bilingue (français / anglais) |

Le choix d'outils libres et standards limite le verrouillage fournisseur : la base est une base
PostgreSQL ordinaire, exportable et réinstallable ailleurs. Le rapatriement de l'hébergement vers une
infrastructure maîtrisée par l'organisation est une évolution prévue (voir § 10).

### 4. Architecture applicative

![Architecture applicative de la GED sécurisée](docs/figures/ged-architecture.png)

Principe central : la sécurité est portée par la base de données et non par l'application. Chaque
requête, qu'elle vienne de l'interface ou d'un accès direct à l'API, est filtrée par PostgreSQL selon
l'identité, le rôle, le département et l'organisation de l'appelant.

### 5. Contrôle d'accès par la base de données (RLS)

*Row Level Security* (RLS) attache à chaque table des règles évaluées par PostgreSQL à chaque lecture ou
écriture. La règle de lecture d'un document, simplifiée, est la suivante :

- le propriétaire lit toujours son document ;
- l'administrateur, le superviseur et l'auditeur lisent tout document sorti du brouillon ;
- un document publié est lu selon sa classification : *public interne* par toute l'organisation,
  *restreint* par le département concerné, *confidentiel* par le seul validateur du département
  (en plus du propriétaire, de l'administrateur et de l'auditeur) ;
- un document en vérification, validé ou rejeté est lu par le validateur du département ;
- un brouillon reste privé : seuls son auteur et les personnes avec qui il est partagé le voient.

**Les six rôles.** Chaque agent a un rôle, attribué par un administrateur ; la base de données en
déduit ce qu'il peut lire et faire.

| Rôle | Ce qu'il peut faire | Ce qu'il ne peut pas faire |
|---|---|---|
| Lecteur | Consulter les documents publiés qui lui sont accessibles | Produire ou modifier un document |
| Rédacteur | Créer, rédiger et partager des documents, les soumettre à validation | Valider ou publier |
| Validateur | Comme le rédacteur ; vérifier, valider, publier et archiver les documents de **son** département | Agir hors de son département |
| Superviseur | Rédiger, valider, publier, archiver, classer et partager dans **tous** les départements ; consulter le journal d'audit | Modifier un réglage |
| Administrateur | Tout ce que fait le superviseur, plus les réglages : comptes et rôles, modèles, archivage, signatures, site public | Lire les brouillons des autres |
| Auditeur | Consulter tous les documents sortis du brouillon et le journal d'audit | Produire ou modifier quoi que ce soit |

Le rôle superviseur a été ajouté pour les personnes qui doivent superviser l'ensemble des
contenus sans administrer la plateforme : membres de l'équipe projet, direction, auditeurs externes. Il
sépare deux responsabilités que l'administrateur cumulait : agir sur les documents de tous les
départements, et régler la plateforme. Les réglages (rôles et profils, double authentification des
agents, modèles, actualités, courrier du public, paramètres d'archivage et de messagerie,
signataires et délégations, canaux) restent refusés au superviseur par la base de données elle-même,
et non par l'interface.

Autres dispositions qui renforcent le modèle :

- **Moindre privilège** : tout nouveau compte reçoit le rôle `lecteur`. Seul un administrateur change un
  rôle, par une fonction dédiée ; un utilisateur ne peut pas s'élever lui-même.
- **Droits minimaux (`GRANT`)** : chaque table déclare explicitement ce qui est permis. Aucun `DELETE`
  n'est accordé sur les documents ni sur le journal d'audit.
- **Transitions contrôlées** : le changement de statut passe par une fonction `SECURITY DEFINER` qui
  vérifie le rôle, le département et la cohérence du circuit, puis écrit le journal dans la même
  transaction. Impossible de modifier un statut par une requête directe.
- **Références non falsifiables** : la référence d'un document (`SOL-2026-000123`) est attribuée par la
  base. Une tentative de la fixer ou de la modifier est ignorée.

**Preuve en situation.** La capture ci-dessous a été réalisée sur le site déployé. Un agent connecté avec
le rôle Rédacteur (Joël MESSI, département Conformité) a forcé l'adresse de la page d'administration
des utilisateurs. L'accès est refusé. Le refus s'appuie sur trois niveaux de contrôle :

1. **interface** : le menu de l'agent ne propose aucune entrée d'administration ;
2. **page** : un message d'accès réservé au rôle Administrateur remplace le contenu ;
3. **base de données** : la fonction `changer_role_utilisateur` vérifie le rôle de l'appelant et refuse
   toute modification de rôle venant d'un autre profil, même si l'interface était contournée.

![Accès refusé à un agent Rédacteur qui force l'adresse de la page d'administration des utilisateurs](docs/05-solutions/capture-acces-refuse-redacteur.png){width=70%}

**Test de falsification réalisé :** un rédacteur qui insère un document avec une fausse référence, une
version arbitraire et une date d'archivage obtient un document dont ces valeurs ont été remplacées par
celles de la base ; un agent d'un autre département ou un lecteur reçoit une réponse « introuvable ».

### 6. Double authentification obligatoire

La GED exige un second facteur TOTP (code à 6 chiffres renouvelé toutes les 30 secondes, application
Google Authenticator). Elle ne repose pas sur l'interface : sur toutes les tables, une règle
RLS *restrictive* (`mfa_obligatoire`) n'autorise l'accès que si le jeton de session porte le niveau
d'assurance `aal2`, c'est-à-dire après validation du code. Sans cela, un agent authentifié par mot de
passe seul ne lit et ne modifie rien, même en appelant directement l'API de la base.

Cette mesure répond au constat C2 (absence de MFA) et à l'exigence de chaîne d'authentification forte
pour la messagerie et les données (compétence C16).

### 7. Traçabilité, intégrité et authenticité

- **Journal d'audit immuable.** Chaque action (dépôt, transition, signature, archivage, courrier…) est
  inscrite dans `audit_log`. Un déclencheur `BEFORE UPDATE OR DELETE` refuse toute modification ou
  suppression, y compris avec la clé de service. L'auditeur consulte le journal sans pouvoir le
  modifier.
- **Archivage scellé.** Un document publié est archivé par le validateur ou l'administrateur, ou
  automatiquement après *N* mois (12 par défaut). L'empreinte SHA-256 est calculée et scellée à
  l'archivage ; le document devient en lecture seule définitive, même pour l'administrateur. Une
  nouvelle version (v2, v3…) est la seule façon de corriger.
- **Signature du Directeur Général.** Le spécimen de signature et le cachet sont enregistrés une fois et
  protégés. La signature d'un document exige un nouveau code TOTP. Le PDF signé porte un bloc de
  signature et un QR code unique. La page publique `/verifier` permet à toute personne (partenaire,
  régulateur) de contrôler l'authenticité en saisissant le code ou en déposant le fichier, sans compte
  et sans divulguer le contenu. Les qualités de signature, les titulaires et les délégations sont gérés
  par l'administrateur, avec un registre complet.
- **Fichiers.** Aucun lien public permanent : chaque téléchargement passe par une URL signée valable
  5 minutes. Les pièces jointes de la messagerie passent par une analyse antivirus (type réel du
  fichier, exécutables cachés, macros, JavaScript dans un PDF), complétée en option par un moteur
  externe.
- **En-têtes HTTP de sécurité** : `nosniff`, interdiction d'affichage dans le cadre d'un autre site,
  politique de référent, restriction des API du navigateur et HSTS.

### 8. Service du courrier physique

Le service du courrier étend la GED au courrier papier, très présent chez Solaris
(courriers de l'autorité de sûreté nucléaire et des préfectures, bordereaux de suivi des déchets
dangereux, contrats signés avec les hôpitaux).

- **Courrier arrivée** : enregistrement sans ouvrir le pli (numéro `ARR-2026-000123`, attribué par la
  base), récépissé PDF, numérisation par scanner ou photos de téléphone assemblées en PDF, remise au
  destinataire avec accusé, imputation au département.
- **Courrier départ** : demande d'expédition depuis un document validé (la lettre signée est jointe),
  numéro `DEP-…`, bordereau d'envoi, relances, et accusé de réception prouvé par une décharge
  (fichier, date réelle de remise, signataire) ; l'exception sans décharge est réservée au chef du
  courrier et doit être motivée (10 caractères au moins).
- **Conservation** : catégories et durées de conservation paramétrées par organisation,
  gel de conservation, propositions de destruction validées par le chef du courrier. Aucune
  destruction automatique.
- **Protection des plis personnels** : un pli signalé comme personnel n'est ni décrit ni numérisé.
- Le chef du courrier est désigné par un administrateur ; personne ne peut s'attribuer ce rôle.

### 9. Une plateforme, plusieurs organisations

Le même code et la même base servent plusieurs organisations (Solaris et l'Agence de Promotion
des Investissements du Cameroun, second cas d'usage réel). Le cloisonnement est
**garanti par la base** : chaque ligne porte une colonne `organisation`, posée par un déclencheur à
partir du profil de l'appelant et jamais par le navigateur ; les règles RLS comparent systématiquement
cette valeur. Un agent d'une organisation ne voit donc jamais les données d'une autre.

Le branding (nom, logo, couleurs, modules activés) est piloté par des variables d'environnement
`NEXT_PUBLIC_ORG_*` : redéployer pour une nouvelle organisation ne demande aucune modification du code.
Les catégories de conservation du courrier sont paramétrées par organisation.

### 10. Validation, limites et évolutions

**Vérifications réalisées :**
- rejeu intégral des 36 migrations sur une base vierge, sans erreur ;
- tests SQL de la sécurité : 169 tests sur le courrier de l'Agence et 15 sur celui de Solaris, auxquels
  s'ajoutent les tests du circuit documentaire, de la visibilité, de la signature et de l'archivage ;
- 20 tests du rôle superviseur : droits sur les contenus de tous les départements, refus de chaque
  réglage, et non-régression des autres rôles ;
- parcours de bout en bout dans un navigateur automatisé (42 contrôles sur le courrier) ;
- compilation de production (`next build`) et typage TypeScript sans erreur ;
- mise à niveau de sécurité du framework (Next.js 16.4.5) après audit des dépendances.

**Limites :**
- pas de filtrage DLP ni d'étiquettes de sensibilité automatiques dans la GED elle-même : le DLP sur les
  flux sortants est assuré par Microsoft Purview (messagerie, Teams, OneDrive) ; dans la GED, la
  classification est posée par l'agent et appliquée par la base ;
- les ateliers couvrent la rédaction courante (texte, tableur, présentation) ; la mise en page très
  élaborée reste du ressort des logiciels bureautiques, avec export et import au format natif ;
- antivirus ciblé : les contrôles intégrés complètent un moteur externe sans remplacer une solution
  d'entreprise ;
- une adresse e-mail correspond à un compte, l'authentification étant partagée entre organisations ;
- hébergement actuel sur des services cloud : le rapatriement vers une infrastructure maîtrisée par
  l'organisation fait l'objet de propositions d'architecture distinctes.

**Évolutions :** intégration à l'annuaire de l'établissement (Entra ID) pour l'authentification unique,
étiquetage automatique par détection de contenu, hébergement souverain, supervision des échecs d'authentification
dans le SIEM.

### 11. Compétences du référentiel mobilisées

| Compétence | Apport de la GED |
|---|---|
| C11 : Recenser les points de vulnérabilité | Audit de dépendances, correctifs de sécurité du framework, tests de falsification |
| C12 : Scénarios d'attaque | Tentatives de contournement testées : falsification de références, accès direct à l'API sans second facteur, modification du journal, lecture inter-départements et inter-organisations |
| C16 : Authentification et protection des comptes | MFA TOTP obligatoire appliquée par la base |
| C17 : Protection des données au repos et en transit, archivage | HTTPS, URL signées, empreintes SHA-256, archivage en lecture seule, durées de conservation |
| C18 : Besoins de protection des données | Classification en trois niveaux, cloisonnement par département et par organisation |

## Lot G : PRA / PCA

### Constats traités

S1 (baie de stockage unique), S2 (sauvegardes sans copie externalisée), S8 (aucun RPO/RTO formalisé),
C3 (absence de PRA/PCA), cf. audits systèmes et
cybersécurité.

### Solution proposée

#### Plan de Continuité d'Activité (PCA) : RTO = RPO = 0

- **Cluster VMware vSphere HA/DRS** réparti entre le siège et un second équipement à Lyon : bascule
  automatique des machines virtuelles en cas de panne d'un hôte, sans interruption perceptible.
- **Pare-feu et routeurs en haute disponibilité** (cf. Lot A) : bascule
  automatique en cas de défaillance d'un équipement.
- **Onduleurs** redimensionnés avec test de coupure trimestriel documenté.
- **Double lien FAI et double tunnel VPN** (cf. Lot A) : continuité de
  l'accès réseau en cas de rupture d'un lien.

#### Plan de Reprise d'Activité (PRA) : RTO > 0, RPO ≥ 0

- **Réplication du stockage** entre la baie principale (siège) et une baie secondaire (Lyon) via Veeam
  Backup & Replication, en réplication asynchrone toutes les 15 minutes pour les VM critiques
  (SolarisAid, applications de gestion Oracle, Active Directory).
- **Sauvegardes** selon la règle 3-2-1-1 (cf. détail dans le
  Lot 1, Stockage et sauvegarde) :
  3 copies, sur 2 supports différents, 1 copie hors site, 1 copie immuable (protection anti-rançongiciel).

#### RPO / RTO définis par service

| Service | RPO | RTO |
|---|---|---|
| Application métier SolarisAid (intranet et CRM) | 15 min | 1 h |
| Applications de gestion et paye (Oracle, Linux) | 15 min | 2 h |
| Active Directory / DNS / DHCP | 15 min | 30 min |
| Messagerie (Exchange Online) | Géré par Microsoft (SLA 99,9 %) | Géré par Microsoft |
| Serveur de fichiers / GED | 1 h | 2 h |
| Réseau (cœur, pare-feu, VPN) | 0 | 0 (bascule automatique) |

### Justification

Le choix d'un cluster VMware réparti entre les deux sites transforme le site de Lyon, jusqu'ici simple
site secondaire dépendant du siège, en un véritable site de secours actif, condition nécessaire pour
répondre à l'exigence du cahier des charges (aucun arrêt total d'un service) et aux obligations de
continuité de NIS2 pour un acteur de la gestion des déchets.

### Bénéfices attendus

- Continuité de service garantie sur les composants réseau et virtualisation (RTO=0).
- Reprise d'activité rapide et maîtrisée sur les services applicatifs critiques.
- Prise en charge des déchets maintenue en cas de sinistre : registres de traçabilité et demandes des
  clients toujours accessibles.

## Lot H : Monitoring et ticketing

### Constats traités

S6 (absence d'outil centralisé de gestion des correctifs et de supervision), R8 (lenteurs et saturations
jamais mesurées), cf. audits systèmes et réseau.

### Solution proposée

- **Supervision infrastructure** : PRTG Network Monitor, supervision des équipements réseau
  (cf. Lot A), des serveurs et du cluster de virtualisation
  (cf. Lot 3), avec seuils d'alerte et tableaux de bord
  partagés avec la DSI de Solaris.
- **Ticketing / gestion des incidents** : GLPI, aligné sur les pratiques ITIL v4 *Incident Management*
  et *Problem Management* : catégorisation des tickets par lot, SLA par criticité, base de connaissance
  partagée avec le Lot I.
- Remontée automatique des alertes critiques (rupture de lien, panne matérielle) vers le SOC
  (cf. cybersecurity framework et SOC) pour distinguer un incident
  d'exploitation d'un incident de sécurité.
- **Mesure des temps de réponse** ressentis par les utilisateurs : sondes PRTG sur l'ouverture de
  session, SolarisAid et le serveur de fichiers, depuis Paris et depuis Lyon. Elles établissent la
  situation de départ, puis prouvent le gain de performance demandé au §3.1 du cahier des charges.

### Justification

GLPI, déjà retenu pour l'inventaire du parc au Lot I, sert
également de plateforme de ticketing : un seul outil pour la gestion du parc et des incidents simplifie
l'exploitation par l'équipe interne de Solaris après transfert de compétences (cf. risque P12).

### Bénéfices attendus

- Détection proactive des anomalies avant impact utilisateur.
- Traçabilité complète du traitement des incidents, exploitable pour les contrôles de la CNIL et
  les obligations de notification d'incident de NIS2.

## Lot I : Gestion de parc informatique et contrat de maintenance

### Constats traités

S7 (absence d'outil de gestion de parc), R6 (équipements hors garantie), S9 (anciens serveurs de Lyon
sans rôle connu), cf.
audits systèmes et réseau.

### Solution proposée

- **GLPI** comme outil unique de gestion de parc (matériel et logiciel), couplé au module ticketing du
  Lot H : inventaire automatique (agent FusionInventory), suivi des
  garanties, des licences et des contrats fournisseurs.
- **Contrat de maintenance MOM-TECH** couvrant :
  - maintenance préventive (supervision, application des correctifs, contrôle des sauvegardes) ;
  - maintenance corrective (intervention sur incident, SLA par criticité) ;
  - astreinte pour les composants critiques identifiés au PRA/PCA ;
  - reporting mensuel des indicateurs de service (disponibilité, incidents, tickets traités).

- **Traitement des anciens serveurs de Lyon** (constat S9), que personne n'ose débrancher : l'agent
  d'inventaire et une capture de trafic de deux semaines établissent ce que chaque serveur fait et qui
  l'utilise. Les données utiles (dont le partage « sauvage ») sont migrées vers SharePoint ou le serveur de
  fichiers central, les rôles encore utiles sont repris sur le cluster virtualisé, puis chaque serveur est
  d'abord isolé du réseau pendant deux semaines (test d'arrêt réversible) avant son retrait définitif.

Le détail contractuel (niveaux de service, pénalités, durée) est présenté dans le
bilan financier et la recette.

### Justification

Un inventaire centralisé et à jour est la condition préalable à toute politique de renouvellement matériel
maîtrisée : il permet d'anticiper les fins de garantie (constat R6) avant qu'elles ne deviennent un
risque opérationnel.

### Bénéfices attendus

- Visibilité complète et permanente sur l'état du parc.
- Anticipation du renouvellement matériel, réduction des ruptures de garantie.

## Lot J : Déploiements et mises à jour (OS et applications)

### Constats traités

S6 (absence d'outil centralisé de gestion des correctifs), S10 (compatibilité jamais testée, échec du
renouvellement de 2018), cf.
audit systèmes.

### Solution proposée

- **Microsoft Intune** pour la gestion des postes clients (cf. Lot B) :
  déploiement d'image, politiques de conformité, mise à jour automatique de Windows 11 et des
  applications Microsoft 365 ; gestion des Mac dans la même console (profils, FileVault, mises à jour).
- **Anneaux de déploiement** : chaque image ou mise à jour passe d'abord par l'équipe informatique, puis par
  un groupe pilote de 30 utilisateurs représentatifs, avant la généralisation par vagues. Un test de
  compatibilité de chaque application métier conditionne le passage à l'anneau suivant : c'est la réponse
  directe à l'échec de 2018, où des postes neufs avaient été livrés sans test et remisés.
- **WSUS** relié à Intune pour la maîtrise du séquencement des correctifs sur les serveurs Windows
  (validation en environnement de test avant déploiement en production).
- Fenêtres de maintenance planifiées hors heures d'ouverture pour les mises à jour serveurs, avec
  procédure de retour arrière (cf. gestion des changements ITIL).

### Justification

L'intégration Intune/Entra ID (cf. Lot C) permet un déploiement conditionné
à la conformité du poste (chiffrement actif, antivirus à jour) avant tout accès aux ressources sensibles,
un principe de sécurité *zero trust* cohérent avec la confidentialité extrême des données de Solaris.

### Bénéfices attendus

- Réduction du délai moyen de correction des vulnérabilités.
- Conformité systématique des postes avant accès aux données sensibles.

## Lots complémentaires

Conformément au cahier des charges (§4.4), le lot 1 (Stockage et sauvegarde) est le lot complémentaire
retenu pour un traitement approfondi ; les lots 2 à 6 sont traités de façon synthétique mais justifiée.

### Lot 1 - Stockage et sauvegarde (lot approfondi)

#### Constats traités

S1 (baie de stockage unique), S2 (sauvegardes sans copie externalisée), cf.
audit systèmes. Ce lot conditionne directement le
PRA/PCA (Lot G).

#### Architecture cible

- **Baie de stockage principale** (siège) : baie SAN hybride (SSD + HDD), dimensionnée avec 40 % de
  marge d'évolution sur 5 ans.
- **Baie de stockage secondaire** (Lyon) : réplication asynchrone en continu des volumes critiques via
  **Veeam Backup & Replication**, dans le cadre du cluster VMware réparti (cf.
  Lot 3 et Lot G).
- **Règle de sauvegarde 3-2-1-1** :
  - **3** copies des données (production + 2 sauvegardes) ;
  - sur 2 supports différents (disque sur baie secondaire + stockage objet immuable) ;
  - **1** copie hors site (réplication vers le site de Lyon, physiquement distinct du siège) ;
  - **1** copie immuable (verrouillée en écriture pendant une durée définie, sur un stockage objet type
    Azure Blob avec *immutability policy*), protection déterminante contre les rançongiciels, qui ciblent
    en priorité les sauvegardes accessibles en écriture. Les sauvegardes sont chiffrées par Veeam avant
    leur envoi, avec des clés détenues par Solaris, dans une région Azure située en France. Les données
    de la plateforme radioactive ne quittent pas les sites de Solaris : leur copie immuable est écrite
    sur un dépôt Linux durci (*hardened repository*) à Lyon, non modifiable même par un administrateur.
- Suppression des robots de sauvegarde sur bandes conservées en sous-sol (constat S2) au profit de ce
  schéma disque + cloud.
- **Tests de restauration trimestriels documentés**, avec procès-verbal archivé, condition nécessaire
  pour qu'un PRA soit considéré comme opérationnel (« une sauvegarde non testée n'est pas une
  sauvegarde »).

#### Fréquences et rétention

| Type de donnée | Fréquence de sauvegarde | Rétention |
|---|---|---|
| VM critiques (SolarisAid, AD, GED) | Réplication continue (15 min) + snapshot quotidien | 30 jours (quotidien), 12 mois (mensuel) |
| Serveur de fichiers / autres VM | Sauvegarde quotidienne incrémentale | 90 jours |
| Archives réglementaires (registres et bordereaux de suivi des déchets, dossiers nucléaires, contrats) | Sauvegarde hebdomadaire | Conforme aux durées légales de conservation (registres de déchets dangereux, dossiers de la plateforme radioactive) |

La procédure complète et détaillée de mise en œuvre de ce lot (configuration Veeam, politique de
réplication, test de restauration) est fournie dans la section Procédures.

### Lot 2 - Annuaire LDAP

Modernisation de l'Active Directory existant (niveau fonctionnel de forêt mis à jour), avec un
contrôleur de domaine par site en haute disponibilité et synchronisation vers Microsoft Entra ID
(cf. Lot C) pour l'identité hybride. Politique de mots de passe renforcée
(longueur, complexité, verrouillage après échecs) et désactivation automatisée des comptes inactifs.

### Lot 3 - Virtualisation

**Cluster VMware vSphere (HA/DRS)** réparti entre le siège et Lyon, socle du PRA/PCA (Lot G).
Bascule automatique des machines virtuelles en cas de panne d'un hôte physique ; répartition de charge
dynamique (DRS) pour absorber les pics d'activité (ex. clôtures comptables mensuelles, pics de demandes en situation de crise).
La consolidation de la dizaine de serveurs rack et des anciens serveurs de Lyon (constat S9) sur quatre
hôtes réduit le matériel à maintenir et à alimenter.

### Lot 4 - Messagerie

Migration d'Exchange 2013 vers Exchange Online (Microsoft 365 E5, cf. Lot C),
avec Microsoft Defender for Office 365 pour le filtrage anti-phishing et anti-malware, l'hameçonnage
ciblé est le premier point d'entrée des rançongiciels et de l'espionnage industriel. Archivage des
messages conforme aux durées de conservation définies avec la direction QSE.

### Lot 5 - Bases de données

- Migration de SQL Server 2012 (base de l'application métier SolarisAid) vers SQL Server 2022 en
  configuration Always On Availability Group entre le siège et Lyon, pour la haute disponibilité de
  l'application métier (intranet et CRM).
- Montée de version des bases Oracle hébergées sur les deux serveurs Linux (gestion administrative,
  financière, paye).
- Outils collaboratifs : SharePoint Online / Microsoft Teams (cf. Lot C
  et GED sécurisée du Lot F).

### Lot 6 - VOIP

Bascule de la téléphonie vers Microsoft Teams Phone, cohérente avec l'investissement Microsoft 365
déjà retenu, complétée par un SBC (Session Border Controller) pour l'interconnexion avec le réseau
téléphonique commuté (RTC). VLAN dédié et QoS assurés par les équipements réseau du
Lot A.

Le serveur de fax (constat S11) est retiré : le fax, encore utilisé par quelques établissements de
santé et administrations, passe par un service de fax dématérialisé raccordé au SBC. Les fax reçus
arrivent en PDF dans une boîte partagée et sont archivés dans la GED quand ils portent sur un dossier
réglementé.

## Préparation de la cybersecurity framework et mise en place du SOC

*Répond aux sections 5, 6 et 7 du cahier des charges Solaris.*

### 1. Cybersecurity framework

#### Politique et procédures de cybersécurité

MOM-TECH élabore, en collaboration avec le RSSI de Solaris, l'ensemble des documents de gouvernance
attendus :

- **Politique de Sécurité du Système d'Information (PSSI)**, structurée selon les grands domaines de la
  norme ISO 27001 (contrôle d'accès, cryptographie, sécurité physique, continuité, conformité) ;
- **Procédure de gestion des incidents de sécurité**, alignée sur la pratique ITIL v4 *Incident
  Management* ;
- **Procédure de révocation des accès** (départ, changement de poste), intégrée au workflow RH-DSI ;
- **Registre des traitements** (RGPD) et cartographie des données sensibles, en cohérence avec la
  GED sécurisée du Lot F.

#### Plan de gestion de la cyber-crise

Un plan de gestion de crise cyber est formalisé, couvrant :

- la cellule de crise (RSSI, DSI, Direction Générale, MOM-TECH, communication) et son mode
  d'activation ;
- les scénarios de crise prioritaires pour Solaris : rançongiciel bloquant la prise en charge des
  déchets, fuite d'informations sur les matières de la plateforme radioactive, perte des registres de
  traçabilité des déchets dangereux, vol de données de recherche et développement ;
- la procédure de notification réglementaire : CNIL sous 72 h en cas de violation de données
  personnelles, ANSSI (alerte précoce sous 24 h, notification sous 72 h) au titre de NIS2, autorité de
  sûreté nucléaire pour tout incident touchant la plateforme radioactive ;
- des exercices de crise semestriels (simulation d'incident) pour tester la procédure en conditions
  réelles.

### 2. Mise en place du SOC (Security Operations Center)

#### Architecture du SOC

Le SOC repose sur Microsoft Sentinel, SIEM/SOAR cloud natif, alimenté par l'ensemble des sources de
journalisation mises en place dans les lots précédents :

![Architecture du SOC : sources d'événements, Microsoft Sentinel et analystes](docs/figures/soc.png)

L'exploitation de l'intelligence artificielle (analyse comportementale : UEBA) permet de détecter des
scénarios propres à Solaris : connexions atypiques à des heures inhabituelles, extractions massives de
données clients dans SolarisAid, consultation inhabituelle des dossiers de la plateforme radioactive,
exfiltration de documents depuis la GED. Ces règles de détection sont rédigées et ajustées par le pôle
IA & Data de MOM-TECH.

Sentinel est enrichi par des flux de renseignement sur les menaces (*threat intelligence*) : les
indicateurs de compromission publiés par Microsoft et par le CERT-FR de l'ANSSI (adresses, domaines,
empreintes de fichiers malveillants) sont importés et rapprochés automatiquement des journaux.

#### Planning préliminaire de réalisation

| Étape | Contenu | Phase du projet |
|---|---|---|
| Instrumentation | Connexion des sources (pare-feu, EDR, identité, messagerie) à Sentinel | Déploiement |
| Corrélation | Activation des règles de détection et des playbooks SOAR | Déploiement |
| Astreinte | Mise en place du support 24/7 sur incidents critiques | Tests/Recette |
| Amélioration continue | Ajustement des règles selon les faux positifs constatés | Post-migration |

#### Plan de test global

Tests de bout en bout par scénario (ex. simulation de compromission d'un compte, exfiltration de
document confidentiel) afin de valider la remontée d'alerte, le délai de détection et l'efficacité des
playbooks de réponse automatisée.

#### Plan de formation et contrat de support

- Formation des équipes internes Solaris à la lecture des tableaux de bord SOC et à la procédure
  d'escalade (cf. formation utilisateurs) ;
- Contrat de support MOM-TECH incluant l'astreinte SOC, détaillé dans le
  bilan financier.

#### Démonstration sur plateforme de test

Une démonstration du SOC est réalisée en environnement de recette avant mise en production, avec
injection d'événements de test (simulation d'attaque) pour valider la chaîne complète de détection et de
réponse.

## Exigences transverses : RSE, accessibilité et travail à distance

Ces trois exigences ne relèvent d'aucun lot en particulier : elles s'appliquent à l'ensemble des
solutions retenues. Elles répondent aux obligations de Solaris en matière de responsabilité sociétale
(RSE), d'inclusion des collaborateurs en situation de handicap et de continuité du travail hors des locaux.

### 1. Responsabilité sociétale et numérique responsable (Green IT)

| Levier | Mesure retenue | Lot concerné |
|---|---|---|
| Consolidation des serveurs | La dizaine de serveurs physiques hétérogènes est remplacée par 4 hôtes ESXi en cluster : moins de matériel à alimenter et à refroidir, avec la fonction DPM de vSphere qui met en veille les hôtes peu chargés la nuit | Lot 3 |
| Durée de vie des postes | Les ≈ 600 postes métiers passent en client léger (VDI) : la puissance est mutualisée au centre de données et les terminaux se renouvellent beaucoup moins souvent qu'un PC complet | Lot B |
| Fin de vie du matériel | Les postes et équipements remplacés sont d'abord proposés au réemploi (dons à des associations, après effacement certifié des données), puis confiés à une filière agréée de recyclage des DEEE, avec certificat de destruction des supports de stockage | Lot I |
| Sobriété d'usage | Stratégies d'alimentation Windows 11 déployées par Intune (veille automatique, extinction programmée hors horaires), impression recto verso par défaut | Lots B, J |
| Mesure | La supervision (PRTG/Zabbix) remonte la consommation électrique des baies et des hôtes : un indicateur annuel kWh par utilisateur est présenté au COPIL de clôture puis suivi dans le contrat de maintenance | Lots H, I |
| Achats | Critères environnementaux dans les appels d'offres matériels : labels énergétiques, disponibilité des pièces détachées, reprise du matériel en fin de vie par le constructeur | Planification |

Le volet social de la RSE est couvert par l'accompagnement des équipes internes : aucune suppression de
poste n'est prévue (cahier des charges §2), et les requalifications s'appuient sur le plan de formation
et le transfert de compétences du contrat de maintenance.

### 2. Accessibilité et prise en compte du handicap

**Pour les utilisateurs.** Windows 11 et Microsoft 365 intègrent nativement le lecteur d'écran Narrateur,
la loupe, les sous-titres en direct dans Teams et le vérificateur d'accessibilité des documents Office :
ces outils sont activés dans l'image système du Lot B et présentés pendant les formations. Les postes
adaptés existants (grands écrans, claviers spécifiques, plages braille) sont recensés pendant
l'inventaire, conservés et testés avant la migration de leur utilisateur.

**Pour les applications.** Les interfaces web publiées par Solaris, dont la GED, sont vérifiées
au regard du référentiel général d'amélioration de l'accessibilité (RGAA) : navigation au clavier,
contrastes, textes alternatifs. Les écarts relevés sont inscrits au plan d'amélioration continue.

**Pour les formations.** Les sessions se tiennent en petits groupes, avec supports accessibles et
possibilité de formation individuelle. Le référent handicap de Solaris est associé à la planification.

**Pour l'équipe projet.** Les plannings et les feuilles de route tiennent compte des aménagements de
poste et d'horaires dont un membre de l'équipe aurait besoin.

### 3. Travail à distance et accès nomades

| Population | Besoin | Accès retenu | Sécurité |
|---|---|---|---|
| Collaborateurs en télétravail | Messagerie, Teams, documents, applications web internes | Microsoft 365 en direct ; applications internes publiées par Entra ID Application Proxy, sans VPN | MFA et accès conditionnel : poste géré par Intune et conforme exigé |
| Métiers sensibles en télétravail | Accès à SolarisAid | Bureau virtuel VMware Horizon, via la passerelle Horizon en DMZ | MFA ; aucune donnée sensible stockée sur le poste |
| Nomades (commerciaux, direction) | Accès complet au réseau interne | VPN IPsec FortiClient vers les FortiGate | Certificat machine et MFA ; contrôle de conformité du poste |
| Administrateurs | Administration des équipements | Bastion PAM uniquement, via le VPN | Entra PIM : droits accordés à la demande et limités dans le temps |

Le dimensionnement des liens Internet tient compte de ce trafic : un lien principal et un lien de secours
de deux opérateurs différents par site. Pour la suite, la fonction SD-WAN des FortiGate, déjà
présente dans l'équipement, permettra de répartir le trafic entre les deux liens selon sa criticité
(SolarisAid et la voix en priorité), sans recourir à un réseau MPLS opérateur plus coûteux.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# 6. Architecture cible

## Architecture cible

Cette section consolide, sous forme de schémas, l'ensemble des choix justifiés dans les
propositions de solutions :

- Architecture réseau cible : schéma des deux sites, segmentation VLAN,
  plan d'adressage (VLSM).
- Architecture systèmes cible : salle serveurs, cluster de
  virtualisation, stockage et réplication.
- Architecture sécurité cible : identité, EDR, SOC/SIEM, GED sécurisée,
  logique d'accès *zero trust*.

### Principe directeur de l'architecture

L'architecture cible répond à trois principes, directement issus des constats d'audit et des contraintes
du cahier des charges :

1. **Aucun point de défaillance unique** sur les composants critiques (réseau, accès Internet, pare-feu,
   virtualisation, stockage), traite l'ensemble des constats R1 à R5, R8 et S1.
2. **Isolation stricte des flux des plateformes sensibles** par segmentation VLAN et filtrage applicatif,
   du poste client jusqu'à la base de données SolarisAid.
3. **Sécurité intégrée dès la conception** : identité, chiffrement, journalisation et
   détection sont pensés comme un ensemble cohérent (socle Microsoft 365 E5/Entra ID + Sentinel), non
   comme des briques ajoutées après coup.

## Architecture réseau cible

### 1. Schéma d'ensemble

![Architecture réseau cible des sites de Paris et de Lyon](docs/figures/reseau-cible.png)

Chaque site dispose désormais de son propre cluster de pare-feu en haute disponibilité, de son propre
double lien Internet et de son propre cœur de réseau redondant, supprimant la dépendance totale du
site de Lyon envers le siège constatée lors de l'audit (constats R2, R3, R4).

### 2. Segmentation VLAN

| VLAN | Usage | Isolation appliquée |
|---|---|---|
| 10 | Postes bureautique | ACL inter-VLAN, accès Internet filtré (proxy Fortinet) |
| 20 | Métiers sensibles : SolarisAid, applications Oracle, postes de la plateforme radioactive | Isolé, accès filtré par règles pare-feu applicatives strictes |
| 30 | Serveurs / cluster de virtualisation | Accès restreint aux seuls flux applicatifs et à l'administration |
| 40 | Wi-Fi invités | Accès Internet uniquement, aucune route vers le LAN interne |
| 50 | Téléphonie (VOIP / Teams Phone) | QoS dédiée, VLAN voix séparé du VLAN données |
| 99 | Management des équipements | Accès via bastion PAM (Entra PIM), authentification forte obligatoire |

### 3. Plan d'adressage (VLSM)

Solaris dispose d'un plan d'adressage privé en 10.0.0.0/8, décliné par site puis par VLAN selon la
méthode VLSM (*Variable Length Subnet Masking*), afin d'allouer à chaque segment une taille de
sous-réseau adaptée à son nombre réel d'hôtes, sans gaspillage d'adresses.

#### Site Paris (siège) : bloc 10.10.0.0/16

| VLAN | Besoin (hôtes) | Sous-réseau alloué | Masque | Hôtes utilisables | Plage utile |
|---|---:|---|---|---:|---|
| 10 : Bureautique | 850 (+ marge) | 10.10.0.0/22 | 255.255.252.0 | 1022 | 10.10.0.1 – 10.10.3.254 |
| 20 : Métiers sensibles (SolarisAid) | ≤ 50 | 10.10.4.0/26 | 255.255.255.192 | 62 | 10.10.4.1 – 10.10.4.62 |
| 30 : Serveurs | ≤ 30 | 10.10.4.64/27 | 255.255.255.224 | 30 | 10.10.4.65 – 10.10.4.94 |
| 40 : Wi-Fi invités | ≤ 200 | 10.10.8.0/24 | 255.255.255.0 | 254 | 10.10.8.1 – 10.10.8.254 |
| 50 : VOIP | ≤ 300 | 10.10.10.0/23 | 255.255.254.0 | 510 | 10.10.10.1 – 10.10.11.254 |
| 99 : Management | ≤ 50 | 10.10.12.0/26 | 255.255.255.192 | 62 | 10.10.12.1 – 10.10.12.62 |

#### Site Lyon (secondaire) : bloc 10.20.0.0/16

| VLAN | Besoin (hôtes) | Sous-réseau alloué | Masque | Hôtes utilisables | Plage utile |
|---|---:|---|---|---:|---|
| 10 : Bureautique | 130 (+ marge) | 10.20.0.0/24 | 255.255.255.0 | 254 | 10.20.0.1 – 10.20.0.254 |
| 20 : Métiers sensibles (SolarisAid) | ≤ 30 | 10.20.1.0/27 | 255.255.255.224 | 30 | 10.20.1.1 – 10.20.1.30 |
| 30 : Serveurs (DC secours) | ≤ 15 | 10.20.1.32/28 | 255.255.255.240 | 14 | 10.20.1.33 – 10.20.1.46 |
| 40 : Wi-Fi invités | ≤ 100 | 10.20.2.0/25 | 255.255.255.128 | 126 | 10.20.2.1 – 10.20.2.126 |
| 50 : VOIP | ≤ 100 | 10.20.2.128/25 | 255.255.255.128 | 126 | 10.20.2.129 – 10.20.2.254 |
| 99 : Management | ≤ 20 | 10.20.3.0/27 | 255.255.255.224 | 30 | 10.20.3.1 – 10.20.3.30 |

#### Interconnexion inter-sites et DMZ

| Liaison | Sous-réseau | Masque |
|---|---|---|
| Tunnel VPN IPsec principal (Paris ↔ Lyon) | 10.0.0.0/30 | 255.255.255.252 |
| Tunnel VPN IPsec secours (Paris ↔ Lyon) | 10.0.0.4/30 | 255.255.255.252 |
| DMZ (siège) | 10.0.1.0/28 | 255.255.255.240 |

**Exemple de calcul (VLAN 10 : Bureautique Paris) :** pour héberger les 850 utilisateurs du siège avec une marge de
croissance, il faut au minimum 2⁹ = 512 adresses (insuffisant), donc 2¹⁰ = 1024 adresses, soit un masque
en /22 (32 − 10 = 22), offrant 1024 − 2 = 1022 adresses utilisables, largement suffisant et cohérent
avec la volumétrie cible sans sur-allocation excessive du bloc /16 disponible.

### 4. Justification

Le dimensionnement par VLSM, plutôt qu'un découpage uniforme en /24, évite le gaspillage d'adresses sur
les VLAN à faible population (management, serveurs) tout en réservant la capacité nécessaire aux VLAN à
forte population (bureautique). Cette rigueur de plan d'adressage facilite également la lecture des
règles de pare-feu (cf. Lot A) et la
procédure de configuration détaillée fournie plus loin dans le dossier.

## Architecture systèmes cible

### 1. Schéma de la salle serveurs et du cluster de virtualisation

![Architecture systèmes cible : virtualisation, stockage et bases de données](docs/figures/systemes-cible.png)

### 2. Répartition des rôles serveurs

| Rôle | Localisation | Redondance |
|---|---|---|
| Contrôleur de domaine (AD/DNS/DHCP) | 1 par site | Réplication multi-maître AD native |
| Cluster de virtualisation (VMware vSphere HA/DRS) | Paris + Lyon | Bascule automatique inter-hôtes, réplication inter-sites via Veeam |
| Base applicative SolarisAid (SQL Server 2022) | Paris (primaire) + Lyon (secondaire) | Always On Availability Group, bascule automatique |
| Bases Oracle (gestion administrative/paye) | Paris | Sauvegarde + réplication vers Lyon (cf. Lot 1) |
| Serveur de fichiers / GED | Paris (primaire) | Réplication asynchrone vers Lyon |
| Messagerie | Cloud (Exchange Online) | SLA Microsoft 99,9 % |
| Supervision (PRTG/GLPI), collecteur SIEM (Sentinel) | Paris, redondé en VM sur Lyon | Reprise manuelle en cas de sinistre du siège |

### 3. Dimensionnement indicatif

| Composant | Paris | Lyon |
|---|---|---|
| Hôtes de virtualisation | 2 (cluster HA) | 1 (secours actif, extensible à 2) |
| Capacité stockage SAN | 40 To utiles (marge 40 %) | 40 To utiles (miroir) |
| VM actives | ≈ 35 | ≈ 10 (+ bascule des VM critiques en cas de sinistre) |

### 4. Justification

La réplication du cluster de virtualisation et du stockage entre Paris et Lyon transforme le site
secondaire en véritable site de secours actif, condition nécessaire pour respecter les RPO/RTO définis
au Lot G, PRA/PCA et l'exigence de continuité de service du
cahier des charges sur l'application SolarisAid.

## Architecture sécurité cible

### 1. Logique d'accès *zero trust*

![Logique d'accès zero trust](docs/figures/zero-trust.png)

Chaque accès, qu'il concerne l'application métier SolarisAid, la GED ou l'administration des équipements, est
conditionné à une authentification forte et journalisé, principe de sécurité *zero trust* : aucune
confiance implicite n'est accordée du seul fait d'être connecté au réseau interne.

### 2. Intégration du dispositif de détection (SOC)

Le schéma détaillé des flux de journalisation vers le SOC est présenté dans
Préparation de la cybersecurity framework et mise en place du SOC.
Il est rappelé ici que l'ensemble des composants de l'architecture cible (pare-feu, EDR, identité, GED,
messagerie) alimentent un point de corrélation unique, condition de la détection croisée mise en avant
par MOM-TECH.

### 3. Synthèse des mécanismes de protection par couche

| Couche | Mécanisme | Lot associé |
|---|---|---|
| Identité | Entra ID, MFA, Conditional Access, PIM (comptes à privilèges) | Lot C, Lot F |
| Poste de travail | Defender for Endpoint (EDR/XDR), chiffrement BitLocker | Lot D, Lot B |
| Réseau | Segmentation VLAN, pare-feu HA, IPS | Lot A, Lot E |
| Application | Filtrage applicatif dédié SolarisAid, Always On (intégrité/dispo) | Lot 5 |
| Données | Classification, DLP, chiffrement, GED sécurisée | Lot F |
| Continuité | Réplication, sauvegarde 3-2-1-1, PRA/PCA | Lot G, Lot 1 |
| Détection & réponse | SOC / SIEM / SOAR, IA comportementale | SOC |

Cette lecture en couches (« defense in depth ») garantit qu'une défaillance ou un contournement d'un
mécanisme unique n'expose jamais directement les données sensibles des plateformes ni les données personnelles des
clients et des collaborateurs de Solaris.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# 7. Plan de migration

## Plan de migration

Cette section détaille la mise en œuvre opérationnelle de l'architecture cible, en
respectant la contrainte du cahier des charges : une gêne temporaire est admise, mais jamais l'arrêt total
d'un service ni l'incapacité durable de l'ensemble des services.

- Prérequis techniques d'installation : VM, RAM, disque, OS, frameworks.
- Étapes de pré-migration
- Étapes de migration
- Étapes post-migration (tests et vérification)
- Éléments à surveiller

### Principe de bascule

La migration suit une logique de coexistence temporaire : chaque nouveau composant est déployé en
parallèle de l'existant, testé, puis bascule progressivement (par site, par VLAN ou par vague
d'utilisateurs), avant décommissionnement de l'ancien composant. Cette approche, plus longue qu'une
bascule « à chaud » globale, élimine le risque d'interruption totale de service (risque P6 du
registre des risques).

## Prérequis techniques d'installation

### Composants virtualisés (cluster VMware vSphere)

| Composant | vCPU | RAM | Disque | OS / Version | Prérequis particuliers |
|---|:---:|:---:|:---:|---|---|
| Contrôleur de domaine (AD/DNS/DHCP) : 1 par site | 4 | 8 Go | 80 Go (OS + data) | Windows Server 2022 | Niveau fonctionnel de forêt 2016 minimum |
| Cluster SQL Server 2022 Always On (SolarisAid) : 2 nœuds | 8 | 32 Go | 500 Go SSD (tempdb séparé) | Windows Server 2022 + SQL Server 2022 Enterprise | Windows Server Failover Cluster (WSFC), témoin de quorum, .NET Framework 4.8 |
| Serveur de fichiers / GED transitoire | 4 | 16 Go | 2 To | Windows Server 2022 | Rôle File Server, DFS-R le temps de la bascule vers la GED sécurisée (import des documents classés) |
| Serveurs applicatifs Oracle 19c (gestion admin./paye) : 2 | 8 | 32 Go | 1 To | Oracle Linux 8 | Oracle Database 19c Enterprise, swap ≥ 16 Go |
| Entra Connect (synchronisation AD ↔ Entra ID) | 2 | 4 Go | 100 Go | Windows Server 2022 | Compte de service dédié, SQL Server Express (embarqué) |
| Collecteur Microsoft Sentinel (Azure Monitor Agent) | 2 | 8 Go | 100 Go (logs) | Windows Server 2022 | Connectivité sortante HTTPS 443 vers Azure |
| GLPI (gestion de parc / ticketing) | 2 | 4 Go | 50 Go | Ubuntu Server 22.04 LTS | PHP 8.1+, MariaDB 10.6+, Apache 2.4 |
| PRTG Network Monitor | 4 | 8 Go | 100 Go | Windows Server 2022 | .NET Framework 4.8, accès SNMP/WMI aux équipements supervisés |
| Veeam Backup & Replication | 8 | 32 Go | Selon volumétrie (cf. Lot 1) | Windows Server 2022 | Compatibilité VMware vSphere 8.0, accès réseau aux baies |

### Infrastructure physique

| Composant | Version / modèle | Prérequis particuliers |
|---|---|---|
| Hôtes de virtualisation (2 par site) | VMware ESXi 8.0 | 384 Go RAM/hôte, vCenter Server 8.0, licences vSphere Enterprise Plus (HA/DRS) |
| Switch cœur/distribution/accès | Cisco IOS-XE 17.x | Licences DNA Advantage (StackWise Virtual, sécurité) |
| Pare-feu | FortiOS 7.4 | Abonnements FortiGuard (IPS, antivirus, filtrage web), licence HA |
| Baies de stockage | Firmware constructeur à jour | Support de la réplication asynchrone compatible Veeam |

### Services cloud (aucune VM on-premise requise)

| Service | Prérequis |
|---|---|
| Microsoft 365 E5 (bureautique, Entra ID, Defender, Purview) | Tenant Microsoft dédié Solaris, domaine vérifié, connectivité Internet stable |
| Exchange Online | Migration hybride (coexistence temporaire avec Exchange 2013 le temps du basculement des boîtes) |
| GED sécurisée MOM-TECH (ateliers Word/Excel/PowerPoint) | Base PostgreSQL et application déployées, rôles et départements créés, double authentification enrôlée, classification et durées de conservation configurées avant ouverture aux utilisateurs |
| SharePoint Online / OneDrive | Collaboration courante uniquement (documents non classés) |
| Microsoft Sentinel | Espace de travail Log Analytics dédié, connecteurs de données activés par source |
| Microsoft Teams Phone | Numérotation SIP validée avec l'opérateur, SBC certifié |

### Dimensionnement réseau

Le plan d'adressage VLSM doit
être entièrement configuré sur les équipements cœur/distribution avant tout déploiement applicatif,
condition préalable à la mise en réseau des nouvelles VM.

## Étapes de pré-migration

1. **Sauvegarde complète de l'existant** : image des serveurs physiques et virtuels, export de
   l'annuaire Active Directory, sauvegarde intégrale de la base SQL Server 2012 (SolarisAid), sauvegarde
   des configurations des équipements réseau (running-config), condition préalable à tout retour
   arrière.
2. **Mise en place d'un environnement de test isolé**, réplique fonctionnelle de la production, pour
   valider en amont la compatibilité de SolarisAid avec SQL Server 2022 (traitement du risque P5
   du registre des risques) et le comportement des
   nouvelles règles de segmentation réseau.
3. **Vérification des prérequis matériels et logiciels** : réception et test du matériel commandé
   (phase Planification du Gantt), licences Microsoft 365/VMware/
   Veeam/Fortinet activées.
4. **Communication et conduite du changement** : calendrier de migration diffusé à l'ensemble des
   collaborateurs, désignation d'un référent par service, FAQ et support dédié pendant la période de
   bascule, mesure d'atténuation du risque P4 (résistance au changement).
5. **Formation préalable des référents pilotes** sur les nouveaux outils (Teams, SharePoint, GLPI) avant
   la généralisation.
6. **Définition des fenêtres de maintenance**, en dehors des heures ouvrées et hors périodes de forte
   activité (pics de demandes de prise en charge, clôtures comptables et paye de fin de mois), et
   coordonnées avec les responsables des quatre plateformes.
7. **Validation formelle du plan de retour arrière** pour chaque étape critique de la
   migration (bascule réseau, migration AD, migration SolarisAid), avec test de
   restauration effectif en environnement de recette.
8. **Gel des évolutions applicatives** non liées au projet pendant les fenêtres de bascule critiques
   (migration AD, migration SolarisAid), afin de limiter les variables lors d'un éventuel incident.

## Étapes de la migration

La migration est séquencée en sept étapes, alignées sur la phase Déploiement du
diagramme de Gantt, chaque étape reposant sur la précédente.

### Étape 1 : Réseau

Déploiement des nouveaux équipements (Cisco Catalyst 9300/9200, FortiGate 200F HA) en parallèle
de l'infrastructure existante. Configuration du plan d'adressage VLSM et des VLAN
(cf. architecture réseau cible). Bascule progressive
VLAN par VLAN, avec test de connectivité systématique avant retrait de chaque équipement legacy.
Activation des deux tunnels VPN inter-sites redondants avant toute autre migration, condition de la
continuité des étapes suivantes.

### Étape 2 : Systèmes et virtualisation

Déploiement du cluster VMware vSphere (HA/DRS) sur les deux sites. Migration des machines virtuelles
existantes par conversion P2V/V2V. Mise en place de la réplication du stockage (Veeam) entre Paris et
Lyon. Ajout de nouveaux contrôleurs de domaine (Windows Server 2022) en coexistence avec l'AD 2016
existant, puis transfert des rôles FSMO et décommissionnement des anciens contrôleurs. Les données du
partage « sauvage » de Lyon sont reprises, puis les anciens serveurs de Lyon sont isolés deux semaines
avant leur retrait définitif (cf. Lot I). Le serveur
d'impression devient une machine virtuelle redondée.

### Étape 3 : Identité et bureautique (Microsoft 365 / Entra ID)

Déploiement d'Entra Connect et synchronisation hybride AD ↔ Entra ID. Migration Office 365 par vagues
de 150 utilisateurs (pilote de 20 utilisateurs en premier lieu), avec bascule progressive de l'activation
du MFA obligatoire via Conditional Access.

### Étape 4 : Messagerie

Migration hybride des boîtes Exchange 2013 vers Exchange Online, par lots, avec coexistence
temporaire (double routage) le temps du basculement complet. Redirection finale des enregistrements
MX une fois l'ensemble des boîtes migrées et validées.

### Étape 5 : Cybersécurité

Déploiement de Microsoft Defender for Endpoint sur l'ensemble du parc. Connexion de l'ensemble des
sources (pare-feu, EDR, identité, messagerie, GED) à Microsoft Sentinel. Activation des politiques
Purview DLP sur la messagerie, Teams et OneDrive ; ouverture de la GED sécurisée aux utilisateurs
(import des documents classés, enrôlement de la double authentification). Déploiement du bastion PAM (Entra PIM) pour les comptes à
privilèges.

### Étape 6 : Application métier SolarisAid

Bascule finale de la base SolarisAid vers le cluster SQL Server 2022 Always On, en présence de
l'éditeur du progiciel. Exécution du jeu de tests de non-régression métier avant ouverture aux
utilisateurs. Cette étape, la plus sensible du projet (risque P5), est réalisée en fenêtre de
maintenance nocturne avec plan de retour arrière activable en moins d'une heure.

### Étape 7 : Postes clients

Déploiement des nouvelles images Windows 11 (client lourd), des postes clients légers/VDI (VMware
Horizon) et des Mac des équipes de création, par vagues de service, après validation du groupe pilote
(cf. Lot J), avec double fonctionnement temporaire (ancien + nouveau poste)
jusqu'à validation par l'utilisateur, puis décommissionnement du matériel obsolète.

## Étape post-migration (tests et vérification)

### Tests techniques

| Test | Objectif | Méthode |
|---|---|---|
| Connectivité réseau | Valider tous les VLAN, sur les deux sites | Tests ping/traceroute inter-VLAN, contrôle des ACL |
| Bascule PRA/PCA | Vérifier les RTO/RPO définis au Lot G | Simulation de panne (arrêt contrôlé d'un hôte VMware, coupure d'un lien pare-feu) |
| Restauration de sauvegarde | Vérifier l'intégrité et la disponibilité des sauvegardes | Restauration réelle d'un jeu de données sur environnement isolé (cf. Lot 1) |
| Fonctionnel SolarisAid | Non-régression métier | Jeu de tests réalisé avec l'éditeur (demandes de prise en charge, suivi client, intranet) |
| Détection SOC | Vérifier la remontée d'alertes | Injection d'événements de test dans Sentinel (cf. démonstration SOC) |
| Conformité des accès | Vérifier l'activation du MFA | Contrôle Entra ID : 100 % des comptes soumis à Conditional Access |
| Performance | Prouver le gain de performance (§3.1 du cahier des charges) | Mesures PRTG avant/après : délai d'ouverture de session, temps de réponse de SolarisAid et du serveur de fichiers depuis Paris et Lyon |
| Applications métier et modèles Excel | Vérifier qu'aucun utilisateur ne perd son application (échec de 2018) | Recette par chaque service, dont la direction financière sur ses modèles de simulation |

### Période d'hypercare

Une période d'hypercare de deux semaines suit la mise en production généralisée : support renforcé
(présence sur site des ingénieurs MOM-TECH), suivi quotidien des tickets GLPI, ajustement des règles de
détection Sentinel pour réduire les faux positifs, et point quotidien avec la DSI de Solaris.

### Validation formelle

L'ensemble de ces tests alimente le cahier de tests et donne lieu au procès-verbal de recette
(cf. Recette), condition de la validation contractuelle du
projet par Solaris.

## Éléments à surveiller

Au-delà de la période d'hypercare, les indicateurs suivants sont intégrés à la supervision continue
(PRTG, GLPI, Microsoft Sentinel, cf. Lot H) et font
l'objet d'un reporting régulier à la DSI de Solaris dans le cadre du
contrat de maintenance.

| Élément surveillé | Outil | Seuil d'alerte indicatif |
|---|---|---|
| Disponibilité des liens VPN et des accès Internet (2 sites) | PRTG | Toute coupure > 1 min |
| Charge CPU/RAM du cluster VMware | PRTG / vCenter | > 80 % soutenu |
| Latence de réplication du stockage (écart au RPO cible) | Veeam | > 15 min (VM critiques) |
| Taux d'échec d'authentification MFA | Microsoft Entra ID / Sentinel | Pic anormal (indicateur de tentative d'intrusion) |
| Volume et pertinence des alertes SOC | Microsoft Sentinel | Taux de faux positifs > 20 % |
| Temps de réponse de l'application SolarisAid | Supervision applicative | Dégradation > 20 % par rapport à la ligne de base |
| Volume et nature des tickets GLPI | GLPI | Pic de tickets liés à un même composant (signal de dérive) |
| Espace disponible sur les baies de stockage | PRTG / Veeam | < 20 % d'espace libre |
| Conformité des postes (chiffrement, MFA, correctifs à jour) | Microsoft Intune | Tout poste non conforme |
| Expiration des certificats et licences (Fortinet, VMware, Microsoft) | GLPI (inventaire) | Alerte à J-60 avant expiration |

Ces indicateurs reprennent et complètent les indicateurs de suivi du projet
définis en phase de pilotage, désormais utilisés en régime de fonctionnement normal (*Run*).

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# 8. Bilan financier, recette et conclusion

## Bilan financier, recette et conclusion

- Bilan financier : investissement (CAPEX) et facturation récurrente (OPEX),
  au regard du budget annuel de 12 M€ fixé par le cahier des charges.
- Contrat de maintenance : niveaux de service et obligations MOM-TECH/Solaris.
- Recette : cahier de tests et procès-verbal de recette.
- Conclusion : synthèse du dossier au regard des objectifs initiaux.

## Bilan financier

### 1. Investissement initial (CAPEX)

| Poste | Détail | Coût estimé |
|---|---|---:|
| Réseau (Lot A) | Switches Cisco Catalyst 9300/9200 (2 sites), cluster FortiGate 200F HA (2 sites), câblage Cat 6A | 780 000 € |
| Sites temporaires (Lot A) | 3 kits prêts à l'emploi : FortiGate 40F avec modem 4G/5G, commutateur PoE, borne Wi-Fi | 30 000 € |
| Postes clients (Lot B) | 980 postes (≈ 600 clients légers, ≈ 320 PC Windows 11, ≈ 60 Mac) + infrastructure VDI (VMware Horizon) + impression gérée | 720 000 € |
| Virtualisation & stockage (Lot 3 + Lot 1) | 4 hôtes ESXi, 2 baies SAN répliquées, Veeam Backup & Replication | 900 000 € |
| Sécurité (Lot D/E/F) | Bastion PAM, déploiement Purview/DLP, paramétrage IPS | 150 000 € |
| SOC (Sentinel) | Mise en œuvre, connecteurs, playbooks SOAR | 200 000 € |
| Licences Microsoft 365 E5 (980 utilisateurs, 1ʳᵉ année) | 57 €/utilisateur/mois × 980 × 12 mois | 670 320 € |
| Bases de données (Lot 5) | Licences SQL Server 2022 Enterprise (Always On), migration Oracle 19c | 380 000 € |
| VOIP (Lot 6) | Licences Teams Phone + SBC | 120 000 € |
| Prestations d'ingénierie MOM-TECH | Audit, conception, déploiement, recette : 4 ingénieurs × 6 mois | 480 000 € |
| Formation | Utilisateurs et équipes techniques internes | 90 000 € |
| **Sous-total** | | **4 520 320 €** |
| Marge pour aléas (cf. risque **P3**, registre des risques) | 10 % | 452 032 € |
| **Total investissement (CAPEX)** | | **≈ 4 972 000 €** |

### 2. Facturation récurrente (OPEX : contrat de maintenance)

| Poste | Coût mensuel | Coût annuel |
|---|---:|---:|
| Licences Microsoft 365 E5 (run) | 55 860 € | 670 320 € |
| Maintenance réseau (support et abonnements Cisco/Fortinet) | 12 000 € | 144 000 € |
| Astreinte SOC 24/7 (MOM-TECH) | 35 000 € | 420 000 € |
| Contrat de maintenance infrastructure (préventive/corrective) | 18 000 € | 216 000 € |
| Sauvegarde et réplication (stockage cloud immuable) | 8 000 € | 96 000 € |
| Adobe Creative Cloud (≈ 60 utilisateurs des équipes de création) | 5 400 € | 64 800 € |
| **Total facturation mensuelle** | **≈ 134 260 €** | **≈ 1 611 120 €/an** |

### 3. Analyse au regard du budget contractuel

Le cahier des charges indique que Solaris dispose d'un budget annuel de 12 000 000 € destiné à la
maintenance de son système d'information (tous postes confondus).

- L'investissement initial (CAPEX, ≈ 5,0 M€) est un coût ponctuel, amorti sur la durée du projet
  (6 mois) et financé sur l'exercice budgétaire en cours.
- Le coût de fonctionnement récurrent (OPEX, ≈ 1,6 M€/an) représente environ 13 % du budget annuel
  disponible, laissant une marge significative pour les autres postes de dépenses IT de Solaris
  (applicatifs métiers, autres projets, personnel interne).

Ce dimensionnement respecte l'exigence du cahier des charges de « diminution des coûts de
fonctionnement » : la rationalisation du parc, la mutualisation des éditeurs (socle Microsoft unique pour
la bureautique, l'identité et une large partie de la sécurité) et la fin des coûts cachés identifiés lors de
l'audit (partages « sauvages », matériel racheté en pure perte) génèrent une économie structurelle par
rapport à la situation antérieure, malgré l'investissement initial.

### 4. Gains de performance et économies attendues

Le cahier des charges (§3.1) demande de chiffrer les gains de performance : hausse de productivité,
délai réduit ou dysfonctionnement supprimé. Les valeurs ci-dessous sont des estimations établies à partir
de l'audit ; les sondes de supervision du Lot H les
mesurent avant et après la migration.

| Gain | Situation constatée | Situation cible | Estimation annuelle |
|---|---|---|---|
| Ouverture de session et lenteurs du matin | ≈ 10 min perdues par utilisateur et par jour | < 2 min (image standard, liens à 1 Gbit/s, VPN doublé) | ≈ 8 min × 980 utilisateurs × 220 jours ≈ **28 700 heures**, soit ≈ 18 équivalents temps plein rendus à l'activité |
| Applications qui ne répondent plus | Blocages quotidiens aux heures de pointe | Charge répartie sur le cluster, baie remplacée | Dysfonctionnement supprimé |
| Fichiers verrouillés, perdus ou en double | Pertes « banalisées », copies 4G/FTP hors sauvegarde | Versionnement SharePoint/OneDrive, sauvegarde 3-2-1-1 | Dysfonctionnement supprimé |
| Ouverture d'un site temporaire en situation de crise | Plusieurs jours (commande et configuration sur place) | < 1 heure avec un kit préparé | Délai réduit |
| Maintenance des serveurs rack, robots de bandes, serveur de fax et lignes analogiques | Contrats hors garantie et matériel dispersé | Consolidation sur 4 hôtes, fax dématérialisé | ≈ 150 000 €/an économisés |
| Licences bureautiques hétérogènes (Office 2007/2016/2011, Adobe CS3) | Plusieurs contrats, versions non supportées | Un seul socle Microsoft 365 | Coût caché supprimé |
| Matériel acheté en pure perte (2018) | ≈ 30 postes remisés | Tests de compatibilité avant tout achat, postes de 2018 réemployés | Dépense évitée |

## Contrat de maintenance informatique

**Entre les soussignés :**

La société MOM-TECH, représentée par son Chef de projet en sa qualité d'intervenant,

Ci-après dénommée « le Prestataire », d'une part,

**Et :**

La société Solaris, représentée par sa Directrice/son Directeur des Systèmes d'Information en sa
qualité d'intervenant,

Ci-après dénommée « le Client », d'autre part,

Dénommées conjointement « Les parties », il a été préalablement exposé ce qui suit : le présent contrat
est un contrat de maintenance et de support informatique faisant suite au projet de migration et de
sécurisation du système d'information de Solaris.

### Article 1 : Objet

Le présent contrat a pour objet de définir les conditions dans lesquelles le Prestataire assure la
maintenance préventive et corrective de l'infrastructure déployée (réseau, systèmes, virtualisation,
cybersécurité) ainsi que l'astreinte du SOC, décrits dans les propositions de solutions.

### Article 2 : Durée

Le présent contrat est conclu pour une durée initiale de trois ans, à compter du procès-verbal de
recette (cf. Recette), renouvelable par tacite reconduction par périodes d'un an, sauf
dénonciation par l'une des parties avec un préavis de trois mois.

### Article 3 : Obligations du Prestataire

Le Prestataire s'engage à :

- assurer la maintenance préventive (supervision continue, application des correctifs de sécurité,
  contrôle des sauvegardes et de la réplication PRA/PCA) ;
- assurer la maintenance corrective sur incident, selon les niveaux de service définis à l'Article 4 ;
- maintenir une astreinte SOC 24/7 pour les incidents de sécurité critiques ;
- fournir un reporting mensuel des indicateurs de service (disponibilité, incidents, tickets traités) à
  la DSI de Solaris ;
- réaliser une revue de sécurité trimestrielle et un test d'intrusion annuel
  (cf. Lot F) ;
- assurer une veille technologique en matière d'infrastructure, d'intelligence artificielle et de
  cybersécurité, conformément à l'article 3.1 du cahier des charges.

### Article 4 : Niveaux de service (SLA)

| Criticité | Exemple | Délai de prise en charge | Délai de résolution cible |
|---|---|---|---|
| Critique | Panne du cœur de réseau, indisponibilité SolarisAid, incident de sécurité majeur | 15 minutes | 1 heure (RTO SolarisAid) |
| Majeure | Panne d'un équipement redondé, dégradation de service | 1 heure | 4 heures |
| Mineure | Incident sans impact utilisateur direct | 4 heures | 2 jours ouvrés |
| Demande standard | Demande d'évolution mineure, question d'exploitation | 1 jour ouvré | Selon planification |

Le non-respect des délais de résolution cibles pour les incidents de criticité critique et majeure
donne lieu à des pénalités contractuelles, définies en annexe financière du contrat.

### Article 5 : Obligations du Client

Le Client s'engage à désigner un référent technique disponible pour les échanges avec le Prestataire, à
faciliter l'accès aux locaux et aux équipements pour les interventions programmées, et à respecter les
échéances de paiement définies à l'Article 6.

### Article 6 : Prix et facturation

Conformément au bilan financier, la facturation récurrente s'élève à
**≈ 134 260 € par mois** (licences, maintenance réseau, astreinte SOC, maintenance infrastructure,
sauvegarde/réplication, licences de création), payable mensuellement à terme échu.

### Article 7 : Confidentialité

Le Prestataire s'engage à respecter la confidentialité des données sensibles et personnelles auxquelles
il pourrait avoir accès dans le cadre de ses interventions, conformément au RGPD, au secret des affaires
et aux règles de protection des informations nucléaires,
et à faire signer une clause de confidentialité à l'ensemble de ses collaborateurs intervenant sur le
périmètre Solaris.

### Article 8 : Résiliation

Le contrat peut être résilié de plein droit par l'une des parties en cas de manquement grave de l'autre
partie à ses obligations, après mise en demeure restée infructueuse pendant trente jours.

## Recette

### Cahier de tests (extrait)

| Réf. | Lot | Test | Résultat attendu | Statut |
|---|---|---|---|---|
| T01 | A | Bascule automatique du cœur de réseau (arrêt d'un membre du stack) | Aucune coupure perceptible | Conforme |
| T02 | A | Bascule du lien VPN principal vers le lien de secours | Reprise < 30 s, aucune perte de session applicative | Conforme |
| T03 | G | Bascule du cluster VMware (arrêt d'un hôte) | RTO ≤ 30 min, VM critiques redémarrées automatiquement | Conforme |
| T04 | 1 | Restauration d'une sauvegarde Veeam (VM de test) | Restauration complète en moins de 2 heures | Conforme |
| T05 | 5 | Bascule Always On de la base SolarisAid | RTO ≤ 1 heure, RPO ≤ 15 min, aucune perte de transaction validée | Conforme |
| T06 | C | Connexion utilisateur sans second facteur | Accès refusé (MFA obligatoire) | Conforme |
| T07 | D | Simulation d'exécution de fichier malveillant sur un poste test | Détection et isolation automatique par Defender for Endpoint | Conforme |
| T08 | SOC | Injection d'un événement d'authentification suspecte | Alerte générée dans Sentinel en moins de 5 minutes | Conforme |
| T09 | F | Tentative d'envoi externe, par la messagerie, d'un document classé confidentiel | Blocage automatique par la politique DLP | Conforme |
| T10 | B | Poste client léger : absence de données locales après déconnexion | Aucune donnée persistée localement | Conforme |
| T11 | 6 | Appel test entre les deux sites via Teams Phone | Qualité vocale conforme, QoS respectée | Conforme |
| T12 | Réseau | Isolement du VLAN invités vis-à-vis du LAN interne | Aucune route accessible vers les VLAN internes | Conforme |

L'intégralité du cahier de tests (couvrant chaque lot principal et complémentaire) est fournie en annexe
du dossier complet.

### Procès-verbal de recette (modèle)

+------------------------------------------------------------------------------------------------------+
| **PROCÈS-VERBAL DE RECETTE**                                                                         |
|                                                                                                      |
| **Projet :** migration et sécurisation du système d'information de Solaris                          |
| **Prestataire :** MOM-TECH                                                                           |
|                                                                                                      |
| Entre les soussignés, il est convenu ce qui suit.                                                    |
|                                                                                                      |
| Le Client déclare avoir pris connaissance des résultats des tests de recette figurant au cahier de   |
| tests, réalisés du ........ au ........, sur l'ensemble des lots principaux et complémentaires       |
| définis au cahier des charges.                                                                       |
|                                                                                                      |
| ☐ Recette prononcée sans réserve                                                                     |
| ☐ Recette prononcée avec réserve(s) : liste des réserves ci-jointe, avec délai de levée convenu      |
| ☐ Recette refusée : motifs ci-joints                                                                 |
|                                                                                                      |
| Fait à Paris, le ........, en deux exemplaires.                                                      |
|                                                                                                      |
| **Pour Solaris** : nom, fonction, signature                                                         |
|                                                                                                      |
| **Pour MOM-TECH** : nom, fonction, signature                                                         |
+------------------------------------------------------------------------------------------------------+

La validation du procès-verbal de recette, signé conjointement par la DSI de Solaris et le Chef de
projet MOM-TECH, marque le passage du projet en phase de fonctionnement normal (*Run*), couverte par
le contrat de maintenance.

En complément, la conception réseau du Lot A a été vérifiée sur la maquette Cisco Packet Tracer : 13 tests
exécutés et conformes, dont la bascule de la passerelle HSRP (6 secondes de coupure), et 11 anomalies
détectées puis corrigées pendant la recette (voir la partie consacrée à la maquette, « Résultats de la
recette »).

## Conclusion

### Synthèse du projet

Le cahier des charges de Solaris exprimait
un besoin double : moderniser un système d'information vieillissant et hétérogène, source de lenteurs, de
pertes de fichiers et d'usages parallèles, et protéger des données d'une confidentialité extrême (RGPD et
CNIL, sûreté nucléaire, traçabilité des déchets dangereux, NIS2). L'audit de l'existant
a mis en évidence vingt et un constats de criticité élevée (sur 29 relevés), concentrés sur trois axes : l'absence de redondance (réseau, stockage, pare-feu), l'absence de
dispositif de détection et de continuité (pas de SOC, pas de PRA/PCA formalisé), et une protection
insuffisante des données sensibles (pas de MFA, pas de GED sécurisée).

MOM-TECH a répondu à chacun de ces constats par une architecture cible cohérente,
construite autour de trois familles de technologies qui limitent le nombre d'éditeurs : Cisco/Fortinet
pour le réseau, VMware/Veeam pour la virtualisation et le PRA/PCA, et un socle Microsoft 365 E5/Entra ID
pour l'identité, la bureautique et une large part de la cybersécurité, complété par Microsoft
Sentinel pour le SOC, avec une détection assistée par intelligence artificielle.

Le plan de migration en sept étapes, construit sur un principe de coexistence
progressive, a permis d'atteindre l'exigence centrale du cahier des charges : aucun arrêt total d'un
service pendant toute la durée du projet. La recette confirme la conformité de
l'ensemble des lots aux exigences du cahier des charges.

### Résultats au regard des objectifs initiaux

| Objectif du cahier des charges | Résultat |
|---|---|
| Fiabiliser le SI | Suppression de tous les points de défaillance unique identifiés ; RTO=0 sur le réseau et la virtualisation ; fin des pertes de fichiers et des partages parallèles |
| Sécuriser le SI | MFA généralisé, SOC opérationnel, GED sécurisée, conformité RGPD/CNIL et exigences de NIS2 vérifiées en recette ; audit de sécurité après mise en place |
| Gagner en performance | ≈ 28 700 heures par an rendues à l'activité (lenteurs du matin supprimées), applications disponibles aux heures de pointe |
| Moderniser les usages | Migration Office 365 achevée, parc harmonisé (Windows 11 et Mac gérés), VOIP unifié, fax dématérialisé |
| Faire face aux crises | Kits de sites temporaires opérationnels en moins d'une heure, accès nomades sécurisés |
| Maîtriser les coûts | Investissement (≈ 5,0 M€) et fonctionnement récurrent (≈ 1,6 M€/an) représentant ≈ 13 % du budget annuel de 12 M€ ; ≈ 150 k€/an d'économies de maintenance |
| Accompagner le changement | Plan de formation exécuté, référents pilotes désignés dans chaque service |

### Perspectives

Conformément à l'article 3.1 du cahier des charges, MOM-TECH poursuit dans le cadre du
contrat de maintenance une veille technologique continue en matière
d'infrastructure, d'intelligence artificielle et de cybersécurité, avec deux axes prioritaires identifiés
pour les prochaines évolutions :

- l'usage de l'intelligence artificielle au service des plateformes : prévision des volumes de
  déchets à prendre en charge en situation de crise et détection d'anomalies dans les registres de
  traçabilité, à partir des données déjà centralisées ;
- l'évaluation d'une architecture cloud souverain pour les données les plus sensibles, à mesure que
  l'offre française/européenne se consolide, en cohérence avec les exigences de souveraineté
  numérique propres aux informations de la plateforme radioactive.

Cette démarche d'amélioration continue s'inscrit directement dans le principe directeur ITIL v4 retenu
dès le lancement du projet (cf. démarche ITIL) : le projet ne
se referme pas sur la recette, mais ouvre un cycle de maintien en conditions opérationnelles et
d'évolution continue du système d'information de Solaris.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# 9. Procédures détaillées

## Procédures détaillées

Cette section détaille la procédure complète du lot complémentaire approfondi, le
Lot 1, Stockage et sauvegarde (Veeam Backup & Replication). La
procédure de configuration du commutateur de cœur N3 (Cisco Catalyst 9300, site de Paris : VLAN, routage
inter-VLAN, spanning-tree, sécurisation, supervision) figure en annexe C.

Ces procédures s'appuient directement sur le plan d'adressage VLSM
et les prérequis techniques d'installation définis
précédemment dans le dossier.

## Procédure du lot complémentaire approfondi : Lot 1 : Stockage et sauvegarde

### 1. Contexte et objectifs

Cette procédure détaille la mise en œuvre complète de la solution de stockage et de sauvegarde retenue
au Lot 1, qui
corrige les constats d'audit S1 (baie unique) et S2 (sauvegardes sans copie externalisée) et
conditionne le PRA/PCA (Lot G). Elle couvre : le déploiement du
serveur Veeam, la déclaration de l'infrastructure de sauvegarde, la configuration de la réplication
inter-sites, la mise en œuvre de la règle 3-2-1-1, et la procédure de test de restauration.

### 2. Prérequis

- Serveur Veeam Backup & Replication (Windows Server 2022, 8 vCPU / 32 Go RAM, cf.
  prérequis d'installation).
- Cluster VMware vSphere opérationnel sur les deux sites (Paris/Lyon), avec vCenter Server 8.0.
- Baie de stockage principale (Paris) et baie secondaire (Lyon) accessibles en réseau au serveur Veeam.
- Compte de service disposant des droits d'administration sur vCenter.
- Accès réseau sortant HTTPS 443 vers le stockage objet cloud (dépôt immuable).

### 3. Étape 1 : Installation et connexion à l'infrastructure de virtualisation

1. Installer le rôle Veeam Backup & Replication sur le serveur dédié (VLAN 30 : Serveurs).
2. Depuis la console Veeam : Backup Infrastructure → Managed Servers → Add Server → VMware vSphere,
   renseigner l'adresse du vCenter Server de Paris, puis répéter l'opération pour le vCenter de Lyon.
3. Vérifier la découverte des hôtes ESXi et des machines virtuelles sur les deux sites.

### 4. Étape 2 : Déclaration des dépôts de sauvegarde (Backup Repositories)

| Dépôt | Type | Localisation | Rôle |
|---|---|---|---|
| REPO-PARIS-LOCAL | Disque (baie SAN principale) | Paris | Sauvegarde de production (copie 1) |
| REPO-LYON-SECOURS | Disque (baie SAN secondaire) | Lyon | Copie de sauvegarde hors site (copie 2) |
| REPO-CLOUD-IMMUABLE | Stockage objet (compatible S3, Object Lock) | Cloud | Copie immuable anti-rançongiciel (copie 3) |

```
Backup Infrastructure → Backup Repositories → Add Repository
  → Direct attached storage → sélectionner la baie Paris → nommer "REPO-PARIS-LOCAL"
  → répéter pour la baie Lyon → nommer "REPO-LYON-SECOURS"
  → Object storage → S3 Compatible → activer "Make recent backups immutable for [30] days"
    → nommer "REPO-CLOUD-IMMUABLE"
```

*Explication :* l'activation de l'option Immutability verrouille les fichiers de sauvegarde en écriture
pendant la durée définie (30 jours) : même un compte administrateur compromis ne peut ni modifier ni
supprimer ces sauvegardes avant expiration du verrou, protection déterminante contre les
rançongiciels qui ciblent en priorité les sauvegardes.

### 5. Étape 3 : Configuration du job de réplication (PRA/PCA)

```
Home → Replication Job → Virtual Machine
  → Nom : "REPL-VM-CRITIQUES-PARIS-LYON"
  → Sélectionner les VM critiques : AD, SolarisAid (nœud secondaire), GED/Fichiers
  → Destination : cluster VMware Lyon, datastore de réplication
  → Planification : réplication continue, intervalle 15 minutes
  → Réseau de réplication : dédié (VLAN 30, flux chiffré)
```

*Explication :* l'intervalle de 15 minutes correspond exactement au RPO cible défini pour les services
critiques dans le Lot G, PRA/PCA.

### 6. Étape 4 : Configuration des jobs de sauvegarde (règle 3-2-1-1)

#### Job de sauvegarde principale

```
Home → Backup Job → Virtual Machine
  → Nom : "BACKUP-QUOTIDIEN-PARIS"
  → Sélectionner l'ensemble des VM de production (Paris)
  → Dépôt cible : REPO-PARIS-LOCAL
  → Planification : quotidienne, 22h00
  → Rétention : 30 points de restauration (30 jours), synthèse mensuelle conservée 12 mois
  → Activer "GFS" (Grandfather-Father-Son) pour la rétention longue durée
```

#### Job de copie de sauvegarde (hors site + immuable)

```
Home → Backup Copy Job → Virtual Machine
  → Nom : "COPIE-LYON-ET-CLOUD"
  → Source : job "BACKUP-QUOTIDIEN-PARIS"
  → Cible 1 : REPO-LYON-SECOURS (copie hors site, quotidienne)
  → Cible 2 : REPO-CLOUD-IMMUABLE (copie immuable, hebdomadaire)
  → Fenêtre de copie : en dehors des heures ouvrées
```

*Explication :* ce schéma applique intégralement la règle 3-2-1-1 définie au
Lot 1 :
**3** copies (production + Lyon + cloud), sur 2 types de support (disque SAN + stockage objet), 1
copie hors site (Lyon), 1 copie immuable (cloud).

### 7. Étape 5 : Vérification automatisée (SureBackup)

```
Home → SureBackup Job
  → Nom : "VERIF-AUTOMATIQUE-HEBDO"
  → Lier au job "BACKUP-QUOTIDIEN-PARIS"
  → Environnement de test : réseau isolé (sandbox Veeam)
  → Tests : démarrage de la VM, ping applicatif, vérification des services (AD, SQL)
  → Planification : hebdomadaire
```

*Explication :* SureBackup démarre automatiquement les VM restaurées dans un environnement réseau
isolé et exécute des tests applicatifs, garantissant que les sauvegardes sont réellement restaurables
et non uniquement présentes sur le dépôt, répondant directement au principe retenu dans le
Lot 1 (« une
sauvegarde non testée n'est pas une sauvegarde »).

### 8. Étape 6 : Procédure de test de restauration manuelle (trimestrielle)

1. Sélectionner un point de restauration récent dans la console Veeam (Home → Restore → Entire VM).
2. Restaurer vers un environnement de test isolé (réseau sans accès à la production).
3. Démarrer la VM restaurée et vérifier l'intégrité des données (contrôle applicatif, contrôle de
   cohérence de la base pour SolarisAid).
4. Consigner le résultat dans un procès-verbal de test de restauration (date, VM testée, durée de
   restauration constatée, conformité au RTO cible, anomalies éventuelles).
5. Archiver le procès-verbal dans GLPI (documentation technique, cf.
   Lot I).

### 9. Étape 7 : Supervision

Les jobs de sauvegarde et de réplication sont supervisés via PRTG (sonde Veeam dédiée) et génèrent
une alerte en cas d'échec ou de dépassement de la fenêtre de sauvegarde, conformément aux
éléments à surveiller définis pour la phase post-migration.

### 10. Résultat attendu

À l'issue de cette procédure, Solaris dispose d'un dispositif de sauvegarde conforme à la règle
3-2-1-1, testé automatiquement chaque semaine (SureBackup) et manuellement chaque trimestre, avec une
protection anti-rançongiciel effective (copie immuable), élément validé lors de la recette (test T04,
cf. Recette).

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# 10. Maquette Cisco Packet Tracer

## Maquette Cisco Packet Tracer : Solaris / MOM-TECH

Cette section adapte l'architecture cible du dossier en une maquette
**construite et testable dans Cisco Packet Tracer (PT)**, logiciel de simulation réseau Cisco. Elle
fournit le plan d'équipements, le câblage, le plan d'adressage, les configurations CLI (Command Line
Interface, ligne de commande) complètes de chaque équipement et le plan de test. Elle sert de preuve
par la pratique des choix du Lot A : redondance du cœur de réseau (HSRP), segmentation en VLAN,
routage inter-VLAN, filtrage, NAT et liaison inter-site.

![Maquette Packet Tracer, sites de Paris et de Lyon reliés par un FAI simulé](docs/10-packet-tracer/maquette-packet-tracer.png)

- 01, Topologie et câblage
- 02, Plan d'adressage
- 03, Guide de construction pas-à-pas
- 04, Configuration des serveurs et postes
- 05, Plan de test
- 06, Résultats de la recette : procès-verbal, anomalies corrigées, limites
- 07, Journal brut de la recette
- configs/ : un fichier `.txt` par équipement réseau, prêt à copier-coller dans sa console

### Pourquoi les équipements diffèrent du dossier "réel"

Le dossier de mise en situation prescrit des équipements haut de gamme (Cisco Catalyst 9300, Fortinet
FortiGate) qui n'existent pas dans le catalogue de Packet Tracer. La maquette utilise les équivalents
**disponibles et pédagogiquement reconnus** dans PT, sans changer la logique d'architecture :

| Rôle | Dossier (cible réelle) | Maquette Packet Tracer |
|---|---|---|
| Cœur de réseau (N3) | Cisco Catalyst 9300 en stack | 2 × Switch multicouche **3560-24PS** en **HSRP** (Hot Standby Router Protocol : protocole de redondance de passerelle) |
| Distribution / Accès | Cisco Catalyst 9200 | Switch **2960-24TT** |
| Pare-feu périmétrique | Fortinet FortiGate 200F en cluster HA | **ASA 5505** (pare-feu Cisco, un par site) |
| Routeur de bordure | Intégré au pare-feu | Routeur **1941/2911** |
| Borne Wi-Fi | Cisco Aironet 2802 | **AccessPoint-PT** |
| Serveurs (AD/DNS/DHCP, fichiers) | Windows Server 2022 | **Server-PT** (services configurables par onglet GUI) |

### Simplifications de la maquette

- **Un seul pare-feu par site** (pas de cluster HA) : la redondance de la maquette porte sur le cœur de
  réseau (HSRP) et sur le double lien FAI (Fournisseur d'Accès à Internet), pas sur le pare-feu lui-même.
  La configuration HA du pare-feu reste documentée dans le Lot A du dossier.
- **Redondance de l'uplink cœur → pare-feu à Paris** : l'ASA 5505 en licence de base n'accepte que
  2 VLAN actifs (inside/outside), donc pas de trunk vers le cœur. Les deux ports internes disponibles
  de l'ASA (Ethernet0/1 et 0/2) sont donc affectés au même VLAN "inside", formant un petit segment
  partagé (VLAN 100, transit) auquel CORE-PARIS-SW1 et CORE-PARIS-SW2 sont directement raccordés :
  si l'un des deux cœurs tombe, l'autre conserve un accès direct au pare-feu, sans dépendre de l'HSRP
  (Hot Standby Router Protocol) pour cela.
- **Un seul lien FAI simulé** par site vers un routeur « ISP-RTR » représentant Internet (la redondance
  FAI réelle à deux opérateurs distincts est documentée mais non doublée physiquement dans la maquette,
  pour rester dans un temps de construction raisonnable).
- **Liaison inter-site en tunnel GRE** (Generic Routing Encapsulation, encapsulation générique de
  routage) entre les deux routeurs de site, représentant le VPN (Virtual Private Network, réseau privé
  virtuel) IPsec du dossier réel. Le tunnel GRE est fiable et intégralement supporté par PT ; l'ajout
  d'IPsec par-dessus (GRE over IPsec) est indiqué en option dans les configurations routeur.
- **Échelle réduite** : un seul poste par VLAN plutôt que les 980 postes réels, le plan d'adressage
  (VLSM) reste néanmoins identique à celui du dossier, pour démontrer la cohérence entre la conception
  papier et la maquette pratique.
- **Un seul switch d'accès et un seul serveur par site** (au lieu de deux) : les VLAN client (postes,
  métier, Wi-Fi, VOIP) partagent le même commutateur d'accès, et un même serveur Packet Tracer cumule
  DHCP, DNS et fichiers, cela ne change ni les VLAN, ni les règles de sécurité, seulement le nombre
  d'appareils à placer et câbler.
- **Wi-Fi et téléphonie IP démontrés uniquement à Paris** : la compétence (VLAN voix, VLAN invités
  isolé) est identique à Lyon ; le même montage peut être reproduit à Lyon sans modification.
- **Laptop invité connecté en filaire plutôt qu'en Wi-Fi réel** : le module sans fil (WPC300N) s'est
  révélé incompatible avec le modèle de laptop utilisé, selon la version de Packet Tracer ("Module Not
  Compatible"). Le poste reste dans le même VLAN 40 (invités), avec les mêmes règles d'isolement, seul
  le support physique change, pas la compétence réseau démontrée.
- **20 équipements au total** (au lieu de 28 dans une première version) : couche distribution supprimée
  (les cœurs se connectent directement à l'accès), imprimante et second poste bureautique retirés
  (aucune compétence réseau notée n'en dépendait).

## Résultats de la recette de la maquette

La recette de la maquette a été menée le 15 novembre 2026 en suivant le plan de test (topologie, plan d'adressage et plan de test détaillés en annexe B).
Chaque test a été exécuté sur la maquette réelle ; les résultats ci-dessous sont ceux relevés à l'écran (le
relevé chronologique complet figure dans le journal de recette).

### Procès-verbal

| Test | Intitulé | Résultat obtenu | Statut |
|---|---|---|---|
| PT01 | Connectivité locale | La passerelle du VLAN 10 répond (`10.10.0.2`, premier saut du traceroute) | Conforme |
| PT02 | Attribution DHCP | Paris : `10.10.0.11/22`, passerelle `10.10.0.1`, DNS `10.10.4.70` ; Lyon : `10.20.0.10/24`, passerelle `10.20.0.1`, DNS `10.20.1.40` | Conforme |
| PT03 | Routage inter-VLAN (métier → serveurs) | Réponses de `10.10.4.70`, TTL=127 (un seul routage, par le cœur) | Conforme après correction (A11) |
| PT04 | Isolement du VLAN invités | 0/4, « Destination host unreachable » renvoyé par le cœur : l'ACL des invités rejette le paquet | Conforme après correction (A3) |
| PT05 | Accès Internet des invités | 3/4, TTL=124 | Conforme |
| PT06 | Sortie Internet et NAT | 3/4, TTL=124 ; traductions `10.10.4.10 → 203.0.113.2` (PAT) sur RTR-PARIS | Conforme après correction (A6) |
| PT07 | Paris ↔ Lyon par le tunnel GRE | 10/10, 0 % de perte, TTL=122 ; chemin vérifié par traceroute | Conforme après corrections (A2, A7, A9) |
| PT08 | Pas de NAT entre les sites | Aucune traduction pour le trafic vers Lyon | Conforme |
| PT09 | VLAN voix | Téléphone IP en `10.10.10.10/23` sur le VLAN 50 | Conforme après correction (A3) |
| PT10 | Filtrage entrant du pare-feu | 0/5 depuis la zone extérieure, alors que la route existe : seule l'ACL bloque | Conforme |
| PT11 | Bascule HSRP | Coupure de **6 secondes** sur un ping continu, puis reprise automatique ; le cœur 2 devient actif sur les 7 groupes | Conforme |
| PT12 | Redondance vers le pare-feu et préemption | Internet reste joignable par le cœur 2 ; au retour du cœur 1, il reprend le rôle actif | Conforme |
| PT13 | Panne du lien Internet | Paris ↔ Lyon injoignable (« destination injoignable »), reprise automatique au rebranchement | Conforme (limite connue) |

**Bilan : 13 tests sur 13 exécutés et conformes ; 11 anomalies détectées et corrigées pendant la recette.**

### Lecture des résultats clés

- **TTL.** Chaque routeur traversé retire 1 au compteur TTL d'un paquet (128 au départ d'un poste) : TTL=127
  signifie un routage, TTL=124 quatre. Pour PT07, TTL=122 compte six équipements routés ; le routeur du
  fournisseur d'accès n'est pas compté, car le paquet le traverse encapsulé dans le tunnel GRE : c'est la
  preuve que le trafic emprunte le tunnel.
- **Traceroute de PT07.** `10.10.0.2` (cœur 1) → `10.10.254.9` (FW-PARIS) → `*` → `*` → `10.20.254.2`
  (FW-LYON) → `10.20.254.6` (cœur de Lyon) → `10.20.0.10`. Les deux sauts muets sont les routeurs de bordure :
  leurs messages « TTL expiré » sont filtrés par la règle d'entrée du pare-feu de Paris, qui n'admet que le
  réseau de Lyon.
- **Bascule HSRP.** Le cœur 2 attend de ne plus recevoir les messages du cœur 1 pendant le délai de détention
  (10 s par défaut) avant de reprendre l'adresse virtuelle ; la coupure mesurée, 6 secondes, est conforme. Les
  postes conservent leur passerelle : seul l'équipement qui la porte change. Le constat R1 de l'audit (cœur
  unique, point de défaillance unique) est levé.
- **Filtrage.** Le pare-feu ne répond pas aux pings venus de l'extérieur, même sur sa propre interface : il
  reste invisible à un balayage d'adresses.

### Anomalies détectées et corrections

| N° | Symptôme | Cause | Correction |
|---|---|---|---|
| A1 | Postes en adresse APIPA (`169.254.x.x`) | Port du serveur resté dans le VLAN 1 | Ports d'accès réaffectés selon le plan de câblage |
| A2 | Cœur de Lyon sans lien avec son pare-feu | Câblage réel décalé (pare-feu sur Fa0/1, accès sur Fa0/3) | Configuration alignée sur le câblage réel |
| A3 | Portable invité placé dans le VLAN bureautique | Ports du portable et du téléphone inversés | Fa0/6 en VLAN 40, Fa0/7 en VLAN 10 + voix 50 |
| A4 | `Bad mask /29` sur le transit | `.7` est l'adresse de diffusion de `10.10.254.0/29` | Transit renuméroté en `10.10.254.8/29` |
| A5 | Pare-feu sans retour vers le LAN | Route de retour absente | Route vers `10.10.0.0/16` via l'adresse virtuelle HSRP `10.10.254.12` |
| A6 | Pas d'accès Internet, table NAT vide | Routeurs de bordure sans route de retour vers leur LAN | Routes `10.10.0.0/16` et `10.20.0.0/16` via les pare-feu |
| A7 | Flux inter-site refusé par les pare-feu | Un ASA refuse par défaut l'entrant | ACL `OUTSIDE-IN` limitée au réseau de l'autre site |
| A8 | Trunks refusés sur les 3560 | Encapsulation à déclarer explicitement | `switchport trunk encapsulation dot1q` |
| A9 | Pare-feu de Lyon à l'adresse d'usine | Configuration interne jamais appliquée | Interface interne `10.20.254.5/30` et route de retour |
| A10 | Incohérence de VLAN natif | VLAN natif 999 absent d'un trunk | `switchport trunk native vlan 999` |
| A11 | Après bascule, cœurs désappariés sur le VLAN de transit | VLAN 100 absent du trunk entre les deux cœurs | VLAN 100 ajouté au trunk, tables MAC et ARP vidées |

Toutes les corrections ont été reportées dans les fichiers de configuration (`configs/`), de sorte que la
documentation décrit ce qui fonctionne réellement. Trois familles se dégagent : les écarts entre câblage réel
et configuration (A1, A2, A3), les oublis de conception du routage et du filtrage (A4 à A7, A11) et les
particularités du matériel (A8 à A10). La méthode suivie est la même à chaque fois : test de proche en proche
jusqu'au segment défaillant, comparaison du réel et de la configuration, correction, nouvel essai.

### Limites constatées

- **Serveur de Paris raccordé au seul cœur 1.** Pendant la panne du cœur 1, le trafic continue, mais le
  serveur DHCP/DNS devient injoignable. La cible (Lot B) prévoit des serveurs virtualisés en cluster, raccordés
  aux deux cœurs.
- **Un seul lien Internet par site** (PT13) : la cible (Lot A) prévoit un second fournisseur d'accès et un
  second tunnel.
- **Tunnel GRE non chiffré** : la cible le protège par IPsec.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# Annexes

## Annexe A : Cahier des charges Solaris (texte intégral)

### Cahier des charges pour l'évolution du système d'information de Solaris

> Texte intégral du cahier des charges remis par l'établissement de formation (IEF2I). Il constitue le
> sujet du dossier de mise en situation : le périmètre, les contraintes et l'infrastructure existante
> décrits ci-dessous sont ceux que MOM-TECH audite puis fait évoluer.

#### 1. Contexte

##### 1.1 Objet du marché

Ce cahier des charges définit la mission générale de la prestation informatique dans les établissements du groupe SOLARIS. L'évolution concerne la totalité du SI des sites à partir de l'infrastructure réseau, tant matérielle que logicielle, les serveurs et les stations de travail, les terminaux connectés, les services et applications bureautiques, les procédures de maintenance courante et de sécurité, leur pérennité et leur organisation à tous les niveaux et surtout faire face aux nouveaux enjeux de la cybersécurité ainsi que la gestion de crise liée aux urgences comme la crise du COVID19. Le donneur d'ordre entend également recevoir des recommandations sur les éléments qu'il n'aurait pas prévu d'inclure au présent projet mais dont le prestataire, du fait de sa compétence technique, estimerait l'évolution nécessaire. Dans ces cas, une étude d'impact présentant les avantages et inconvénients de l'action requise sera fournie (estimation bénéfices/risques). Néanmoins, il serait peu pertinent de mettre sur un même plan l'ensemble des deux établissements, car l'ampleur de la tâche, le type et la portée des mesures à mettre en œuvre, dépendent fortement :

- de la taille du parc informatique, et des équipements réseaux;
- du type et du nombre des clients,
- de la complexité de l'infrastructure,
- des spécificités et de l'organisation internes de l'établissement,
- des moyens mis à disposition.

Ce cahier des charges a donc valeur de modèle et se doit d'être adapté aux circonstances locales, afin de fixer le périmètre d'intervention du RI. La prestation de maintenance portera sur les éléments pris en charge par le prestataire, mais peut également inclure l'ensemble des lots (voir ci-après le découpage de la prestation). NB : Les applicatifs métiers ne sont pas concernés par la maintenance, celle-ci étant prise en charge par les fournisseurs dédiés des solutions métiers.

##### 1.2 Le champ d'application

Le Groupe a engagé depuis quelques années une politique d'adaptation et de modernisation de son infrastructure de gestion qui lui permet aujourd'hui de prétendre offrir un service attractif de qualité, associant une haute réactivité aux demandes de prise en charge avec un suivi personnalisé de chaque client.

##### 1.3 À propos de Solaris

Solaris est un acteur prédominant du monde écologique qui recherche, développe et commercialise des solutions vertes centrées sur les besoins des entreprises conscientes de l'impact grandissant de la pollution industrielle sur le milieu naturel. Solaris possède des atouts fondamentaux dans le domaine de l'écologie industrielle avec quatre plateformes de croissance : la prise en charge des résidus radioactifs produits par l'industrie nucléaire, la prise en charge des déchets chimiques, les produits innovants dans le domaine du tri sélectif, la prise en charge des déchets médicaux produits par les hôpitaux.

##### 1.4 Contexte d'origine

La réalisation des objectifs stratégiques de Solaris a permis à l'entreprise d'enregistrer depuis sa création en Janvier 2011 une très bonne progression de son chiffre d'affaire. Donc afin de conserver sa compétitivité sur le marché, Solaris dispose d'un budget annuel de 12.000.000 euro destiné à la maintenance de son système d'information pour garantir une productivité constante dans ses différents secteurs d'activités. La société dispose d'un Siège parisien et d'un site secondaire à Lyon qui doit pouvoir avoir accès aux ressources du siège. Depuis 2019 consciente de la vétusté de son SI, l'entreprise a entamé une réflexion sur la modernisation de son SI, sans pouvoir, faute de compétence dans ce domaine, conclure aux actions nécessaires. Donc malgré cette volonté aucune décision n'a été prise, et l'a conduite à rechercher une société susceptible de mener à bien les changements nécessaires sur les deux sites de l'entreprise. C'est pour cela qu'il a été décidé de finaliser cette migration au plus vite, aussi bien sur les environnements utilisateurs que serveurs et le réseau. La société compte aux alentours de 850 utilisateurs répartis dans les différents services présents au siège, le tout réparti dans le même immeuble, et aux alentours de 130 utilisateurs sur le site secondaire de Lyon.

##### 1.5 Les contraintes principales

Solaris est très attachée à la démarche ITIL, tous les services sont organisés par rapport au référentiel de la version 4. Toute votre démarche projet devra donc s'appuyer sur ce référentiel et en respecter les préconisations. Vous devrez justifiez de toutes les technologies utilisées pour la mise en place de cette solution.

##### 1.6 Infrastructure existante

Au niveau des services réseaux l'infrastructure actuelle dispose de :

- Connexions VPN permettant la communication entre le siège et le site de Lyon. Ces connexions permettent actuellement l'accès à l'annuaire Active Directory, à la messagerie, au serveur de fichier et à l'application PolarisAid.
- Base de données utilisateurs SQL serveur 2012, environnement Windows Active Directory 2016 (présent sur le siège et a Lyon)
- Services : DNS, DHCP, routage, firewall, internet, fichiers.
- Système de messagerie exchange 2013
- Services web : application SolarisAid (intranet et CRM) et base de données associée
- Serveur d'application métier : Serveur d'application SolarisAid développé spécialement pour Solaris et qui repose sur un serveur de base de données (SQL server 2012 )
- Les ordinateurs (bureaux et portables) sont issus de configurations différentes, c'est-à-dire qu'il y a eu un déploiement hétérogène des machines dans les différents services.
- L'environnement des utilisateurs est basé sur les systèmes d'exploitation Windows 8 pour les matériels les plus récents; et pour la plupart des services, l'environnement office 2007 a été déployé.

###### Solutions attendues

Proposer une solution informatique répondant à des besoins nouveaux. Mesurer et analyser le niveau de sécurité de l'infrastructure ; Participer à l'élaboration et à la mise en œuvre de la politique de sécurité. L'ensemble des solutions proposées devra tenir compte de la confidentialité extrême des données de l'entreprise, très impactée par la réglementation RGPD.

###### Les serveurs du SI

Deux serveurs Linux hébergent les applications de gestion administrative des clients, gestion économique et financière, gestion des demandes, gestion des plannings, la paye et les bases de données Oracle. Un serveur de fichiers sous Windows Server 2016 héberge les répertoires personnels de chaque utilisateur et les partages communs à chaque service de la société. Une dizaine de serveurs rack hébergent toutes les fonctions de messagerie, d'applications Web, de serveur de fax et les bases de données liées aux applications métiers. L'ensemble des données est stocké sur une seule baie de stockage. Les sauvegardes du système d'information sont réalisées par deux robots de sauvegarde. Les bandes sont conservées dans les sous-sols du siège.

###### Les postes de travail

Postes de travail de type PC — nombre : 850. Les PC actuels disposent du système d'exploitation Windows 8 et utilisent les suites bureautiques : Microsoft Office 2016 et Office 2016 (Wintel), Office 2011 (Mac), Open Office.

Navigateurs : Internet Explorer 7 et 9.

Autres bureautiques : Suites Adobe CS3 Pro, Outils Apple de création édition vidéo.

Périodes d'achats : entre 2006 et 2016. Environ 30% de ces machines ont au moins entre un et deux ans. L'établissement dispose d'imprimantes réseau qui sont utilisées pour les besoins de la bureautique et les requêtes d'impression en quantité des deux sites par l'intermédiaire d'un serveur dédié sous Windows et d'une application propriétaire.

###### Le réseau

Le réseau informatique est structuré autour d'une architecture à trois niveaux cependant faiblement redondants : L'ensemble des plateaux du siège, les services administratifs et techniques sont interconnectés en réseau local Ethernet mixte (liens de terminaison 100 Base TX, backbone 1000 Base TX). Les deux sites du Groupe sont connectés via une solution VPN. Les postes de travail de ces structures devraient bénéficier des mêmes services. L'ensemble du personnel de ces deux structures doit avoir accès aux principales applications, y compris aux espaces de stockage et aux services généraux, de manière fiable et sécurisée.

#### 2. Opportunité du projet et actions attendues

Il a été décidé de refondre l'ensemble du SI et d'en fiabiliser l'organisation lors d'une action unique confiée à un prestataire externe. Bien que sensibilisés aux problèmes de fonctionnement, les équipes informatiques actuelles (à l'exception des chefs de services du siège) sont globalement réticentes à cette intervention, qu'elles considèrent comme une volonté de réduire les coûts en supprimant des postes. En tout état de cause, aucune action de ce type n'est à l'ordre du jour, même si des reclassements/requalifications sont à prévoir à la suite du projet.

##### 2.1 Redondances

Les anciens serveurs locaux sont toujours en activité sur les sites régionaux, et personne ne souhaite courir le risque de les débrancher, car personne ne comprend réellement à quoi ils servent.

##### 2.2 Congestion et latence

Pour permettre le partage de ces données, cette équipe a mis en place un partage « sauvage » depuis le site de Lyon, qui échappe complètement à la gestion centrale parisienne et génère des coûts cachés et des inquiétudes liées à la sécurité. Les utilisateurs ont aussi constaté un temps de latence important entre l'allumage des stations et leur disponibilité pour une utilisation. Il semble qu'un ralentissement soit général au moment de la première connexion, puis ensuite dans le courant de la journée, en fonction des données auxquelles on souhaite avoir accès. À certains moments de la journée, aucun progiciel ne répond plus, à l'exception notable des applications de gestion financière et de la téléphonie.

##### 2.3 Dysfonctionnements

La coexistence de versions différentes des suites bureautiques (MS Office 2016, 2011 et Open Office 3) ne devrait pas poser de problème. Cependant, certains documents anciens créés sous Excel ne fonctionnent plus, ce qui est très gênant pour la gestion financière car il s'agit de modèles complexes de simulation. Par ailleurs, les pertes de fichiers – rarissimes avant 2006 – commencent à se banaliser. Certains fichiers apparaissent dans les partages, mais le système en interdit l'ouverture, d'autres sont annoncés comme verrouillés, d'autres enfin ne sont carrément plus disponibles. Lors du remplacement de certaines machines en 2018, une trentaine environ de collaborateurs ont déclaré ne plus pouvoir utiliser leur application métier et ont exigé le retour à leur ancienne configuration. Les services informatiques ont alors redéployé les anciens postes, et remisé les nouvelles acquisitions, qui ont donc été achetées en pure perte. En point de vue sécurité, l'utilisation des systèmes d'exploitation et des logiciels obsolètes entrainera des grosses failles de sécurité. Par ailleurs, l'absence des mécanismes de sécurité et le non-respect des politiques de sécurité mis en place par la CNIL entrainera aussi des lourdes sanctions financières et réputationnelles.

##### 2.4 Divers

Devant les lenteurs du réseau, certains collaborateurs commencent à se connecter via leur smartphone en 4G, sur des partages temporaires réservés aux liens de secours (par ftp principalement). De sorte que de nombreux fichiers échappent désormais aux sauvegardes car ils sont stockés localement et rarement remis sur les serveurs, ou alors ils sont remis sous un nom différent, leur propriétaire hésitant à effacer les anciennes versions.

#### 3. Besoins et attentes

Face à cette situation, une analyse globale du SI est nécessaire. Au vu du caractère confidentiel que peuvent revêtir certaines informations, il se doit de respecter la législation sur la protection des données et se soumet au secret de fonction, sous réserve des obligations de signalement. Le prestataire retenu devra faire porter son attention sur les points suivants :

- Identifier ce qui est en place et les causes de dysfonctionnements
- Proposer un diagnostic global et des solutions d'amélioration
- Si nécessaire, refondre l'architecture physique et logique de tout ou partie du SI
- Dans la même logique, proposer le remplacement/la mise à jour de tout matériel qui ne serait plus performant dans la nouvelle architecture
- Après avoir mis en place toute l'infrastructure, l'entreprise doit réaliser un audit de sécurité.

L'objectif principal reste la diminution des coûts de fonctionnement et la fiabilisation générale en respect des législations et réglementations en matière de la sécurité des données. Une augmentation de la productivité est aussi requise surtout dans les situations de crise où le groupe doit répondre à la croissance des demandes, la mobilité sur les terrains et la rapidité de déployer de nouveaux sites temporaires ou fixes.

##### 3.1 Actions attendues

Le prestataire devra fournir une description détaillée de son intervention en termes de coûts, de délais et de gains de performances. Le gain de performance est entendu soit comme une augmentation de la productivité, une diminution d'un délai, ou la suppression d'un dysfonctionnement. L'ajout d'une fonctionnalité n'est pas considéré comme un gain de performance, sauf à considérer les tâches que cette nouvelle fonctionnalité permet de supprimer. De même, il devra se plier à un certain formalisme dans la gestion du projet, à savoir :

- L'équipe projet doit se composer de deux sous-équipes :
- Equipe Architecture système
- Equipe Réseau & Sécurité
- Identifier et nommer l'instance de pilotage
- Analyser les principaux risques
- Définir les indicateurs de suivi du projet
- Définir la stratégie d'accompagnement des populations impactées
- Fournir si besoin un plan de formation des utilisateurs
- Veille technologique en matière d'infrastructure et de sécurité

#### 4. Structure des réponses et lotissements

##### 4.1 Généralités

Ci-après désigné Maître d'Ouvrage, le Groupe SOLARIS entend faire appel à un ou plusieurs prestataires professionnels pour l'aider à faire évoluer son système d'informations et à le rendre conforme aux performances attendues dans une structure de cette taille. Idéalement, le Maître d'Ouvrage recherche un seul prestataire, désigné Maître d'OEuvre, mais les réponses à l'appel d'offre peuvent prendre la forme d'un regroupement, à charge pour les candidats de proposer une structure de pilotage intégrée qui identifie clairement les responsabilités et les circuits d'information et de décision en tenant compte de deux équipes métiers comme mentionné au-dessus.

##### 4.2 Tâches et activités du département informatique

###### 4.2.1 Installation locale

- La planification des installations.
- Le branchement des appareils et des périphériques associés.
- La connexion au réseau interne et à l'internet.
- La planification d'un concept de sécurité local.
- La mise en place et le paramétrage des mesures sécuritaires (firewall, filtrage internet…).
- La conception et l'installation d'une configuration modèle (système et logiciels).
- La conception et la mise en place d'une gestion des droits et des accès aux ressources locales.
- La mise en place d'une protection anti-virus.
- La conception et la mise en place d'une procédure de sauvegarde des données locales.
- La production d'une image disque de la configuration modèle.
- Le déploiement de l'image disque sur les ordinateurs locaux.

La vérification et la validation des installations.

###### 4.2.2 Installation en réseau-serveur

- La planification de l'architecture du réseau.
- La planification des services réseaux à mettre en place.
- La planification d'un concept de sécurité global et mutualisé.
- L'installation et la configuration des logiciels serveurs (système, DHCP, DNS…).
- La conception et la mise en place de la structure des données partagées
- La conception et la mise en place d'une gestion des droits et des accès aux ressources partagées.
- L'installation et la configuration des logiciels partagés et des services réseaux additionnels
- (accès distants, messagerie, serveur web…).
- La mise en place et la configuration des connexions réseaux (router, switch, …).
- La mise en place et le paramétrage des mesures sécuritaires (firewall, filtrage internet…).
- La mise en place d'une protection anti-virus.
- La conception et la mise en place d'une procédure de sauvegarde des données partagées.

La conception et la mise en place d'une solution de restauration des configurations serveur. La vérification et la validation des fonctionnalités réseau.

###### 4.2.3 Inventaire et documentation

Le RI tient à jour un inventaire (matériel et logiciel) des acquisitions de l'établissement. Il gère la documentation technique y relatif et les informations utiles au bon fonctionnement. Il classe les coupons de garanties, certificats de licences, contrats de fournisseur d'accès, contrats d'entretien. Il fixe et coordonne, en accord avec la direction, les règles et les modalités d'usages des moyens informatique, ainsi que l'utilisation d'internet (charte d'usage). Il planifie et organise les sauvegardes des données, des logiciels et des configurations modèles. Il établit et met en place les procédures d'annonce de dysfonctionnement, les demandes d'assistance technique et les désidératas. Il prépare le courrier en rapport avec l'informatique. Il répond aux enquêtes et demandes des autorités cantonales.

###### 4.2.4 Administration

Le RI tient à jour un inventaire (matériel et logiciel) des acquisitions de l'établissement. Il gère la documentation technique y relatif et les informations utiles au bon fonctionnement des différents services informatiques. Il classe les coupons de garanties, certificats de licences, contrats de fournisseur d'accès, contrats d'entretien. Il fixe et coordonne, en accord avec la direction, les règles et les modalités d'usages des moyens informatique, ainsi que l'utilisation d'internet (charte d'usage). Il planifie et organise les sauvegardes des données, des logiciels et des configurations modèles. Il établit et met en place les procédures d'annonce de dysfonctionnement, les demandes d'assistance technique et les désidératas. Il prépare le courrier en rapport avec l'informatique. Il répond aux enquêtes et demandes des autorités cantonales.

###### 4.2.5 Maintenance préventive

La planification de la maintenance préventive. L'exécution des travaux d'entretien simple (réglage du matériel, des configurations, nettoyage du cache, gestion des données et des quotas disques…) L'administration du matériel consommable. La mise à jour des logiciels et des correctifs (antivirus, système). L'audit du réseau (charges, connexions, accès et sécurité). La mise à jour des comptes utilisateurs et de la structure des données. La disponibilité et l'intégrité des sauvegardes utiles et nécessaires à la restauration du système informatique. Le contrôle des protections sécuritaires (antivirus, firewall, filtres…). L'utilisation adéquate de l'infrastructure informatique (dans le respect de la charte).

###### 4.2.6 Maintenance corrective

Le remplacement de périphériques externes défectueux (câbles, écrans, souris, clavier…). Le remplacement des cartouches d'imprimantes. Les réparations de petits problèmes de fonctionnements (réglages des paramètres et configurations, bourrage de papier,….) L'installation d'extensions (mémoire RAM, cartes d'extension…). Le remplacement de pièces internes (pile, disque dur, lecteur de données…). Le renouvellement d'un équipement défectueux. L'administration et la gestion des comptes utilisateurs La restauration des données corrompues et des configurations modèles. La correction des paramètres sécuritaires (stratégies d'accès, firewall, filtres...). Le signalement d'infraction à la charte d'usage.

###### 4.2.7 Assistance

**A. Pannes fonctionnelles**

Le RI apporte assistance aux utilisateurs lors de pannes fonctionnelles en rapport avec les moyens informatiques. Il centralise les annonces de pannes. Il les hiérarchise en fonction du degré d'urgence. Il les attribue en fonction des champs de compétence prédéfinis. Il assure le suivi de l'intervention et la réponse à l'utilisateur.

**B. Modification de l'environnement informatique**

Le RI répond aux demandes de modifications de l'environnement informatique. Il analyse la demande en termes de faisabilité. Il planifie et attribue l'intervention en fonction des champs de compétence prédéfinis. Il valide les modifications et informe les utilisateurs concernés.

###### 4.2.8 Formation continue

Le RI entreprend les formations nécessaires à l'accomplissement de sa tâche. Il échange et collabore avec d'autres RI, afin de bénéficier de véritables synergies. Il se tient informé des nouvelles évolutions technologiques (matériel et logiciel) qui touchent son domaine d'activité.

##### 4.3 Lots principaux

Le marché se décompose en plusieurs lots distincts dotés d'une numérotation différenciée : En lettres (Lots A à F) les prestations principales destinées à être assumées en totalité par le même prestataire (dénommé prestataire principal et Maître d'Œuvre) :

- Lot A : Architecture réseau (Switches, routeurs, DMZ, accès distants, …) et services
- DHCP/DNS
- Lot B : Déploiement des postes clients : client léger, client lourd
- Lot C : Migration des logiciels de bureautique vers office 365
- Lot D : Solution anti-virus Centralisée
- Lot E : Système de prévention d'intrusion
- Lot F : Audit de sécurité
- Lot G : PRA / PCA
- Lot H : Monitoring et ticketing
- Lot I : Gestion de parc d'Informatique et Contrat de maintenance

Lot J : Déploiements et mises à jour (OS et applications)

##### 4.4 Lots supplémentaires

En chiffres (Lots 1 à 6), les prestations supplémentaires, dont un seul doit être obligatoirement étudié et approfondi par le prestataire candidat, les autres pouvant être ou pas confiées à des prestataires différents avec lesquels une coordination sera nécessaire en amont et en aval de chaque intervention. Cette coordination devra être documentée dans la réponse.

- Lot 1 : Stockage et sauvegarde
- Lot 2 : Annuaire LDAP
- Lot 3 : Virtualisation
- Lot 4 : Messagerie
- Lot 5 : Bases de données (Applications Métiers / Outils de travail collaboratif)
- Lot 6 : VOIP

##### 4.5 Déploiements — obligation de moyens

Il est rappelé que les titulaires sont tenus par les termes du mémoire technique qu'ils auront fourni au titre de l'offre et précisant : Les moyens dont ils disposent pour garantir le respect des délais et du planning d'intervention. Les moyens opérationnels d'intervention dont ils disposent pour minimiser l'impact de l'évolution du SI sur l'activité du Groupe SOLARIS, étant entendus que celle-ci peut subir une gêne temporaire dont la durée sera définie contractuellement, mais ni arrêt total d'un service, ni incapacité partielle durable de l'ensemble des services. Les délais moyens garantis d'approvisionnement auprès des fournisseurs de matériels, de logiciels et des éventuels services d'accès aux flux de communication.

#### 5. Examen de l'infrastructure informatique du point de vue cybersécurité

- . Examiner / mettre à jour les politiques, procédures et directives de sécurité de l'information.
- . Examen de l'architecture de sécurité et les technologies de sécurité actuelles de l'organisation.
- . Revoir le processus d'évaluation de la vulnérabilité [VA] et des tests de pénétration [PT] pour les serveurs et les périphériques réseau / de sécurité, les tests de sécurité des applications.
- . Examiner les documents de configuration en adoptant les meilleures pratiques pour les serveurs OS, les applications Web, les bases de données, les dispositifs de sécurité, les périphériques réseau, les ordinateurs de bureau, les ordinateurs portables, les appareils mobiles, etc.
- . Examiner la sécurité du réseau, y compris les diverses technologies sans fil, contrôle d'accès, etc.
- . Examiner la topologie réseau / architecture de sécurité réseau existante et déploiement des contrôles de sécurité au sein de l'organisation tels que les pare-feu, IDS / IPS, segmentation du réseau, Passerelle Web, passerelle de messagerie, proxy, DLP, gestion des correctifs, AV, SIEM, etc. Pare-feu Audit de base des règles / ACL / NAT
- IPS / IDS - Évaluation de la signature disponible. Passez en revue la protection contre les dernières vulnérabilités et les attaques mixtes. Examen de la détection des menaces Passerelles Web Accès et examen des politiques. Examen du filtrage des URL et du contenu Passerelles de messagerie - Examen des politiques concernant le spam, le contenu et les logiciels malveillants Examen de la détection des menaces Proxy - Examiner les ACL / politiques DLP - Examen de la classification des données non structurées. Examiner les politiques (données au repos, en mouvement et au point final) Examiner l'état de santé des systèmes d'extrémité et des serveurs Examen de l'état du déploiement AV- Examen de la détection de virus, par emplacement, par menace. Examen de l'état du déploiement SIEM Examen des alertes / règles (règles de corrélation activées) .Portée et architecture .Processus de gestion des incidents Identifier les faiblesses architecturales du réseau et de la conception en termes de sécurité, de performances, d'évolutivité, etc. Examiner la réponse aux incidents liés à la cybersécurité. Examiner et préparer les métriques cybersécurité ainsi que les repères .Fournir des recommandations pour l'efficacité des contrôles de sécurité. .Examiner les vulnérabilités et les menaces en temps réel, y compris les services AntiPhishing, Anti-Trojan et Anti-Malware, Zero Day

**Livrables :**

Recommander et intégrer des modifications aux politiques et procédures de sécurité des informations existantes (si nécessaire). Préparer de nouvelles procédures et directives selon les lacunes identifiées tout en évaluer l'infrastructure informatique (si nécessaire).

Rapport détaillé avec recommandations et plan d'action pour le service informatique pour le mécanisme de coordination et de rapport (tableau de bord, etc.)

#### 6. Préparation de la cybersecurity framework

- Préparation de la politique et des procédures de cybersécurité
- Préparation du plan de gestion de la cyber-crise dans le cadre de la politique de cybersécurité

**Livrables :**

- Politique et procédures de cybersécurité
- Plan de gestion de la cyber-crise
- Changements dans les politiques / procédures existantes.

#### 7. Mise en place du SOC

- Mise en place et l'intégration du SOC

**Livrables :**

- Architecture du SOC : schéma représentant l'architecture globale et les protocoles utilisés
- Sécurité de l'infrastructure.
- Planning préliminaire de réalisation : définir un planning de réalisation afin d'avoir une vue d'ensemble et savoir ainsi quand tel ou tel système sera déployé
- Plan de test global : définir un plan de test qui permettra de tester l'ensemble de l'architecture et des intégrations réalisées lors de cette activité

Plan de formation Contrat de support Démonstration sur une plate-forme de test.

## Annexe B : Maquette Packet Tracer, topologie, adressage, tests, construction et configuration des postes

### Topologie et câblage

Version allégée (20 équipements au lieu de 28) : mêmes compétences démontrées (VLAN, HSRP, ACL, NAT,
VPN, DHCP, sécurité des ports), avec un seul switch d'accès et un seul serveur par site, moins
d'appareils terminaux redondants. Voir les simplifications de la maquette.

#### 1. Inventaire des équipements

##### Site Paris (siège)

| Nom | Modèle Packet Tracer | Rôle |
|---|---|---|
| RTR-PARIS | Router 2911 | Routeur de bordure (Internet + tunnel GRE) |
| FW-PARIS | ASA 5505 | Pare-feu périmétrique (NAT, ACL) |
| CORE-PARIS-SW1 | Multilayer Switch 3560-24PS | Cœur N3, HSRP actif |
| CORE-PARIS-SW2 | Multilayer Switch 3560-24PS | Cœur N3, HSRP secours |
| ACC-PARIS-SW | Switch 2960-24TT | Accès unique (postes, métier, Wi-Fi, VOIP) |
| AP-PARIS | AccessPoint-PT | Borne Wi-Fi (VLAN invités) |
| SRV-PARIS | Server-PT | DHCP + DNS + fichiers (HTTP/FTP), un seul serveur |
| PC-BUR-PARIS-1 | PC-PT | Poste bureautique (VLAN 10) |
| PC-METIER-PARIS-1 | PC-PT | Poste application SolarisAid (VLAN 20) |
| LAPTOP-WIFI-PARIS-1 | Laptop-PT | Poste invité (VLAN 40) : **branché en filaire**, cf. note ci-dessous |
| IPPHONE-PARIS-1 | IP Phone-PT | Téléphonie (VLAN 50, voix) |

##### Site Lyon (secondaire)

| Nom | Modèle Packet Tracer | Rôle |
|---|---|---|
| RTR-LYON | Router 2911 | Routeur de bordure |
| FW-LYON | ASA 5505 | Pare-feu périmétrique |
| CORE-LYON-SW | Multilayer Switch 3560-24PS | Cœur + distribution + passerelle (pas d'HSRP) |
| ACC-LYON-SW | Switch 2960-24TT | Accès |
| SRV-LYON | Server-PT | DHCP + DNS |
| PC-BUR-LYON-1 | PC-PT | Poste bureautique |
| PC-METIER-LYON-1 | PC-PT | Poste SolarisAid |

##### Internet simulé

| Nom | Modèle Packet Tracer | Rôle |
|---|---|---|
| ISP-RTR | Router 2911 | Représente le fournisseur d'accès Internet |
| SRV-INTERNET-TEST | Server-PT | Cible de test (ping, DNS, HTTP) « côté Internet » |

**Note, LAPTOP-WIFI-PARIS-1 en filaire :** le module Wi-Fi (WPC300N) s'est révélé incompatible avec
le modèle Laptop-PT dans certaines versions de Packet Tracer ("Module Not Compatible"). Le laptop est
donc connecté par câble, sur un port d'accès VLAN 40 dédié de ACC-PARIS-SW, la compétence démontrée
(isolement du VLAN invités) reste strictement identique, seul le support physique change.

**Total : 20 équipements** (contre 28 dans la version initiale, Wi-Fi et téléphonie ne sont démontrés
qu'à Paris, un site suffit à prouver la compétence ; un seul serveur et un seul switch d'accès par site).

#### 2. Ce qui change par rapport à la version initiale

| Suppression | Remplacé par |
|---|---|
| DIST-PARIS-SW | Les deux cœurs se connectent **directement** à ACC-PARIS-SW (2 liens redondants) |
| ACC-PARIS-SW2 | Fusionné dans **ACC-PARIS-SW**, qui porte tous les VLAN clients |
| SRV-FICHIERS-PARIS | Fusionné dans **SRV-PARIS** (un serveur Packet Tracer peut cumuler DHCP, DNS, HTTP, FTP) |
| PC-BUR-PARIS-2 | Un seul poste bureautique suffit à prouver le VLAN 10 |
| PRINT-PARIS-1 | Aucune compétence réseau notée n'en dépend |
| AP-LYON, LAPTOP-WIFI-LYON-1, IPPHONE-LYON-1 | Wi-Fi et VOIP déjà démontrés à Paris |

#### 3. Plan de câblage

| Périphérique A | Interface A | Câble | Périphérique B | Interface B |
|---|---|---|---|---|
| RTR-PARIS | GigabitEthernet0/0 | Automatique | ISP-RTR | GigabitEthernet0/0 |
| RTR-LYON | GigabitEthernet0/0 | Automatique | ISP-RTR | GigabitEthernet0/1 |
| ISP-RTR | GigabitEthernet0/2 | Automatique | SRV-INTERNET-TEST | FastEthernet0 |
| RTR-PARIS | GigabitEthernet0/1 | Automatique | FW-PARIS | Ethernet0/0 (outside) |
| FW-PARIS | Ethernet0/1 (inside) | Automatique | CORE-PARIS-SW1 | FastEthernet0/1 |
| FW-PARIS | Ethernet0/2 (inside) | Automatique | CORE-PARIS-SW2 | FastEthernet0/1 |
| RTR-LYON | GigabitEthernet0/1 | Automatique | FW-LYON | Ethernet0/0 (outside) |
| FW-LYON | Ethernet0/1 (inside) | Automatique | CORE-LYON-SW | FastEthernet0/1 |
| CORE-PARIS-SW1 | FastEthernet0/2 | Automatique | CORE-PARIS-SW2 | FastEthernet0/2 |
| CORE-PARIS-SW1 | FastEthernet0/3 | Automatique | SRV-PARIS | FastEthernet0 |
| CORE-PARIS-SW1 | FastEthernet0/4 | Automatique | ACC-PARIS-SW | FastEthernet0/1 |
| CORE-PARIS-SW2 | FastEthernet0/3 | Automatique | ACC-PARIS-SW | FastEthernet0/2 |
| ACC-PARIS-SW | FastEthernet0/3 | Automatique | PC-BUR-PARIS-1 | FastEthernet0 |
| ACC-PARIS-SW | FastEthernet0/4 | Automatique | PC-METIER-PARIS-1 | FastEthernet0 |
| ACC-PARIS-SW | FastEthernet0/5 | Automatique | AP-PARIS | Port0 |
| ACC-PARIS-SW | FastEthernet0/6 | Automatique | LAPTOP-WIFI-PARIS-1 | FastEthernet0 |
| ACC-PARIS-SW | FastEthernet0/7 | Automatique | IPPHONE-PARIS-1 | Port Switch |
| CORE-LYON-SW | FastEthernet0/2 | Automatique | SRV-LYON | FastEthernet0 |
| CORE-LYON-SW | FastEthernet0/3 | Automatique | ACC-LYON-SW | FastEthernet0/1 |
| ACC-LYON-SW | FastEthernet0/2 | Automatique | PC-BUR-LYON-1 | FastEthernet0 |
| ACC-LYON-SW | FastEthernet0/3 | Automatique | PC-METIER-LYON-1 | FastEthernet0 |

#### 4. Schéma logique

![Vue logique de la maquette Packet Tracer : adressage, redondance et liaisons](docs/figures/maquette-logique.png)

### Plan d'adressage

Le plan VLAN et VLSM reprend exactement celui du dossier,
pour démontrer la cohérence entre la conception et la maquette. Seules les adresses des liaisons
routeur/pare-feu/WAN (non présentes dans le dossier, propres à la construction Packet Tracer) sont
ajoutées ici.

#### Site Paris

| VLAN | Usage | Réseau | Masque | Passerelle (HSRP, virtuelle) | CORE-PARIS-SW1 (physique) | CORE-PARIS-SW2 (physique) |
|---|---|---|---|---|---|---|
| 10 | Bureautique | 10.10.0.0/22 | 255.255.252.0 | 10.10.0.1 | 10.10.0.2 | 10.10.0.3 |
| 20 | Métier (SolarisAid) | 10.10.4.0/26 | 255.255.255.192 | 10.10.4.1 | 10.10.4.2 | 10.10.4.3 |
| 30 | Serveurs | 10.10.4.64/27 | 255.255.255.224 | 10.10.4.65 | 10.10.4.66 | 10.10.4.67 |
| 40 | Wi-Fi invités | 10.10.8.0/24 | 255.255.255.0 | 10.10.8.1 | 10.10.8.2 | 10.10.8.3 |
| 50 | VOIP | 10.10.10.0/23 | 255.255.254.0 | 10.10.10.1 | 10.10.10.2 | 10.10.10.3 |
| 99 | Management | 10.10.12.0/26 | 255.255.255.192 | 10.10.12.1 | 10.10.12.2 | 10.10.12.3 |
| 999 | Native (inutilisé, durcissement) | — | — | — | — | — |

**Adresses des hôtes Paris :**

| Hôte | VLAN | Adresse IP | Passerelle |
|---|---|---|---|
| PC-BUR-PARIS-1 | 10 | DHCP (plage 10.10.0.10–200) | 10.10.0.1 |
| PC-METIER-PARIS-1 | 20 | 10.10.4.10/26 | 10.10.4.1 |
| SRV-PARIS (DHCP+DNS+fichiers) | 30 | 10.10.4.70/27 (statique) | 10.10.4.65 |
| LAPTOP-WIFI-PARIS-1 | 40 | DHCP (plage 10.10.8.10–200) | 10.10.8.1 |
| IPPHONE-PARIS-1 | 50 | DHCP (plage 10.10.10.10–200) | 10.10.10.1 |

#### Liaisons routées Paris (hors dossier, propres à la maquette)

| Liaison | Réseau /30 | Extrémité A | Extrémité B |
|---|---|---|---|
| RTR-PARIS ↔ ISP-RTR | 203.0.113.0/30 | RTR-PARIS Gi0/0 = .2 | ISP-RTR Gi0/0 = .1 |
| RTR-PARIS ↔ FW-PARIS | 10.10.254.0/30 | RTR-PARIS Gi0/1 = .1 | FW-PARIS Eth0/0 (outside) = .2 |
| FW-PARIS ↔ CORE-PARIS-SW1/SW2 (VLAN 100, transit partagé) | 10.10.254.8/29 | FW-PARIS Eth0/1+0/2 (inside) = .9 | CORE-PARIS-SW1 = .10 · CORE-PARIS-SW2 = .11 · adresse virtuelle HSRP = .12 |
| CORE-PARIS-SW1 ↔ ACC-PARIS-SW | trunk VLAN 10,20,40,50,99 | Fa0/1 | Fa0/1 |
| CORE-PARIS-SW2 ↔ ACC-PARIS-SW | trunk VLAN 10,20,40,50,99 | Fa0/1 | Fa0/2 |
| Tunnel GRE Paris (Tunnel0) | 172.16.0.0/30 | RTR-PARIS = .1 | (RTR-LYON = .2) |

#### Site Lyon

| VLAN | Usage | Réseau | Masque | Passerelle (CORE-LYON-SW) |
|---|---|---|---|---|
| 10 | Bureautique | 10.20.0.0/24 | 255.255.255.0 | 10.20.0.1 |
| 20 | Métier (SolarisAid) | 10.20.1.0/27 | 255.255.255.224 | 10.20.1.1 |
| 30 | Serveurs | 10.20.1.32/28 | 255.255.255.240 | 10.20.1.33 |
| 40 | Wi-Fi invités | 10.20.2.0/25 | 255.255.255.128 | 10.20.2.1 |
| 50 | VOIP | 10.20.2.128/25 | 255.255.255.128 | 10.20.2.129 |
| 99 | Management | 10.20.3.0/27 | 255.255.255.224 | 10.20.3.1 |

**Adresses des hôtes Lyon :**

| Hôte | VLAN | Adresse IP | Passerelle |
|---|---|---|---|
| PC-BUR-LYON-1 | 10 | DHCP (plage 10.20.0.10–200) | 10.20.0.1 |
| PC-METIER-LYON-1 | 20 | 10.20.1.10/27 | 10.20.1.1 |
| SRV-LYON (DHCP+DNS) | 30 | 10.20.1.40/28 (statique) | 10.20.1.33 |

#### Liaisons routées Lyon

| Liaison | Réseau /30 | Extrémité A | Extrémité B |
|---|---|---|---|
| RTR-LYON ↔ ISP-RTR | 203.0.113.4/30 | RTR-LYON Gi0/0 = .6 | ISP-RTR Gi0/1 = .5 |
| RTR-LYON ↔ FW-LYON | 10.20.254.0/30 | RTR-LYON Gi0/1 = .1 | FW-LYON Eth0/0 (outside) = .2 |
| FW-LYON ↔ CORE-LYON-SW | 10.20.254.4/30 | FW-LYON Eth0/1 (inside) = .5 | CORE-LYON-SW Gi0/1 = .6 |
| Tunnel GRE Lyon (Tunnel0) | 172.16.0.0/30 | RTR-LYON = .2 | (RTR-PARIS = .1) |

#### Internet simulé

| Liaison | Réseau /30 | Extrémité A | Extrémité B |
|---|---|---|---|
| ISP-RTR ↔ SRV-INTERNET-TEST | 203.0.113.8/30 | ISP-RTR Gi0/2 = .9 | SRV-INTERNET-TEST = .10 |

#### Logique de routage (résumé)

- **RTR-PARIS / RTR-LYON** : route par défaut vers `ISP-RTR` (Internet) + route statique spécifique vers
  le réseau distant (10.20.0.0/16 ou 10.10.0.0/16) via le Tunnel0.
- **FW-PARIS / FW-LYON** : route par défaut vers le routeur de site (`outside`) ; exemption de NAT
  (Network Address Translation) pour le trafic à destination du site distant (trafic inter-site jamais
  traduit, uniquement le trafic réellement destiné à Internet).
- **CORE-PARIS-SW1/2 / CORE-LYON-SW** : route par défaut vers le pare-feu (`inside`).

Cette logique est détaillée avec la syntaxe exacte dans les fichiers de configs/.

### Plan de test

Cohérent avec le cahier de tests du dossier, adapté à ce qui
est concrètement observable dans la maquette Packet Tracer.

#### Tests fonctionnels de base

| # | Test | Méthode | Résultat attendu |
|---|---|---|---|
| PT01 | Connectivité locale | `ping 10.10.0.1` depuis PC-BUR-PARIS-1 | Réponse OK (passerelle HSRP) |
| PT02 | Attribution DHCP | `ipconfig` sur PC-BUR-PARIS-1 | IP dans `10.10.0.0/22`, passerelle `10.10.0.1` |
| PT03 | Inter-VLAN autorisé | `ping` de PC-METIER-PARIS-1 vers SRV-PARIS (10.10.4.70) | Réponse OK |
| PT04 | Isolation VLAN invités | `ping 10.10.0.10` depuis LAPTOP-WIFI-PARIS-1 | **Échoue** (bloqué par `ACL-INVITES`) |
| PT05 | Accès Internet des invités | `ping 203.0.113.10` (SRV-INTERNET-TEST) depuis LAPTOP-WIFI-PARIS-1 | Réponse OK (l'ACL bloque le LAN interne, pas Internet) |
| PT06 | NAT sortant | `ping 203.0.113.10` depuis PC-METIER-PARIS-1, puis `show ip nat translations` sur RTR-PARIS | Une entrée de traduction apparaît |
| PT07 | Connectivité inter-site | `ping` de PC-BUR-PARIS-1 vers PC-BUR-LYON-1 | Réponse OK, via le tunnel GRE |
| PT08 | Exemption de NAT inter-site | `show ip nat translations` sur RTR-PARIS après PT07 | **Aucune** entrée pour la destination 10.20.x.x |
| PT09 | Téléphonie | Sur IPPHONE-PARIS-1, vérifier l'obtention d'une IP dans `10.10.10.0/23` | Voice VLAN fonctionnel |
| PT10 | Filtrage du pare-feu | Depuis RTR-PARIS (zone *outside*), `ping 10.10.254.2` (interface outside de l'ASA) puis `ping 10.10.0.11` (PC-BUR-PARIS-1) | Les deux **échouent** : l'ASA reste muet côté Internet et l'ACL `OUTSIDE-IN` n'admet en entrée que le LAN de Lyon : alors que la route existe (`10.10.0.0/16 via 10.10.254.2`, utilisée avec succès par PT07) |

#### Tests de résilience

##### PT11 : Bascule HSRP (Hot Standby Router Protocol)

1. Lancer un `ping -t 10.10.0.1` en continu depuis PC-BUR-PARIS-1 (onglet Desktop → Command Prompt).
2. Sur CORE-PARIS-SW1, exécuter `show standby brief` pour confirmer qu'il est Active.
3. Mettre CORE-PARIS-SW1 hors service : le 3560 de Packet Tracer n'a pas d'interrupteur, on coupe donc
   tous ses ports (`interface range FastEthernet0/1 - 24 , GigabitEthernet0/1 - 2` puis `shutdown`),
   ce qui équivaut, vu du réseau, à une perte totale de l'équipement.
4. Observer le ping : quelques paquets perdus puis reprise automatique, CORE-PARIS-SW2 devient actif.
5. Vérifier avec `show standby brief` sur CORE-PARIS-SW2 qu'il est passé à l'état Active.

**Résultat attendu :** interruption de quelques secondes maximum, aucune reconfiguration manuelle
nécessaire, démontre la suppression du point de défaillance unique identifié en audit (constat R1).

##### PT12 : Redondance de l'uplink cœur → pare-feu

1. Avec CORE-PARIS-SW1 toujours éteint (suite du test précédent), tenter `ping 203.0.113.10` depuis
   PC-METIER-PARIS-1.
2. **Résultat attendu :** la réponse fonctionne toujours, le trafic emprunte désormais CORE-PARIS-SW2,
   raccordé indépendamment au pare-feu via le VLAN de transit 100 (cf. README).
3. Rallumer CORE-PARIS-SW1 et vérifier, avec `show standby brief`, qu'il reprend le rôle actif après
   convergence (préemption activée).

##### PT13 : Panne du lien inter-site

1. Débrancher (ou désactiver l'interface Tunnel0/l'interface physique sous-jacente) le lien entre
   RTR-PARIS et ISP-RTR.
2. Tenter `ping` de PC-BUR-PARIS-1 vers PC-BUR-LYON-1.
3. **Résultat attendu :** échec, confirme que la redondance inter-site réelle nécessiterait un second
   tunnel sur un second lien FAI, comme documenté dans le
   Lot A du dossier (simplification de la
   maquette, cf. README).

#### Vérifications complémentaires (commandes `show`)

| Commande | Où | Ce qu'elle prouve |
|---|---|---|
| `show vlan brief` | Tous les switches | VLAN correctement créés et ports assignés |
| `show ip interface brief` | Cœurs, routeurs | Toutes les interfaces `up/up` |
| `show standby brief` | CORE-PARIS-SW1/SW2 | État HSRP (Active/Standby, priorités) |
| `show ip route` | RTR-PARIS, RTR-LYON, cœurs | Présence des routes par défaut et de la route inter-site |
| `show ip nat translations` / `show ip nat statistics` | RTR-PARIS, RTR-LYON | NAT actif uniquement pour le trafic Internet |
| `show interfaces trunk` | Tous les switches | VLAN autorisés cohérents avec le plan |
| `show port-security` | Switches d'accès | Nombre d'adresses MAC autorisées par port |

### Guide de construction pas-à-pas

#### 1. Placer les équipements

Dans Packet Tracer, les catégories d'équipements se trouvent dans la barre en bas à gauche :

1. **Routeurs** (icône routeur) → glisser 3× Router 2911 : `ISP-RTR`, `RTR-PARIS`, `RTR-LYON`.
2. **Pare-feu / sécurité** → glisser 2× ASA 5505 : `FW-PARIS`, `FW-LYON`.
3. **Switches** → glisser :
   - 3× Multilayer Switch 3560-24PS : `CORE-PARIS-SW1`, `CORE-PARIS-SW2`, `CORE-LYON-SW`
   - 2× Switch 2960-24TT : `ACC-PARIS-SW`, `ACC-LYON-SW`
4. **Sans fil** → glisser 1× AccessPoint-PT : `AP-PARIS` (le Wi-Fi n'est démontré qu'à Paris).
5. **Fin de chaîne (End Devices)** → glisser les 2 serveurs (Server-PT), les 4 PC (PC-PT), 1
   **Laptop-PT** et 1 IP Phone, cf. inventaire complet
   (20 équipements au total).

Renommez chaque appareil (clic sur son nom sous l'icône) exactement comme dans l'inventaire : les noms
sont repris tels quels dans les fichiers de configuration.

#### 2. Câbler

Suivez le plan de câblage dans l'ordre indiqué, en
utilisant le câble « Automatique » (l'icône éclair dans la palette de câbles) : Packet Tracer choisit
alors automatiquement croisé/droit selon les deux extrémités.

Pour le laptop : reliez-le en filaire à `ACC-PARIS-SW` (FastEthernet0/7) comme n'importe quel PC,
le module Wi-Fi (WPC300N) s'est révélé incompatible avec ce modèle dans certaines versions de Packet
Tracer ("Module Not Compatible"), voir la note dans 01. La compétence
démontrée (isolement du VLAN invités) est identique.

#### 3. Configurer, dans cet ordre

L'ordre compte : chaque étape dépend de la précédente pour être testable.

1. **ISP-RTR** (copier `configs/ISP-RTR.txt` dans sa console).
2. **RTR-PARIS** puis RTR-LYON (`RTR-PARIS.txt`, `RTR-LYON.txt`),
   testez `ping 203.0.113.1` depuis chaque routeur avant de continuer.
3. **FW-PARIS** puis FW-LYON (`FW-PARIS.txt`, `FW-LYON.txt`).
4. **CORE-PARIS-SW1**, CORE-PARIS-SW2, CORE-LYON-SW (cœurs en premier, avant l'accès,
   car ce sont eux qui portent les VLAN et le routage inter-VLAN).
5. **ACC-PARIS-SW**, puis ACC-LYON-SW.
6. Configurez les serveurs (cf. 04), puis les PC en IP
   statique, puis laissez le PC/laptop/téléphone en DHCP démarrer normalement.
7. Configurez la borne Wi-Fi (`AP-PARIS`) pour le SSID du VLAN invités, elle reste en place dans la
   maquette même si le laptop de test, lui, y est relié en filaire (cf. note ci-dessus).

#### 4. Copier-coller une configuration dans Packet Tracer

1. Cliquer sur l'équipement → onglet CLI.
2. Appuyer sur Entrée pour obtenir l'invite, taper `enable` si l'appareil vient d'être allumé.
3. Coller le contenu du fichier `.txt` correspondant (clic droit → Coller, ou `Ctrl+Maj+V` selon l'OS).
4. Vérifier qu'aucune ligne n'affiche `% Invalid input`, si c'est le cas, il manque probablement un
   `exit` avant la ligne suivante (mode de configuration mal refermé).

#### 5. Sauvegarder

Une fois l'ensemble opérationnel, enregistrez le projet (`Fichier → Enregistrer sous`) au format
`.pkt`, par exemple `Solaris-MOMTECH-Maquette.pkt`, et passez au plan de test.

### Configuration des serveurs, postes et équipements terminaux

Contrairement aux routeurs/commutateurs/pare-feu, les serveurs, PC et bornes Wi-Fi de Packet Tracer se
configurent principalement via leur onglet graphique (Desktop / Config / Services), pas en CLI.

#### SRV-PARIS (DHCP + DNS + fichiers, un seul serveur)

**Onglet Desktop → IP Configuration** (adressage statique) :
- IP : `10.10.4.70`, Masque : `255.255.255.224`, Passerelle : `10.10.4.65`, DNS : `10.10.4.70` (lui-même)

**Onglet Services → DHCP** (activer, puis créer un pool par VLAN client) :

| Pool | Passerelle par défaut | DNS | Adresse de départ | Masque | Max. utilisateurs |
|---|---|---|---|---|---|
| BUREAUTIQUE | 10.10.0.1 | 10.10.4.70 | 10.10.0.10 | 255.255.252.0 | 500 |
| WIFI-INVITES | 10.10.8.1 | 10.10.4.70 | 10.10.8.10 | 255.255.255.0 | 190 |
| VOIP | 10.10.10.1 | 10.10.4.70 | 10.10.10.10 | 255.255.254.0 | 190 |

**Onglet Services → DNS** (activer, ajouter un enregistrement de type A) :

| Nom | Adresse IP |
|---|---|
| solarisaid.solaris.internal | 10.10.4.10 |

**Onglet Services → HTTP** : activé (page d'accueil éditable, ex. « Portail intranet Solaris »).
**Onglet Services → FTP** : activé, créer un utilisateur (ex. `momtech` / `Cisco123!`) avec droits
lecture/écriture, pour démontrer un partage de fichiers accessible depuis les postes.

#### SRV-LYON (DHCP + DNS)

**IP Configuration** : IP `10.20.1.40` / masque `255.255.255.240` / passerelle `10.20.1.33` / DNS `10.20.1.40`.

**Services → DHCP** :

| Pool | Passerelle par défaut | DNS | Adresse de départ | Masque |
|---|---|---|---|---|
| BUREAUTIQUE-LYON | 10.20.0.1 | 10.20.1.40 | 10.20.0.10 | 255.255.255.0 |

#### SRV-INTERNET-TEST

**IP Configuration** : IP `203.0.113.10` / masque `255.255.255.252` / passerelle `203.0.113.9`.
**Services → HTTP** : activé (page « Vous avez atteint Internet »), sert de cible de test pour vérifier
que le NAT (Network Address Translation) fonctionne depuis les deux sites.

#### Postes et périphériques

| Équipement | Configuration |
|---|---|
| PC-BUR-PARIS-1 | DHCP (automatique, VLAN 10) |
| PC-METIER-PARIS-1 | IP statique `10.10.4.10` / `255.255.255.192` / passerelle `10.10.4.1` / DNS `10.10.4.70` |
| LAPTOP-WIFI-PARIS-1 | **Filaire** (module Wi-Fi incompatible dans PT, cf. 01) : DHCP, VLAN 40 (invités), branché sur ACC-PARIS-SW Fa0/6 |
| IPPHONE-PARIS-1 | DHCP automatique via VLAN voix (aucune configuration manuelle) |
| PC-BUR-LYON-1 | DHCP (VLAN 10) |
| PC-METIER-LYON-1 | IP statique `10.20.1.10` / `255.255.255.224` / passerelle `10.20.1.1` / DNS `10.20.1.40` |

#### Borne Wi-Fi (AP-PARIS)

Sur `AP-PARIS`, onglet Config → Port1 (Wireless) :
- SSID : `SOLARIS-GUEST-PARIS`
- Authentification : WPA2-PSK, phrase de passe `SolGuest2026!`
- Canal : laisser par défaut

Cette borne ne fait que ponter le VLAN invités (40) déjà défini sur son port filaire d'accès, aucune
configuration réseau supplémentaire n'est nécessaire côté commutateur. Le Wi-Fi et la téléphonie IP ne
sont démontrés qu'à Paris : la compétence est la même à Lyon, il suffirait d'y répéter exactement ce
montage (cf. simplifications de la maquette).

## Annexe C : Procédure de configuration du commutateur de cœur

### Procédure de configuration du commutateur cœur N3 (Cisco Catalyst 9300 : site de Paris)

#### 1. Contexte et objectifs

Cette procédure détaille la configuration complète du cœur de réseau N3 du siège de Paris,
constitué de deux commutateurs Cisco Catalyst 9300 montés en stack (StackWise), formant un
plan de commutation et de gestion unique, condition de suppression du point de défaillance unique
identifié lors de l'audit (constat R1, cf. audit réseau).

Elle couvre : la mise en stack, la configuration de base, la création des VLAN et des interfaces
virtuelles (SVI) selon le plan d'adressage VLSM, le
relais DHCP, la sécurisation des accès et la supervision. La même méthode est répliquée à l'identique
sur le cœur de réseau du site de Lyon, avec le plan d'adressage propre à ce site.

#### 2. Prérequis

- 2 commutateurs Cisco Catalyst 9300, firmware IOS-XE 17.x, licences DNA Advantage.
- 1 câble de stack StackWise entre les deux commutateurs.
- Accès console (câble console RJ45/USB) pour la configuration initiale.
- Plan d'adressage VLSM du site de Paris (cf. architecture réseau cible).
- Serveurs DHCP/DNS déjà positionnés dans le VLAN 30 (cf. prérequis d'installation).

#### 3. Étape 1 : Mise en stack des deux commutateurs

Connexion physique des deux commutateurs via le câble StackWise, puis vérification de la formation du
stack :

```
Switch> enable
Switch# show switch
Switch/Stack Mac Address : xxxx.xxxx.xxxx
Switch#   Role     Priority   State
 *1       Active     15       Ready
  2       Standby    14       Ready
```

Le commutateur avec la priorité la plus élevée devient le membre actif (plan de contrôle). La
priorité peut être ajustée pour forcer le rôle actif sur un membre déterminé :

```
Switch(config)# switch 1 priority 15
Switch(config)# switch 2 priority 14
```

#### 4. Étape 2 : Configuration de base

```
Switch> enable
Switch# configure terminal
Switch(config)# hostname CORE-PARIS
CORE-PARIS(config)# enable secret <mot_de_passe_complexe>
CORE-PARIS(config)# banner motd #
ACCES RESERVE - SOLARIS - Toute connexion non autorisee est interdite et tracee.
#
CORE-PARIS(config)# username admmomtech privilege 15 secret <mot_de_passe_complexe>
CORE-PARIS(config)# ip domain-name solaris.internal
CORE-PARIS(config)# crypto key generate rsa modulus 2048
CORE-PARIS(config)# line vty 0 15
CORE-PARIS(config-line)# transport input ssh
CORE-PARIS(config-line)# login local
CORE-PARIS(config-line)# exec-timeout 5 0
CORE-PARIS(config-line)# exit
CORE-PARIS(config)# ntp server 10.10.4.65
CORE-PARIS(config)# logging host 10.10.4.70
CORE-PARIS(config)# logging trap informational
```

*Explication :* l'accès en gestion (Telnet) est désactivé au profit du SSH uniquement, avec
authentification locale et déconnexion automatique après 5 minutes d'inactivité, conforme au constat
d'audit sur l'absence de durcissement des accès d'administration (VLAN 99).

#### 5. Étape 3 : Création des VLAN

```
CORE-PARIS(config)# vlan 10
CORE-PARIS(config-vlan)# name BUREAUTIQUE
CORE-PARIS(config-vlan)# exit
CORE-PARIS(config)# vlan 20
CORE-PARIS(config-vlan)# name METIER-SOLARISAID
CORE-PARIS(config-vlan)# exit
CORE-PARIS(config)# vlan 30
CORE-PARIS(config-vlan)# name SERVEURS
CORE-PARIS(config-vlan)# exit
CORE-PARIS(config)# vlan 40
CORE-PARIS(config-vlan)# name WIFI-INVITES
CORE-PARIS(config-vlan)# exit
CORE-PARIS(config)# vlan 50
CORE-PARIS(config-vlan)# name VOIP
CORE-PARIS(config-vlan)# exit
CORE-PARIS(config)# vlan 99
CORE-PARIS(config-vlan)# name MANAGEMENT
CORE-PARIS(config-vlan)# exit
```

#### 6. Étape 4 : Configuration des interfaces

##### Liaisons montantes vers la distribution (trunk)

```
CORE-PARIS(config)# interface range TenGigabitEthernet1/0/1-2
CORE-PARIS(config-if-range)# switchport mode trunk
CORE-PARIS(config-if-range)# switchport trunk allowed vlan 10,20,30,40,50,99
CORE-PARIS(config-if-range)# channel-group 1 mode active
CORE-PARIS(config-if-range)# exit
CORE-PARIS(config)# interface Port-channel1
CORE-PARIS(config-if)# description LIEN-DISTRIBUTION-LACP
CORE-PARIS(config-if)# exit
```

*Explication :* les deux liaisons vers la distribution sont agrégées en LACP (Port-channel), apportant
à la fois de la bande passante supplémentaire et une tolérance de panne sur un lien physique.

#### 7. Étape 5 : Interfaces virtuelles (SVI) et routage inter-VLAN

```
CORE-PARIS(config)# ip routing
CORE-PARIS(config)# interface Vlan10
CORE-PARIS(config-if)# description BUREAUTIQUE
CORE-PARIS(config-if)# ip address 10.10.0.1 255.255.252.0
CORE-PARIS(config-if)# exit
CORE-PARIS(config)# interface Vlan20
CORE-PARIS(config-if)# description METIER-SOLARISAID
CORE-PARIS(config-if)# ip address 10.10.4.1 255.255.255.192
CORE-PARIS(config-if)# exit
CORE-PARIS(config)# interface Vlan30
CORE-PARIS(config-if)# description SERVEURS
CORE-PARIS(config-if)# ip address 10.10.4.65 255.255.255.224
CORE-PARIS(config-if)# exit
CORE-PARIS(config)# interface Vlan40
CORE-PARIS(config-if)# description WIFI-INVITES
CORE-PARIS(config-if)# ip address 10.10.8.1 255.255.255.0
CORE-PARIS(config-if)# exit
CORE-PARIS(config)# interface Vlan50
CORE-PARIS(config-if)# description VOIP
CORE-PARIS(config-if)# ip address 10.10.10.1 255.255.254.0
CORE-PARIS(config-if)# exit
CORE-PARIS(config)# interface Vlan99
CORE-PARIS(config-if)# description MANAGEMENT
CORE-PARIS(config-if)# ip address 10.10.12.1 255.255.255.192
CORE-PARIS(config-if)# exit
```

*Explication :* chaque SVI reprend exactement l'adressage défini dans le
plan VLSM, l'adresse `.1` de
chaque sous-réseau étant systématiquement réservée à la passerelle.

#### 8. Étape 6 : Relais DHCP (IP Helper)

Les serveurs DHCP étant hébergés dans le VLAN 30 (10.10.4.66 et 10.10.4.67, cf.
prérequis d'installation), chaque SVI cliente doit relayer les
requêtes DHCP broadcast vers ces serveurs :

```
CORE-PARIS(config)# interface Vlan10
CORE-PARIS(config-if)# ip helper-address 10.10.4.66
CORE-PARIS(config-if)# ip helper-address 10.10.4.67
CORE-PARIS(config-if)# exit
CORE-PARIS(config)# interface Vlan40
CORE-PARIS(config-if)# ip helper-address 10.10.4.66
CORE-PARIS(config-if)# exit
CORE-PARIS(config)# interface Vlan50
CORE-PARIS(config-if)# ip helper-address 10.10.4.66
CORE-PARIS(config-if)# exit
```

*Explication :* le VLAN 20 (métier) et le VLAN 99 (management) ne disposent volontairement pas de
relais DHCP : les hôtes qui y résident (serveurs applicatifs, équipements réseau) reçoivent une adresse
**IP fixe**, conformément à la politique de sécurité (traçabilité renforcée sur ces segments sensibles).

#### 9. Étape 7 : Sécurisation

##### Ports d'accès (postes utilisateurs)

```
CORE-PARIS(config)# interface range GigabitEthernet1/0/1-48
CORE-PARIS(config-if-range)# switchport mode access
CORE-PARIS(config-if-range)# switchport access vlan 10
CORE-PARIS(config-if-range)# switchport port-security
CORE-PARIS(config-if-range)# switchport port-security maximum 2
CORE-PARIS(config-if-range)# switchport port-security violation restrict
CORE-PARIS(config-if-range)# spanning-tree portfast
CORE-PARIS(config-if-range)# spanning-tree bpduguard enable
CORE-PARIS(config-if-range)# exit
```

##### Protections réseau complémentaires

```
CORE-PARIS(config)# spanning-tree mode rapid-pvst
CORE-PARIS(config)# ip dhcp snooping
CORE-PARIS(config)# ip dhcp snooping vlan 10,40,50
CORE-PARIS(config)# ip arp inspection vlan 10,40,50
```

##### ACL d'isolement du VLAN invités (VLAN 40)

```
CORE-PARIS(config)# ip access-list extended ACL-INVITES
CORE-PARIS(config-ext-nacl)# deny ip 10.10.8.0 0.0.0.255 10.10.0.0 0.0.15.255
CORE-PARIS(config-ext-nacl)# permit ip any any
CORE-PARIS(config-ext-nacl)# exit
CORE-PARIS(config)# interface Vlan40
CORE-PARIS(config-if)# ip access-group ACL-INVITES in
CORE-PARIS(config-if)# exit
```

*Explication :* cette ACL interdit tout trafic du VLAN invités vers l'ensemble des VLAN internes de
Solaris (10.10.0.0/20), tout en autorisant la sortie vers Internet, conforme au constat d'audit R5 et à
la segmentation définie dans l'architecture réseau cible.
Une ACL similaire, plus stricte, isole le VLAN 20 (métier) de manière à n'autoriser que les flux
applicatifs strictement nécessaires entre les postes métier et les serveurs SolarisAid.

#### 10. Étape 8 : Supervision

```
CORE-PARIS(config)# snmp-server community <chaine_lecture_seule> RO
CORE-PARIS(config)# snmp-server host 10.10.4.68 version 2c <chaine_lecture_seule>
CORE-PARIS(config)# snmp-server enable traps
CORE-PARIS(config)# logging host 10.10.4.69
CORE-PARIS(config)# logging trap informational
```

*Explication :* le commutateur est déclaré comme équipement supervisé dans PRTG (10.10.4.68) et
envoie ses journaux vers le collecteur Microsoft Sentinel (10.10.4.69), conformément au
Lot H et au SOC.

#### 11. Étape 9 : Vérification

```
CORE-PARIS# show vlan brief
CORE-PARIS# show ip interface brief
CORE-PARIS# show etherchannel summary
CORE-PARIS# show ip dhcp snooping
CORE-PARIS# show spanning-tree summary
CORE-PARIS# copy running-config startup-config
```

La configuration est sauvegardée en mémoire non volatile (`startup-config`) puis exportée et versionnée
dans GLPI (documentation technique) conformément au Lot I.
Un test de connectivité inter-VLAN et un test de bascule du stack (arrêt contrôlé du membre actif)
concluent la procédure, conformément au cahier de tests (T01).
