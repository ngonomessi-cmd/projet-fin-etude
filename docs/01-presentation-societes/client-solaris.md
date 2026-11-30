# Présentation de la société cliente : Solaris

## Identité

| | |
|---|---|
| Raison sociale | Solaris |
| Secteur | Écologie industrielle : traitement de déchets et solutions vertes pour l'industrie |
| Création | Janvier 2011 |
| Siège social | Paris — l'ensemble des services du siège dans un même immeuble |
| Site secondaire | Lyon, qui doit accéder aux ressources du siège |
| Effectif | ≈ 980 utilisateurs : ≈ 850 au siège, ≈ 130 à Lyon |
| Budget annuel de maintenance du SI | 12 000 000 € |
| Référentiel de gestion des services | ITIL v4, sur lequel tous les services sont organisés |

## Activités : quatre plateformes de croissance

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

## Organisation

![Organigramme simplifié de Solaris](../figures/organigramme-solaris.png)

Chaque plateforme dispose de ses équipes opérationnelles et commerciales, appuyées par des fonctions
transverses : direction financière (dont la paye), ressources humaines, qualité-sécurité-environnement
(QSE) et direction des systèmes d'information (DSI). Le pilotage du projet côté client est assuré par la
**DSI**, maîtrise d'ouvrage, avec la direction QSE pour tout ce qui touche à la conformité et à la
protection des données.

## Un contexte de données très sensibles

Le cahier des charges impose de tenir compte de la **confidentialité extrême des données** de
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

## Infrastructure et contexte technique (synthèse)

Consciente depuis 2019 de la vétusté de son système d'information, Solaris n'a pas pu, faute de
compétences internes, décider des actions nécessaires (cf. [cahier des charges](../02-cahier-des-charges/cahier-des-charges-solaris.md)).
Le SI repose sur des postes Windows 8 et des Mac aux suites bureautiques hétérogènes, un annuaire
Active Directory 2016, une messagerie Exchange 2013, l'application métier **SolarisAid** (intranet et
CRM) sur SQL Server 2012, deux serveurs Linux et des bases Oracle pour la gestion, une baie de
stockage unique et des sauvegardes sur bandes conservées au sous-sol du siège. Les deux sites sont
reliés par un VPN et le réseau, à trois niveaux, est faiblement redondant.

## Enjeux du projet pour Solaris

1. **Protéger des données très sensibles** : nucléaire, déchets dangereux, santé, secret industriel.
2. **Fiabiliser le SI** : pertes de fichiers, lenteurs, applications qui ne répondent plus à certains
   moments, partages « sauvages » et usages non maîtrisés (4G, FTP).
3. **Réduire les coûts de fonctionnement** tout en augmentant la productivité.
4. **Faire face aux situations de crise** : répondre à la croissance des demandes, permettre la mobilité
   sur le terrain et déployer rapidement des sites temporaires ou fixes.
5. **Accompagner les équipes informatiques internes**, réticentes au projet, vers les nouveaux outils.
