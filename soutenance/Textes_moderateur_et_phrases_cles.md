---
title: "Soutenance du 16 décembre 2026 : textes du modérateur et phrases clés"
subtitle: "Groupe 5 · MOM-TECH · Évolution et sécurisation du système d'information de Solaris"
---

# 1. Ouverture par le modérateur (environ 1 minute 30)

À lire calmement, en regardant le jury, avant d'afficher la diapositive 2.

> Mesdames et Messieurs les membres du jury, bonjour, et merci de nous recevoir.
>
> Je suis Julien Joël NGONO MESSI. J'assure aujourd'hui la modération de notre soutenance et le rôle de chef de
> projet au sein du groupe 5. Je vous présente mes collègues : ADJE Tchaffa Oladé Moïse, ingénieur réseaux et
> sécurité ; ABAYOMI Obachegoun Olabissi Majesté, ingénieur cybersécurité et SOC ; et WAFO Franklin Junior,
> ingénieur systèmes et déploiement.
>
> Nous intervenons pour le titre d'Ingénieur Systèmes, Réseaux et Cybersécurité. Notre sujet est l'évolution
> et la sécurisation du système d'information de Solaris, une entreprise d'écologie industrielle qui traite
> des déchets radioactifs, chimiques et médicaux, avec un siège à Paris et un site à Lyon. Nous l'abordons en
> tant que MOM-TECH, cabinet d'ingénierie en cybersécurité, cloud et intelligence artificielle.
>
> Notre présentation suit quatre temps : les acteurs du projet, le cahier des charges, les actions réalisées,
> puis la synthèse. Elle dure une trentaine de minutes et comprend deux démonstrations courtes : une maquette
> réseau dans Cisco Packet Tracer et la plateforme de gestion électronique des documents réalisée pour le
> lot F. Chacun d'entre nous présentera la partie qu'il a conduite. Nous serons ensuite à votre disposition
> pour vos questions.

# 2. Passages de parole

Répartition proposée selon le rôle de chacun dans l'équipe ; il suffit de changer les noms si vous en
décidez autrement. Le modérateur annonce chaque passage, puis la personne qui prend la parole commence par
une phrase d'accroche.

| Diapositives | Partie | Présentateur |
|---|---|---|
| 1 à 10 | Ouverture, acteurs, cahier des charges, gestion de projet | Julien Joël NGONO MESSI |
| 11 | Audit de l'existant | ABAYOMI Obachegoun Olabissi Majesté |
| 12 et 13 | Solutions, architecture cible et migration | ADJE Tchaffa Oladé Moïse |
| 14 à 20 | Maquette Packet Tracer, GED sécurisée et démonstration | Julien Joël NGONO MESSI |
| 21 à 23 | Bilan financier et recette | WAFO Franklin Junior |
| 24 et 25 | Conclusion et clôture | Julien Joël NGONO MESSI |

**Vers l'audit (diapositive 11)**

> « Avant de proposer quoi que ce soit, nous avons mesuré l'existant. ABAYOMI va vous présenter l'audit et ses
> vingt et un constats critiques. »

**Vers les solutions et l'architecture (diapositive 12)**

> « À partir de ces constats, nous avons conçu une architecture cible. ADJE vous présente les solutions retenues
> et le plan de migration. »

**Retour au modérateur pour la maquette (diapositive 14)**

> ADJE : « Pour vérifier cette architecture réseau en pratique, Julien Joël vous présente la maquette que nous
> avons construite. »

**Vers le bilan financier (diapositive 21)**

> « Après les réalisations techniques, voyons ce que coûte le projet et ce qui a été vérifié. WAFO vous présente
> le bilan financier et la recette. »

**Retour au modérateur pour la conclusion (diapositive 24)**

> WAFO : « Je laisse à Julien Joël le soin de conclure. »

# 3. Phrases clés par thème

À citer au fil de la présentation ou en réponse aux questions. Chaque phrase tient en une respiration.

## Le projet et le client

- « Solaris traite des données d'une confidentialité extrême : sûreté nucléaire, déchets dangereux, données
  de santé des hôpitaux clients. La sécurité n'est pas une option, c'est le cœur du cahier des charges. »
- « Le cahier des charges admet une gêne temporaire, mais jamais l'arrêt total d'un service. Toute notre
  migration a été construite autour de cette contrainte. »
- « Les lenteurs ne sont pas qu'un inconfort : elles poussent les utilisateurs vers la 4G et le FTP, donc hors
  de tout contrôle. Accélérer le réseau, c'est aussi le sécuriser. »

## L'audit

- « Vingt-neuf constats, dont vingt et un critiques : six pour le réseau, sept pour les systèmes, huit pour la
  cybersécurité. Ils se regroupent en trois axes : redondance, détection et continuité, protection des
  données. »
- « En audit, une panne du cœur de réseau arrêtait tout le siège. C'était notre premier point de défaillance
  unique, le constat R1. »

## L'architecture et la redondance

- « Il n'y a plus aucun point de défaillance unique : deux cœurs de réseau, deux pare-feu par site, deux accès
  Internet, une baie de stockage répliquée à Lyon. »
- « Les postes ne connaissent qu'une seule passerelle, l'adresse virtuelle HSRP. Si un cœur tombe, l'autre la
  reprend : la panne coûte six secondes, sans intervention. »
- « Nous avons limité le nombre d'éditeurs : Cisco et Fortinet pour le réseau, VMware et Veeam pour les
  serveurs, Microsoft 365 pour l'identité. Moins d'éditeurs, moins de failles d'intégration. »

## La maquette Packet Tracer

- « Nous ne sommes pas restés sur le papier : la maquette reprend exactement le plan d'adressage du dossier. »
- « Treize tests, treize conformes. Et surtout, la recette a trouvé onze anomalies, toutes corrigées : c'est
  précisément son rôle. »

## La sécurité et le SOC

- « Nous appliquons le principe du zero trust : être connecté au réseau interne ne donne aucune confiance
  implicite. Chaque accès est authentifié, autorisé et tracé. »
- « Le SOC repose sur Microsoft Sentinel : les alertes du pare-feu, des postes, de la messagerie et de la GED
  sont corrélées au même endroit. »
- « Les données de la plateforme radioactive ne quittent jamais les sites de Solaris, même pour la
  sauvegarde. »
- « La sauvegarde suit la règle 3-2-1-1 : trois copies, deux supports, une hors site et une immuable, que même
  un rançongiciel ne peut pas effacer. »

## La GED sécurisée

- « La sécurité n'est pas dans l'interface, elle est dans la base de données. Même si l'application avait un
  défaut, la base refuserait l'accès. »
- « Sans le code de double authentification, un agent ne lit rien, même en interrogeant directement la base. »
- « Le journal d'audit est immuable : aucune action ne peut être effacée, pas même par un administrateur, pas
  même avec la clé de service. »
- « Aucun fichier n'a de lien public permanent. Chaque ouverture passe par un contrôle des droits, qui produit
  un lien signé valable cinq minutes. Un lien recopié ou transféré devient inutilisable. »
- « La référence d'un document est attribuée par la base. Tenter de la falsifier ne sert à rien : elle est
  remplacée. »
- « Un document archivé est scellé par son empreinte SHA-256 : il n'est plus modifiable, même par un
  administrateur. Pour corriger, on crée une nouvelle version. »
- « La signature du Directeur général se vérifie par QR code sur une page publique, sans compte, et sans jamais
  révéler le contenu du document. »
- « Les documents naissent dans la GED : ils sont classés, référencés et tracés dès leur création, sans passer
  par un partage de fichiers. »

## Le coût et les gains

- « L'investissement est d'environ cinq millions d'euros, marge pour aléas comprise. Le fonctionnement coûte
  1,6 million par an, soit 13 % du budget annuel de 12 millions. »
- « Le gain le plus concret : en supprimant les lenteurs du matin, on rend environ 28 700 heures de travail par
  an, soit dix-huit équivalents temps plein. »

## La méthode et le changement

- « Nous avons suivi ITIL v4, imposé par le cahier des charges, avec des itérations de deux semaines pendant
  le déploiement. »
- « Les équipes informatiques de Solaris craignaient le projet. Nous les avons associées dès l'audit, formées,
  et aucun poste n'est supprimé. »
- « L'échec de 2018 nous a servi de leçon : aucun déploiement ne passe sans un groupe pilote et un test de
  compatibilité de chaque application. »

## Les limites, avec honnêteté

- « La maquette simplifie : un pare-feu par site et un tunnel sans chiffrement. Le dossier décrit la version
  complète, avec le cluster de pare-feu et le VPN IPsec redondant. »
- « La GED de démonstration est hébergée dans le cloud ; en production, elle est prévue sur le cluster de
  Solaris, dans ses propres locaux. »

# 4. Séance de questions : le rôle du modérateur

**Ouvrir les questions**

> « Merci de votre attention. Nous sommes maintenant à votre disposition pour répondre à vos questions. »

**Distribuer la parole** : le modérateur écoute la question, puis l'oriente vers le bon interlocuteur.

| Thème de la question | Qui répond |
|---|---|
| Réseau, VLAN, HSRP, pare-feu, VPN, maquette | ADJE, ou Julien Joël pour la maquette |
| SOC, SIEM, EDR, RGPD, NIS2, audit de sécurité | ABAYOMI |
| Postes, Microsoft 365, déploiements, supervision, budget | WAFO |
| GED, gestion de projet, ITIL, risques, PRA/PCA | Julien Joël |

> « C'est une question qui relève du réseau ; ADJE va vous répondre. »
>
> « Je complète la réponse de mon collègue sur un point… »

**Quand la réponse n'est pas connue**

> « Nous ne l'avons pas traité dans le périmètre de ce dossier. Voici comment nous l'aborderions : … »

**Quand une question demande une démonstration**

> « Je peux vous le montrer directement sur la plateforme, cela prend moins d'une minute. »

**Gérer le temps** : si une réponse s'allonge, le modérateur intervient avec courtoisie.

> « Pour laisser la place à vos autres questions, nous pouvons détailler ce point à l'issue de la séance. »

# 5. Clôture par le modérateur (environ 30 secondes)

> « Pour conclure : nous avons répondu aux vingt et un constats critiques de l'audit, sans jamais arrêter
> totalement un service, dans le budget fixé, et nous l'avons vérifié par une maquette réseau et une GED
> réellement déployée.
>
> Au nom du groupe 5, je vous remercie pour votre attention et pour vos questions. »
