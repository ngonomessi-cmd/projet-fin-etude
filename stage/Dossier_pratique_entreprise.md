::: {custom-style="Title"}
DOSSIER DE PRATIQUE EN ENTREPRISE
:::

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

```{=openxml}
<w:sdt><w:sdtPr><w:docPartObj><w:docPartGallery w:val="Table of Contents"/><w:docPartUnique/></w:docPartObj></w:sdtPr><w:sdtContent><w:p><w:pPr><w:pStyle w:val="TOCHeading"/></w:pPr><w:r><w:t>Sommaire</w:t></w:r></w:p><w:p><w:r><w:fldChar w:fldCharType="begin" w:dirty="true"/><w:instrText xml:space="preserve"> TOC \o "1-2" \h \z \u </w:instrText><w:fldChar w:fldCharType="separate"/><w:fldChar w:fldCharType="end"/></w:r></w:p></w:sdtContent></w:sdt>
```

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# Introduction

Du 1^er^ avril au 31 juillet 2026, j'ai effectué mon stage chez **ARCHIA365**, à Paris, en tant
qu'**architecte cloud**, sous la responsabilité de M. Yengo Rodrigue, CEO de l'entreprise. ARCHIA365
forme aux certifications Microsoft et accompagne ses clients sur le cloud et l'intelligence artificielle :
ce stage m'a placé au croisement de ces trois sujets.

Ce dossier présente l'entreprise, puis mon rôle et mes missions : administration d'un tenant
Microsoft 365, SharePoint, Azure, et participation au développement et aux tests de la plateforme
d'entraînement aux certifications de l'entreprise. Il détaille ensuite la solution technique que j'ai
mise en place pour répondre à une problématique de la société : la **protection des informations
sensibles avec Microsoft Purview**, par des étiquettes de sensibilité et leurs politiques. Il présente
enfin les projets que ce stage m'a permis de lancer au sein de **RECERT**, l'entreprise que j'ai
cofondée, et le bilan des compétences acquises.

# Présentation de la société ARCHIA365

## Identité

| Élément | Information |
|---|---|
| Raison sociale | ARCHIA365 |
| Siège | Paris |
| Activités | Formation aux certifications Microsoft ; prestations cloud et intelligence artificielle |
| Effectif | Une dizaine de collaborateurs |
| Dirigeant | M. Yengo Rodrigue, CEO |
| Mon tuteur | M. Yengo Rodrigue |

## Activités

**Formation aux certifications Microsoft.** ARCHIA365 prépare des professionnels et des personnes en
reconversion aux examens de certification Microsoft : fondamentaux du cloud Azure, sécurité, conformité
et identité, Microsoft 365, ainsi que les nouvelles certifications liées à l'intelligence artificielle
(Copilot et agents). Les formations alternent apports théoriques, travaux pratiques et entraînement aux
questions d'examen, sur une plateforme développée par l'entreprise et accessible depuis un navigateur.

**Prestations cloud.** L'entreprise accompagne ses clients dans l'adoption d'Azure et de Microsoft 365 :
conception d'architectures, mise en place et paramétrage de tenants, gouvernance et sécurité des données.

**Intelligence artificielle.** ARCHIA365 aide les organisations à déployer les outils d'IA de Microsoft
(Copilot, agents) dans un cadre maîtrisé : préparation des données, droits d'accès, protection des
informations sensibles.

## Positionnement et enjeux

Le marché de la formation au cloud et à la cybersécurité est porté par une forte demande de profils
certifiés : les certifications Microsoft servent de référence aux recruteurs comme aux clients. Pour une
structure d'une dizaine de collaborateurs, deux enjeux ressortent :

- **la qualité de l'outillage pédagogique**, en particulier la plateforme d'entraînement, qui permet aux
  apprenants de s'exercer entre les sessions ;
- **l'exemplarité sur la sécurité des données** : un organisme qui forme à la conformité et accompagne
  ses clients sur Copilot doit lui-même protéger ses documents et les données de ses apprenants.

L'entreprise utilise elle-même les technologies qu'elle enseigne : son environnement de travail repose
sur Microsoft 365 et Azure, ce qui permet aux stagiaires de pratiquer sur des cas réels.

# Mon rôle et mes missions

## Poste et cadre

| Élément | Information |
|---|---|
| Statut | Stagiaire |
| Intitulé du poste | Architecte cloud |
| Période | Du 1^er^ avril au 31 juillet 2026 (4 mois) |
| Tuteur | M. Yengo Rodrigue, CEO |
| Environnement | Microsoft 365, SharePoint, Microsoft Purview, Azure ; plateforme d'entraînement de l'entreprise (PHP) |

## Certifications obtenues

| Certification | Intitulé | Obtention |
|---|---|---|
| AZ-900 | Microsoft Certified: Azure Fundamentals | Janvier 2026 |
| SC-900 | Microsoft Certified: Security, Compliance, and Identity Fundamentals | Avril 2026 |
| AB-900 | Microsoft 365 Certified: Copilot and Agent Administration Fundamentals | Juin 2026 |

Ces trois certifications couvrent le socle de mon poste : le cloud Azure, la sécurité et la conformité
(identités, protection des données), et l'administration de Microsoft 365 à l'ère de Copilot.

## Missions réalisées

| Mission | Réalisation | Compétences mobilisées |
|---|---|---|
| Administration d'un tenant Microsoft 365 | Gestion des utilisateurs, des groupes et des licences ; paramétrage des services du tenant | Gestion des identités et des accès |
| SharePoint | Formation suivie, puis organisation de sites et de bibliothèques documentaires avec leurs droits d'accès | Partage et structuration de l'information |
| Microsoft Purview | Création d'étiquettes de sensibilité et de leurs politiques de publication (voir « Solution technique ») | Protection des données, conformité RGPD |
| Cloud Azure | Montée en compétence sur les services, la gouvernance et la sécurité d'Azure, en lien avec l'AZ-900 et le SC-900 | Architecture cloud |
| Plateforme d'entraînement de l'entreprise | Participation au développement de la plateforme (PHP, accessible depuis un navigateur) ; campagnes de tests, remontée des retours utilisateurs et propositions d'amélioration | Développement, recette, démarche qualité |

**Ma contribution à la plateforme d'entraînement.** La plateforme d'ARCHIA365 est développée en PHP et
s'utilise directement dans un navigateur ; il n'existe pas d'application à installer, ni sur ordinateur
ni sur téléphone. J'ai participé à son développement et surtout à sa
**recette** : tests des parcours d'entraînement, vérification des questions et des corrections, recueil
des retours des apprenants et formalisation de suggestions d'amélioration à destination de l'équipe.
Ce travail m'a montré l'importance de tester avec de vrais utilisateurs et a nourri mes propres projets
(voir « Projets menés en parallèle »).

# Solution technique : protéger les informations sensibles avec Microsoft Purview

## Contexte

ARCHIA365 manipule au quotidien des informations de sensibilité très différente : supports de
formation, propositions commerciales et documents de clients, données personnelles des apprenants
(identité, coordonnées, résultats). Ces documents circulent dans Microsoft 365 : messagerie, Teams,
SharePoint et OneDrive. Sans classification, chaque collaborateur décide seul de ce qu'il peut partager,
et rien ne distingue un support de cours public d'un dossier contenant des données personnelles.

Le sujet est d'autant plus important que l'entreprise accompagne ses clients sur **Copilot** :
l'assistant s'appuie sur les droits d'accès et peut tenir compte des étiquettes de sensibilité. Classer
les données est donc un prérequis à un usage maîtrisé de l'IA.

## Expression du besoin

| Type | Besoin |
|---|---|
| Classification | Un nombre réduit de niveaux, compréhensibles par tous les collaborateurs |
| Protection | Pour les niveaux élevés : marquage visible, restriction du partage, chiffrement si nécessaire |
| Conformité | Identifier et protéger les données personnelles des apprenants (RGPD) |
| Usage | Application simple depuis Word, Excel, PowerPoint et Outlook, sans perturber le travail quotidien |
| Pilotage | Pouvoir mesurer l'usage des étiquettes et ajuster les règles |

## État des lieux

L'état des lieux a porté sur le tenant Microsoft 365 : licences disponibles, emplacement des documents,
partages existants et règles de protection en place.

| Point examiné | Constat | Conséquence |
|---|---|---|
| Classification | Aucune étiquette de sensibilité définie | Aucun moyen de distinguer un document sensible |
| Partage | Décidé document par document par chaque utilisateur | Risque de partage externe involontaire |
| Données personnelles | Réparties entre messagerie, OneDrive et sites SharePoint | Difficile de savoir où elles se trouvent |
| Licences | Fonctions d'étiquetage manuel disponibles ; l'étiquetage automatique demande des licences de niveau E5 ou un module de conformité | L'étiquetage manuel est retenu pour démarrer |

## Solution retenue : le plan de classification

Quatre étiquettes, de la moins à la plus sensible :

| Étiquette | Exemples de documents | Protection appliquée |
|---|---|---|
| **Public** | Plaquettes, programmes de formation publiés | Aucune |
| **Interne** | Supports de cours, procédures, notes internes | Pied de page « Interne » ; étiquette par défaut |
| **Confidentiel** | Propositions commerciales, documents clients | Marquage « Confidentiel » ; partage limité aux personnes de l'organisation et aux destinataires autorisés |
| **Confidentiel – Données personnelles** | Dossiers d'apprenants, résultats, pièces administratives | Chiffrement : accès réservé aux personnes habilitées ; marquage visible |

Ce découpage reste volontairement court : au-delà de quatre ou cinq niveaux, les utilisateurs hésitent
et finissent par mal classer.

## Procédure de mise en place

**Prérequis.**

| Élément | Exigence |
|---|---|
| Licences | Microsoft 365 avec étiquettes de sensibilité (Business Premium, E3 ou E5) |
| Rôle d'administration | Administrateur de conformité ou administrateur de la protection des informations |
| Portail | Microsoft Purview (purview.microsoft.com) |
| Applications | Applications Microsoft 365 à jour (étiquetage intégré à Word, Excel, PowerPoint et Outlook) |

**Étape 1 — Valider le plan de classification** avec la direction : niveaux, exemples, protections et
personnes habilitées pour chaque niveau.

**Étape 2 — Créer les étiquettes.** Dans Purview, *Information Protection*, puis *Étiquettes de
sensibilité* : création de chaque étiquette avec son nom, une info-bulle qui explique quand l'utiliser,
et sa portée (fichiers et e-mails ; groupes et sites pour la protection des conteneurs).

**Étape 3 — Paramétrer les protections.** Marquage de contenu (en-tête, pied de page ou filigrane)
pour Interne et Confidentiel ; chiffrement avec attribution des droits aux seules personnes habilitées
pour « Confidentiel – Données personnelles ».

**Étape 4 — Publier les étiquettes par une politique.** Une politique de publication rend les étiquettes
visibles dans les applications. Paramètres retenus :

- **Interne** comme étiquette par défaut des documents et des e-mails ;
- justification obligatoire pour abaisser le niveau d'une étiquette ;
- lien vers une page d'aide expliquant le plan de classification.

**Étape 5 — Tester sur un groupe pilote.** Publication d'abord à un petit groupe, puis vérification sur
des cas réels : apparition des étiquettes dans Word et Outlook, marquages, ouverture d'un document
chiffré par une personne habilitée et refus pour une personne non habilitée. Les étiquettes peuvent
mettre jusqu'à 24 heures à apparaître dans les applications après publication.

**Étape 6 — Généraliser et accompagner.** Extension de la politique à tous les collaborateurs, courte
séance de présentation et page d'aide avec des exemples par type de document.

## Suivi et éléments à surveiller

| Élément | Outil | Action |
|---|---|---|
| Usage des étiquettes | Explorateur d'activités et tableaux de bord Purview | Repérer les documents non étiquetés ou les baisses de niveau fréquentes |
| Documents chiffrés | Retours des utilisateurs | Ajuster les droits si des personnes habilitées sont bloquées |
| Évolution du plan | Revue trimestrielle | Ajouter un niveau ou une règle seulement si un besoin réel apparaît |

## Résultats et prolongements

Les collaborateurs disposent d'un plan de classification simple, appliqué directement dans les outils
qu'ils utilisent, et les données personnelles des apprenants bénéficient d'une protection renforcée.
L'étape suivante est l'**étiquetage automatique** et des **politiques de prévention des pertes de
données (DLP)**, qui détectent par exemple l'envoi d'informations personnelles hors de l'organisation.
Elles demandent un niveau de licence supérieur et seront à évaluer selon le volume de données traitées.

# Projets menés en parallèle : RECERT

Le stage a nourri un projet entrepreneurial. Je suis **cofondateur de RECERT**, SARL créée au Cameroun,
qui intervient dans le recrutement, les certifications et formations, le développement d'applications et
de plateformes, et l'audit de sécurité et des systèmes.

Fort de l'expérience acquise sur la plateforme d'ARCHIA365, j'ai développé pour RECERT trois outils
complémentaires :

| Outil | Rôle |
|---|---|
| **Site web de RECERT** | Présentation de l'entreprise et de ses services |
| **Plateforme d'entraînement aux certifications** | Prolongement du site : entraînement aux examens et suivi de la progression |
| **Application mobile** | Rédaction de CV et de lettres de motivation, orientation dans les choix de carrière ; en test fermé sur Google Play |

La plateforme d'entraînement couvre les quatre grands écosystèmes du cloud et des logiciels
d'entreprise :

| Indicateur | Valeur actuelle |
|---|---|
| Éditeurs couverts | Microsoft, Google Cloud (GCP), Amazon Web Services (AWS), Salesforce |
| Certifications proposées | 26 |
| Questions d'entraînement | Plus de 4 100 |

Pour servir ce catalogue sur ordinateur comme sur téléphone, directement dans le navigateur, j'ai fait
le choix d'une architecture moderne :

![Architecture de la plateforme RECERT](docs/figures/stage-architecture.png)

| Composant | Rôle |
|---|---|
| Next.js et React | Application web et interface utilisateur, adaptées à l'ordinateur et au téléphone |
| Supabase | Authentification, base PostgreSQL avec sécurité au niveau des lignes (RLS), stockage des fichiers |
| GitHub | Code source, relecture des modifications, historique des versions |
| Vercel | Hébergement, certificat HTTPS automatique, préversion de test pour chaque modification |

La règle de sécurité centrale est appliquée par la base de données : chaque requête est filtrée selon
l'identité de l'utilisateur, si bien qu'un apprenant ne peut jamais lire les résultats d'un autre, même
en cas d'erreur dans l'interface. Chaque modification suit une chaîne de déploiement contrôlée :

![Chaîne de déploiement continu](docs/figures/stage-deploiement.png)

Avec mon associée, je prépare également la mise en place d'un **portail numérique pour une institution
de l'État camerounais** : une mission de diagnostic a été validée et doit se tenir en fin d'année.

# Bilan

| Bloc du titre ISRC | Ce que le stage m'a apporté |
|---|---|
| Concevoir une infrastructure sécurisée | Plan de classification adapté à une petite structure ; architecture de la plateforme d'entraînement RECERT (26 certifications, plus de 4 100 questions) |
| Déployer l'infrastructure | Administration d'un tenant Microsoft 365 et de SharePoint ; déploiement continu avec GitHub et Vercel |
| Sécuriser | Étiquettes de sensibilité et politiques Purview ; sécurité au niveau de la base (RLS) ; SC-900 |
| Manager la performance | Recette de la plateforme d'ARCHIA365 et retours utilisateurs ; suivi de l'usage des étiquettes |
| Gérer les nouveaux projets | Création de RECERT : site, plateforme d'entraînement et application mobile d'aide à l'emploi ; préparation du diagnostic pour une institution de l'État camerounais |

Ce stage m'a permis de passer de la théorie des certifications à la pratique : administrer un
environnement Microsoft 365 réel, protéger des données avec Purview et contribuer à la qualité d'une
plateforme utilisée par des apprenants. Il a aussi confirmé mon orientation : concilier architecture
cloud, sécurité des données et entrepreneuriat. Je remercie M. Yengo Rodrigue et l'équipe d'ARCHIA365
pour leur confiance et leur accompagnement.
