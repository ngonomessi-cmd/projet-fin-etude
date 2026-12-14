---
title: "Préparation de la soutenance : gestion de projet"
subtitle: "Partie de Julien Joël NGONO MESSI · dossier du groupe 5, chapitre 3 (pages 17 à 34)"
---

# 1. Ton périmètre

Le dossier (tableau 4, page 12) te donne : **pilotage global, PBS, WBS, OBS, RACI**, ainsi que les serveurs, la
virtualisation, le PRA/PCA et le lot F. Cette fiche couvre la gestion de projet, c'est-à-dire tout le chapitre 3.

| Élément | Où dans le dossier |
|---|---|
| Instance de pilotage (COPIL) et indicateurs de suivi | 3.1, page 17 (tableau 8) |
| PBS | 3.2, page 18 (figure 3, tableau 9) |
| WBS | 3.3, page 20 (figure 4) |
| OBS | 3.4, page 21 (figure 5, tableau 10) |
| Matrice RACI | 3.5, pages 22 et 23 (tableau 11) |
| Registre et matrice des risques | 3.6, pages 23 à 25 (tableaux 12 et 13, figure 6) |
| Gantt, planning et ressources humaines | 3.7, pages 25 à 29 (tableaux 14 à 16, figure 7) |
| Démarche ITIL v4 | 3.8, pages 29 et 30 |
| Accompagnement des populations impactées | 3.9, pages 30 à 32 |
| Plan de formation | 3.10, pages 32 et 33 |
| Veille technologique | 3.11, pages 33 et 34 |

# 2. Les définitions à dire en une phrase

| Terme | Ta phrase |
|---|---|
| **PBS** (Product Breakdown Structure) | « Le PBS découpe le projet en **livrables**, ce que nous devons produire, sans se soucier de l'ordre. » |
| **WBS** (Work Breakdown Structure) | « Le WBS découpe le projet en **travaux**, ce que nous devons faire, organisés en phases successives. » |
| **OBS** (Organizational Breakdown Structure) | « L'OBS dit **qui** porte chaque famille de tâches, côté Solaris et côté MOM-TECH. » |
| **RACI** | « Pour chaque tâche : qui **réalise** (R), qui **approuve** (A, un seul), qui est **consulté** (C) et qui est **informé** (I). » |
| **Criticité** | « Impact multiplié par probabilité, sur une échelle de 1 à 25. » |
| **Criticité résiduelle** | « La criticité qui reste une fois l'action de mitigation appliquée. » |
| **Jalon** | « Un point de passage daté où le COPIL décide de continuer ou non (Go/No-Go). » |
| **Lien fin-début** | « Une tâche ne commence que lorsque la précédente est terminée. » |
| **COPIL** | « Le comité de pilotage mensuel qui valide les livrables, arbitre les risques et autorise le passage de phase. » |
| **ITIL v4** | « Le référentiel de bonnes pratiques de gestion des services informatiques, imposé par le cahier des charges. » |

**Le trio à ne jamais confondre :** le PBS répond à « quoi produire », le WBS à « quoi faire », l'OBS à « qui
s'en charge ». Le RACI croise le WBS et l'OBS.

# 3. L'essentiel à retenir

## Pilotage (3.1, page 17)

- **COPIL mensuel.** Côté Solaris : le DSI (sponsor), le RSSI et un représentant de la direction QSE. Côté
  MOM-TECH : le chef de projet et les deux responsables de sous-équipe.
- Il valide les livrables, arbitre les risques et autorise le passage à la phase suivante (**Go/No-Go**).
- **Méthode mixte :** six phases validées en COPIL (cadre ITIL) et, pendant le déploiement, des **itérations
  agiles de deux semaines** avec une réunion quotidienne courte et une revue avec les référents de Solaris.
- **Cinq indicateurs :** avancement d'au moins 95 % à chaque jalon (hebdomadaire) ; 100 % des constats
  critiques traités avant la recette ; aucun arrêt total d'un service ; écart de budget de 5 % au plus
  (mensuel) ; zéro incident de sécurité majeur.

## PBS (3.2, page 18) : sept branches de livrables

Cadrage et documents de gestion de projet · rapports d'audit · architecture cible et schémas · infrastructure
déployée · dispositif de sécurité (SOC, PRA/PCA, GED, MFA) · dossiers de recette et PV · bilan financier et
contrat de maintenance.

## WBS (3.3, page 20) : six phases

Pilotage → Audit → Conception → Planification → Déploiement → Tests, recette et finalisation. Chaque phase est
subdivisée par thème (réseau, systèmes, cybersécurité) quand c'est utile.

## OBS (3.4, page 21)

Le chef de projet porte le pilotage, la GED (lot F) et la recette. La conformité est portée par la direction
QSE et le RSSI côté Solaris, par l'ingénieur cybersécurité côté MOM-TECH. La formation est portée par la DRH
côté Solaris.

## RACI (3.5, pages 22 et 23)

- Sept acteurs en colonnes : DSI, RSSI, chef de projet, trois ingénieurs, fournisseurs.
- Les livrables de pilotage : le chef de projet **réalise**, le DSI **approuve**.
- Les livrables techniques : l'ingénieur concerné **réalise**, le chef de projet **approuve**.

## Risques (3.6, pages 23 à 25)

- **Douze risques** (P1 à P12), notés de 1 à 5 en impact et en probabilité.
- **Trois risques à 12 ou plus** avant mitigation :

| Risque | Criticité | Mitigation | Résiduelle |
|---|---|---|---|
| **P5** Incompatibilité de SolarisAid avec la nouvelle infrastructure | **15** (5 × 3) | Environnement de test dédié, tests avant la production, éditeur associé | 6 |
| **P4** Résistance au changement des équipes internes | 12 (3 × 4) | Communication dès le lancement, association à l'audit et aux tests, formation | 3 |
| **P1** Retard de livraison du matériel | 12 (4 × 3) | Commandes anticipées dès la fin de la conception, stock tampon | 4 |

- **P3**, le dépassement de budget, est couvert par une **marge de 10 %** pour aléas (environ 452 000 €).

## Gantt et ressources (3.7, pages 25 à 29)

- **26 semaines**, du **5 janvier au 26 juin 2026** ; **25 tâches** ; liens **fin-début** ; **quatre jalons** :
  lancement, validation de l'architecture en COPIL, signature du PV de recette, clôture.

| Phase | Durée | Dates |
|---|---|---|
| 1. Pilotage | 10 jours | 5 au 16 janvier |
| 2. Audit | 15 jours | 19 janvier au 6 février |
| 3. Conception | 20 jours | 9 février au 6 mars |
| 4. Planification | 15 jours | 9 au 27 mars |
| 5. Déploiement | **45 jours** | 30 mars au 29 mai |
| 6. Tests, recette et finalisation | 20 jours | 1er au 26 juin |

- Total : 125 jours ouvrés, soit 25 semaines de travail sur un calendrier de 26 semaines.
- **Le déploiement est la phase la plus chargée** : les quatre ingénieurs y travaillent en parallèle. La
  cybersécurité démarre le 20 avril, une fois l'infrastructure en place. C'est le point de vigilance du risque
  P2 (indisponibilité d'un membre clé).
- **La GED (lot F)** : conception 10 jours en février, réalisation **30 jours** du 30 mars au 8 mai, menée en
  parallèle du reste. Tu en es le responsable.
- **Charge :** chef de projet 100 %, cybersécurité 95 %, réseaux 90 %, systèmes 90 %.
- **Coût :** prestations MOM-TECH 480 000 € pour 4 ingénieurs pendant 6 mois, soit environ 960 € par jour et
  par ingénieur.

## ITIL v4 (3.8, pages 29 et 30)

- **Quatre dimensions :** organisations et personnes ; information et technologie ; partenaires et
  fournisseurs ; flux de valeur et processus.
- **La chaîne de valeur** compte six activités : Plan, Improve, Engage, Design & Transition, Obtain/Build,
  Deliver & Support.
- **Sept principes directeurs :** se concentrer sur la valeur ; partir de l'existant ; progresser par
  itérations avec retour d'expérience ; collaborer et favoriser la visibilité ; penser de façon globale ;
  rester simple et pratique ; optimiser et automatiser.
- **Cinq pratiques clés :** gestion des changements, sécurité de l'information, continuité des services,
  niveaux de service, amélioration continue.

## Accompagnement (3.9) et formation (3.10)

- **Les leçons de 2018 :** des postes neufs remisés parce que non testés, et des utilisateurs habitués à
  contourner l'informatique (4G, FTP, partage de Lyon).
- **Quatre principes :** associer avant d'imposer ; expliquer le pourquoi ; ne jamais laisser un utilisateur
  sans solution ; mesurer l'adoption.
- **Le dispositif :**
  - **environ 25 référents**, un par service ;
  - **environ 40 utilisateurs pilotes** ;
  - une lettre d'information toutes les deux semaines ;
  - des permanences le jour de chaque bascule ;
  - un questionnaire de cinq questions après chaque vague.
- **L'équipe informatique de Solaris :** elle déploie en binôme avec MOM-TECH, coécrit les procédures, et
  garde le support de proximité. Aucun poste n'est supprimé.
- **Formation : 90 000 €.**
  - Sessions courtes de 1 à 2 heures, groupes de 8 à 12 personnes.
  - Objectifs : 95 % des utilisateurs formés avant leur bascule, satisfaction de 4 sur 5, baisse des tickets
    « comment faire ».

## Veille (3.11)

Cinq domaines, un responsable chacun ; **toi : l'intelligence artificielle**. Livrables : une alerte immédiate
en cas de faille critique, une note trimestrielle, une revue annuelle de la feuille de route.

# 4. Questions probables du jury

## Sur les outils

**« Quelle différence entre PBS et WBS ? »**
Le PBS liste ce que nous livrons : rapports, architecture, infrastructure, PV. Le WBS liste les travaux pour y
arriver, dans l'ordre des phases. Un même livrable du PBS, l'infrastructure déployée par exemple, correspond à
plusieurs tâches du WBS.

**« À quoi sert l'OBS si vous avez déjà le RACI ? »**
L'OBS donne la vue d'ensemble : qui porte chaque grand domaine. Le RACI descend au niveau de chaque tâche, avec
le rôle exact de chacun.

**« Pourquoi un seul A par tâche ? »**
Pour qu'il y ait toujours une seule personne qui rend des comptes. Deux approbateurs, c'est le risque que
chacun compte sur l'autre.

**« Qui approuve les livrables techniques ? »**
Le chef de projet. Les livrables de pilotage et la recette sont approuvés par le DSI de Solaris, qui est le
sponsor.

## Sur les risques

**« Quel est votre risque le plus critique ? »**
P5, l'incompatibilité de SolarisAid avec la nouvelle infrastructure : criticité 15 (impact 5, probabilité 3).
Nous la ramenons à 6 avec un environnement de test isolé, des tests de compatibilité avant toute production,
et l'éditeur associé. C'est la leçon de 2018.

**« Comment avez-vous noté les risques ? »**
Impact et probabilité de 1 à 5, criticité égale au produit, sur 25. Le seuil d'attention est fixé à 12.

**« Quelle différence entre un risque projet et un constat d'audit ? »**
Le constat d'audit décrit l'état du SI de Solaris, comme le cœur de réseau unique. Le risque projet porte sur
la conduite du projet : délais, budget, équipe, conduite du changement.

**« Comment suivez-vous les risques pendant le projet ? »**
Le registre est revu à chaque COPIL. Chaque risque a un porteur nommé, et les priorités des itérations sont
ajustées selon les risques remontés.

## Sur le planning

**« Quelle est la phase la plus risquée ? »**
Le déploiement : 45 jours, les quatre ingénieurs en parallèle. C'est là que nous avons placé le plus de
précautions : bascules hors heures ouvrées, retour arrière testé, itérations de deux semaines.

**« Quel est le chemin critique ? »**
La chaîne pilotage, audit, conception, validation en COPIL, planification, déploiement réseau et systèmes,
cybersécurité, migration de SolarisAid, tests, PV de recette. Un retard sur la migration de SolarisAid repousse
directement la recette. La GED est menée en parallèle et a de la marge.

**« Pourquoi la cybersécurité commence-t-elle après le réseau ? »**
Parce qu'elle s'appuie sur l'infrastructure cible. On ne peut pas brancher le SOC ou l'EDR sur des équipements
qui ne sont pas encore installés. D'où le démarrage le 20 avril, trois semaines après le réseau.

**« 26 semaines, n'est-ce pas trop court pour 980 utilisateurs ? »**
C'est tenable parce que le déploiement se fait par vagues, avec un groupe pilote, et que l'équipe informatique
de Solaris travaille en binôme avec nous. La marge de 10 % et le suivi hebdomadaire de l'avancement servent à
détecter un glissement tôt.

**« Comment gérez-vous la charge de l'équipe ? »**
Le chef de projet est à 100 %, les ingénieurs entre 90 et 95 %. Le pic de charge est en déploiement. Contre le
risque P2, l'indisponibilité d'un membre, nous avons documenté en continu et doublé les compétences entre les
deux sous-équipes.

## Sur ITIL et la méthode

**« Pourquoi ITIL v4 et pas v3 ? »**
Le cahier des charges l'impose. ITIL v4 raisonne en chaîne de valeur et en principes, plus souple que les
processus séquentiels de la v3, ce qui nous permet d'intégrer des itérations agiles.

**« ITIL et agile, ce n'est pas contradictoire ? »**
Non : ITIL fixe le cadre (phases, COPIL, gestion des changements), l'agile organise le travail à l'intérieur du
déploiement. Un des principes d'ITIL v4 est justement de progresser par itérations.

**« Citez les quatre dimensions d'ITIL v4. »**
Organisations et personnes ; information et technologie ; partenaires et fournisseurs ; flux de valeur et
processus.

**« Quelle pratique ITIL est la plus importante pour vous ? »**
La gestion des changements : chaque intervention en production est documentée, validée en COPIL et a un plan de
retour arrière. C'est ce qui garantit qu'aucun service n'est arrêté totalement.

## Sur l'accompagnement

**« Comment évitez-vous un nouvel échec comme en 2018 ? »**
Un groupe pilote d'environ 40 utilisateurs teste chaque nouveauté une itération avant les autres, et chaque
application métier est testée avant la généralisation. Les postes de 2018 sont réemployés quand c'est possible.

**« L'équipe informatique de Solaris craint pour ses postes. Que leur dites-vous ? »**
Aucun poste n'est supprimé. Ils déploient avec nous en binôme, écrivent les procédures avec nous, et gardent le
support de proximité dans le contrat de maintenance. Ils reçoivent des formations certifiantes.

**« Comment mesurez-vous que les utilisateurs ont adopté le nouveau SI ? »**
Pas seulement par le déploiement : taux d'activation de la double authentification, fichiers encore hors
OneDrive, tickets liés au changement, satisfaction après chaque vague.

# 5. Les points faibles à connaître (et ta réponse)

Un jury attentif peut les relever. Ne les annonce pas toi-même, mais prépare la réponse.

**1. Certaines lignes du RACI n'ont pas de A** (page 23) : consultation des fournisseurs, plan de migration,
commande du matériel, formation des utilisateurs, documentation. Et la ligne « choix des prestataires » a un A
sans R.

> « Pour ces tâches internes à MOM-TECH, le chef de projet réalise et approuve : il aurait fallu écrire R/A.
> Le choix des prestataires est préparé par le chef de projet avec les ingénieurs consultés, puis présenté en
> COPIL. »

**2. La commande et la livraison du matériel ne durent que 2 jours** dans le Gantt (26 et 27 mars).

> « Les deux jours correspondent à la réception et au contrôle. Les commandes sont passées dès la fin de la
> conception, c'est la mitigation du risque P1, avec un stock tampon pour les équipements critiques. »

**3. L'échelle d'évaluation prévoit une colonne « détection »**, mais la criticité ne l'utilise pas (impact ×
probabilité seulement).

> « La détection sert à juger qu'un risque se voit venir ou pas. Dans une démarche AMDEC complète, on la
> multiplierait aussi ; nous avons gardé la matrice impact × probabilité, plus lisible pour le COPIL. »

**4. Le tableau ITIL associe les phases à cinq activités** de la chaîne de valeur, alors qu'elle en compte six :
« Improve » n'est rattachée à aucune phase.

> « L'amélioration continue est transversale : elle intervient à chaque revue d'itération et à la revue de fin
> de projet, c'est pourquoi elle figure dans les pratiques clés plutôt que sur une seule phase. »

**5. Le titre « Ingénieur Systèmes & Virtualisation »** du RACI et du Gantt ne correspond pas exactement au
titre « Ingénieur Systèmes & Déploiement » du tableau d'équipe.

> « C'est le même rôle : l'ingénieur systèmes, chargé des serveurs, de la virtualisation et du déploiement des
> postes. »

# 6. Ce qu'il faut savoir dire sans regarder

1. « PBS : quoi produire. WBS : quoi faire. OBS : qui. RACI : le rôle de chacun, tâche par tâche. »
2. « 26 semaines, du 5 janvier au 26 juin 2026, six phases, 25 tâches, quatre jalons. »
3. « Le déploiement : 45 jours, le pic de charge, les quatre ingénieurs en parallèle. »
4. « Risque principal : P5, SolarisAid, criticité 15 ramenée à 6. »
5. « COPIL mensuel, Go/No-Go à chaque phase, DSI sponsor. »
6. « ITIL v4 pour le cadre, itérations agiles de deux semaines pendant le déploiement. »
7. « 25 référents, 40 pilotes, 90 000 € de formation, aucun poste supprimé. »
