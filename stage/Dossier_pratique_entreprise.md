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

Ce dossier présente l'entreprise, puis mon rôle et mes missions. Il détaille ensuite la solution
technique que j'ai conçue et déployée pour répondre à une problématique concrète de la société :
la modernisation de sa **plateforme d'entraînement aux certifications**, développée en PHP, sur une
architecture moderne et sécurisée (Next.js, Supabase, GitHub, Vercel). Il se termine par le bilan des
compétences acquises au regard du titre d'Ingénieur Systèmes, Réseaux et Cybersécurité.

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
questions d'examen.

**Prestations cloud.** L'entreprise accompagne ses clients dans l'adoption d'Azure et de Microsoft 365 :
conception d'architectures, mise en place et paramétrage de tenants, gouvernance et sécurité des données.

**Intelligence artificielle.** ARCHIA365 aide les organisations à déployer les outils d'IA de Microsoft
(Copilot, agents) dans un cadre maîtrisé : préparation des données, droits d'accès, protection des
informations sensibles.

## Positionnement et enjeux

Le marché de la formation au cloud et à la cybersécurité est porté par une forte demande de profils
certifiés : les certifications Microsoft servent de référence aux recruteurs comme aux clients. Pour une
structure d'une dizaine de collaborateurs, la qualité de l'outillage pédagogique est un levier direct de
différenciation : un apprenant qui s'entraîne régulièrement entre les sessions réussit mieux ses
examens. C'est dans ce contexte que s'inscrit la modernisation de la plateforme d'entraînement présentée plus
loin.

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
| Environnement | Microsoft 365, Microsoft Purview, SharePoint, Azure ; Next.js, React, Supabase, GitHub, Vercel |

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
| Microsoft Purview | Création d'étiquettes de sensibilité et de politiques associées, pour classer les documents et en encadrer l'usage | Protection des données, conformité RGPD |
| Cloud Azure | Montée en compétence sur les services, la gouvernance et la sécurité d'Azure, en lien avec la préparation de l'AZ-900 et du SC-900 | Architecture cloud |
| Plateforme d'entraînement | Participation à la mise en place de la plateforme de l'entreprise (PHP), puis conception et déploiement d'une nouvelle plateforme en Next.js / React, avec Supabase, GitHub et Vercel (voir « Solution technique ») | Conception, développement, déploiement sécurisé |

**Focus Purview.** Les étiquettes de sensibilité permettent de classer chaque document ou message
(par exemple : public, interne, confidentiel) et d'y attacher des protections : marquage visuel,
chiffrement, restriction du partage. Les politiques déterminent à qui ces étiquettes sont proposées et
comment elles s'appliquent. Ce travail m'a permis de relier les notions de conformité vues pour le
SC-900 à une mise en œuvre concrète sur un tenant.

## Activités menées en parallèle du stage

Le stage a nourri un projet entrepreneurial. Je suis **cofondateur de RECERT**, SARL créée au Cameroun,
qui intervient dans le recrutement, les certifications et formations, le développement d'applications et
de plateformes, et l'audit de sécurité et des systèmes. J'y ai réutilisé l'architecture conçue pendant le
stage pour développer la plateforme de l'entreprise et une **application mobile RECERT**, actuellement en
test fermé sur Google Play.

Avec mon associée, je prépare également la mise en place d'un **portail numérique pour la Cour suprême
du Cameroun** : une mission de diagnostic a été validée et doit se tenir en fin d'année.

# Solution technique : la plateforme d'entraînement aux certifications

## Contexte

Entre deux sessions de formation, les apprenants d'ARCHIA365 doivent s'entraîner sur des questions
proches de celles de l'examen. L'entreprise disposait pour cela d'une plateforme développée en PHP.
Avec l'augmentation du nombre de certifications préparées, notamment les nouvelles certifications liées à
l'IA, il fallait pouvoir faire évoluer l'outil rapidement, l'ouvrir au mobile et renforcer la protection
des comptes et des résultats des apprenants.

## Expression du besoin

| Type | Besoin |
|---|---|
| Fonctionnel | Banque de questions classée par certification et par domaine ; examens blancs chronométrés ; correction expliquée ; suivi de la progression de chaque apprenant ; gestion des contenus par les formateurs |
| Accès | Utilisation sur ordinateur et sur téléphone |
| Sécurité | Comptes protégés, double authentification pour les formateurs et administrateurs ; un apprenant ne voit que ses propres résultats |
| Conformité | Données personnelles limitées au nécessaire et hébergées dans l'Union européenne (RGPD) |
| Exploitation | Mises en production fréquentes sans interruption ; retour arrière simple ; coûts maîtrisés pour une petite structure |

## Audit de l'existant

L'audit a porté sur l'application PHP, son hébergement et son mode de mise à jour, en suivant quatre
questions : comment est-elle déployée ? Comment sont protégés les comptes et les données ? Comment
évolue-t-elle ? Que coûte son exploitation ?

| Critère | Constat sur la plateforme PHP | Conséquence |
|---|---|---|
| Déploiement | Mises à jour manuelles sur le serveur, sans environnement de test séparé | Risque de régression à chaque modification |
| Sécurité | Contrôles d'accès écrits dans le code de chaque page, sans double authentification | Un oubli dans une page suffit à exposer des données |
| Évolutivité | Interface pensée pour l'ordinateur, peu adaptée au téléphone | Usage mobile difficile pour les apprenants |
| Exploitation | Serveur, correctifs et certificats à entretenir | Charge récurrente pour une petite équipe |

## Choix de la solution

Trois options ont été comparées :

| Critère | Moderniser l'application PHP | Azure App Service + Azure SQL | Next.js + Supabase + Vercel |
|---|---|---|---|
| Délai de mise en œuvre | Moyen | Long (tout à construire : authentification, API) | **Court** : authentification et base fournies |
| Sécurité des données | Dans le code | Dans le code ou la base | **Dans la base (RLS)** et double authentification intégrée |
| Expérience mobile | À reprendre | À construire | **Native** (React, interface adaptative) |
| Déploiement continu | À outiller | Possible, à configurer | **Intégré** : préversion par branche |
| Coût de démarrage | Serveur existant | Abonnement Azure | **Offres gratuites** pour démarrer, puis paiement à l'usage |

**Solution retenue : Next.js et React pour l'application, Supabase pour l'authentification, la base
PostgreSQL et le stockage, GitHub pour le code source et Vercel pour l'hébergement.** Azure reste la
référence pour les projets clients d'ARCHIA365 ; pour un outil interne qui devait évoluer vite, cette
pile offrait le meilleur rapport entre sécurité, délai et coût.

## Architecture de la nouvelle solution

![Architecture de la plateforme d'entraînement](docs/figures/stage-architecture.png)

L'application Next.js sert les pages et exécute les opérations sensibles côté serveur. Supabase fournit
l'authentification, la base PostgreSQL et le stockage des fichiers. La règle clé : **la base de données
vérifie elle-même les droits d'accès** (RLS, *Row Level Security*). Même en cas d'erreur dans
l'interface, un apprenant ne peut pas lire les résultats d'un autre.

## Procédure de mise en place

**Prérequis.**

| Élément | Version / choix |
|---|---|
| Environnement de développement | Node.js (version LTS), npm, Git, Visual Studio Code |
| Code source | Dépôt GitHub privé, branche `main` protégée |
| Base de données | Projet Supabase hébergé dans une région de l'Union européenne |
| Hébergement | Projet Vercel relié au dépôt GitHub, domaine personnalisé |

**Étape 1 — Initialiser le projet.** Création de l'application avec `npx create-next-app@latest`
(TypeScript, App Router), dépôt sur GitHub, protection de la branche `main` : toute modification passe
par une *pull request*.

**Étape 2 — Créer le projet Supabase.** Choix de la région européenne, récupération de l'adresse du
projet et des clés. Les clés sont placées dans des variables d'environnement, jamais dans le code :

```
NEXT_PUBLIC_SUPABASE_URL=https://<projet>.supabase.co
NEXT_PUBLIC_SUPABASE_ANON_KEY=<clé publique>
SUPABASE_SERVICE_ROLE_KEY=<clé de service, côté serveur uniquement>
```

**Étape 3 — Modéliser les données par migrations SQL.** Tables des certifications, des questions et de
leurs réponses, des sessions d'examen et des résultats, et des profils (apprenant, formateur,
administrateur). Chaque évolution du schéma est un fichier de migration versionné dans GitHub.

**Étape 4 — Sécuriser la base.** La RLS est activée sur chaque table, puis des politiques précisent qui
peut lire ou écrire quoi. Exemple pour les résultats :

```
alter table resultats enable row level security;
create policy "chacun lit ses resultats" on resultats
  for select using (auth.uid() = utilisateur_id);
```

**Étape 5 — Authentification.** Comptes par e-mail avec confirmation, double authentification (code
TOTP) obligatoire pour les formateurs et administrateurs.

**Étape 6 — Déployer sur Vercel.** Import du dépôt GitHub, saisie des variables d'environnement pour la
production et les préversions, ajout du domaine : le certificat HTTPS est fourni et renouvelé
automatiquement. Des en-têtes de sécurité (HSTS, protection contre l'intégration dans un cadre tiers)
sont déclarés dans la configuration de Next.js.

**Étape 7 — Mettre en place la chaîne de déploiement.**

![Chaîne de déploiement continu](docs/figures/stage-deploiement.png)

**Étape 8 — Migration proposée.** Pour remplacer l'application PHP : export des questions existantes et
import dans la nouvelle base ; tests complets sur une préversion avec un groupe d'apprenants ; bascule
du domaine. L'ancienne plateforme reste consultable pendant la transition, puis elle est arrêtée.

## Exploitation et éléments à surveiller

| Élément | Outil | Action |
|---|---|---|
| Erreurs de l'application | Journaux Vercel | Analyse après chaque mise en production |
| Sécurité de la base | Conseiller de sécurité de Supabase | Correction de toute table sans RLS |
| Sauvegarde | Sauvegardes Supabase et export régulier | Test de restauration périodique |
| Dépendances | Alertes de sécurité GitHub (Dependabot) | Mise à jour des bibliothèques vulnérables |
| Données personnelles | Revue périodique | Suppression des comptes inactifs, données minimales |

## Résultats

La nouvelle plateforme est déployée et fonctionne en production : chaque modification passe par une
relecture, une préversion de test et un déploiement automatique, avec retour arrière immédiat en cas de
problème. La sécurité ne dépend plus de chaque page mais de la base de données. Elle constitue la cible
proposée pour remplacer l'application PHP, et son architecture s'est révélée assez solide pour être
réutilisée dans les projets de RECERT : la plateforme de l'entreprise et l'application mobile en test
fermé.

# Bilan

| Bloc du titre ISRC | Ce que le stage m'a apporté |
|---|---|
| Concevoir une infrastructure sécurisée | Comparaison argumentée de trois architectures ; choix d'une solution adaptée à une petite structure |
| Déployer l'infrastructure | Déploiement continu avec GitHub et Vercel ; administration d'un tenant Microsoft 365 et de SharePoint |
| Sécuriser | Étiquettes de sensibilité et politiques Purview ; sécurité au niveau de la base (RLS) ; double authentification ; SC-900 |
| Manager la performance | Supervision des journaux, des sauvegardes et des dépendances |
| Gérer les nouveaux projets | Création de RECERT, application mobile, préparation du diagnostic pour la Cour suprême du Cameroun |

Ce stage m'a permis de passer de la théorie des certifications à la pratique : administrer un
environnement Microsoft 365 réel, protéger des données avec Purview, et concevoir puis exploiter une
plateforme complète en production. Il a aussi confirmé mon orientation : concilier architecture cloud,
sécurité des données et entrepreneuriat. Je remercie M. Yengo Rodrigue et l'équipe d'ARCHIA365 pour
leur confiance et leur accompagnement.
