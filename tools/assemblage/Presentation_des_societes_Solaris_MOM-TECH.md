::: {custom-style="Title"}
PRÉSENTATION DES SOCIÉTÉS
:::

::: {custom-style="Subtitle"}
Client : Solaris — Prestataire : MOM-TECH
:::

**Titre RNCP Ingénieur Systèmes, Réseaux et Cybersécurité — Niveau 7 (EU)**

**Institut Européen F2I**

&nbsp;

**Client :** Solaris

**Prestataire :** MOM-TECH

**Candidats :** NGONO MESSI Julien Joël, ADJE Tchaffa Oladé Moïse, WAFO Franklin Junior, ABAYOMI Obachegoun Olabissi Majesté

**Session :** 2026


```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

```{=openxml}
<w:sdt><w:sdtPr><w:docPartObj><w:docPartGallery w:val="Table of Contents"/><w:docPartUnique/></w:docPartObj></w:sdtPr><w:sdtContent><w:p><w:pPr><w:pStyle w:val="TOCHeading"/></w:pPr><w:r><w:t>Sommaire</w:t></w:r></w:p><w:p><w:r><w:fldChar w:fldCharType="begin" w:dirty="true"/><w:instrText xml:space="preserve"> TOC \o "1-3" \h \z \u </w:instrText><w:fldChar w:fldCharType="separate"/><w:fldChar w:fldCharType="end"/></w:r></w:p></w:sdtContent></w:sdt>
```

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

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

![Organigramme simplifié de Solaris](docs/figures/organigramme-solaris.png)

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
compétences internes, décider des actions nécessaires (cf. cahier des charges).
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

# Présentation de la société prestataire : MOM-TECH

## Identité

| | |
|---|---|
| Raison sociale | MOM-TECH |
| Forme juridique | SASU / SAS (cabinet d'ingénierie IT) |
| Siège social | Paris |
| Domaines d'expertise | Intelligence Artificielle, Cloud, Cybersécurité |
| Positionnement | Cabinet d'ingénierie systèmes, réseaux et cybersécurité, spécialisé dans
  l'intégration de solutions cloud et d'IA appliquée à la sécurité |
| Effectif projet | 4 ingénieurs (équipe dédiée au projet Solaris) |

## Positionnement et offre de services

MOM-TECH accompagne des organisations à fort enjeu de conformité (industrie, énergie, santé, secteur
public) dans la modernisation de leur système d'information, avec une conviction : la sécurité et
l'intelligence artificielle ne sont pas des couches ajoutées après coup, mais des éléments qui doivent
structurer l'architecture dès la conception — un principe qui rejoint directement les attentes exprimées
par Solaris dans son cahier des charges, qui insiste sur la confidentialité extrême de ses données.

L'offre de MOM-TECH s'organise autour de trois pôles complémentaires :

- **Pôle Cybersécurité** : audit de sécurité, mise en place de SOC/SIEM, PRA/PCA, gestion des identités
  et des accès, conformité RGPD et NIS2, gestion électronique de documents (GED) sécurisée.
- **Pôle Cloud & Infrastructure** : architecture réseau, virtualisation, migration vers le cloud (hybride ou
  souverain selon les contraintes réglementaires du client), haute disponibilité.
- **Pôle Intelligence Artificielle & Data** : détection d'anomalies, analyse comportementale appliquée à la
  sécurité (couplée au SOC), automatisation de la supervision.

Cette organisation en trois pôles permet à MOM-TECH de répondre à l'exigence du cahier des charges de
Solaris de structurer l'équipe projet en deux sous-équipes (**Architecture Système** et **Réseau &
Sécurité**), tout en apportant une valeur ajoutée différenciante sur l'IA appliquée à la détection d'incidents
et à la protection des données — un axe stratégique pour une entreprise qui traite des informations
nucléaires, chimiques et médicales.

## Organisation de l'équipe projet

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

## Méthodologie

MOM-TECH s'appuie sur le référentiel **ITIL v4** pour l'ensemble de sa démarche projet (gestion des
niveaux de service, gestion des incidents et des changements), conformément à l'exigence du cahier des
charges de Solaris, ainsi que sur les recommandations de l'**ANSSI** pour la sécurisation des
infrastructures et sur les bonnes pratiques **ISO 27001 / ISO 9001** pour la qualité et la sécurité de
l'information.

## Pourquoi MOM-TECH pour Solaris

1. Une double compétence rare — infrastructure/réseau **et** cybersécurité/IA — directement alignée
   avec les enjeux d'une entreprise industrielle qui manipule des données très sensibles et doit rester
   disponible pour ses clients, y compris en situation de crise.
2. Une méthodologie de gestion de projet formalisée (ITIL v4, RACI, gestion des risques) répondant point
   par point au formalisme exigé par le cahier des charges.
3. Une approche de la sécurité « by design », intégrée dès la phase d'architecture plutôt qu'ajoutée en fin
   de projet — illustrée notamment par la proposition de GED sécurisée du lot cybersécurité.
