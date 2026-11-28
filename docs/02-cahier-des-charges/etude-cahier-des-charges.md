# Étude du cahier des charges et évaluation du besoin

> Analyse du [cahier des charges Solaris](cahier-des-charges-solaris.md) par MOM-TECH, préalable à
> toute proposition de solution. Cette étude structure les besoins exprimés par domaine, formalise les
> contraintes à respecter et fixe la méthode d'audit qui sera mise en œuvre (cf. [audit de l'existant](../04-audit-existant/)).

## 1. Synthèse des objectifs du projet

| Objectif | Traduction opérationnelle |
|---|---|
| Fiabiliser le SI | Redondance réseau et serveurs, fin des pertes de fichiers, PRA/PCA formalisé |
| Protéger des données très sensibles | Classification des données, chiffrement, contrôle des accès, SOC/SIEM, conformité RGPD et sûreté nucléaire |
| Gagner en performance | Supprimer les lenteurs au démarrage et dans la journée, rétablir les applications qui ne répondent plus |
| Réduire les coûts de fonctionnement | Rationaliser serveurs, licences et parc ; supprimer les coûts cachés (partages « sauvages », matériel acheté en pure perte) |
| Faire face aux crises | Mobilité sur le terrain, déploiement rapide de sites temporaires ou fixes |
| Accompagner le changement | Associer les équipes informatiques internes, former les utilisateurs, requalifier sans supprimer de postes |

## 2. Analyse des dysfonctionnements décrits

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

## 3. Synthèse des besoins par domaine

### 3.1 Besoins réseau

- Fiabiliser et dimensionner la liaison inter-sites, aujourd'hui un VPN dont les lenteurs poussent les
  utilisateurs vers la 4G.
- Redonder un réseau à trois niveaux faiblement redondant ; porter les liens de terminaison de
  100 Mbit/s à 1 Gbit/s.
- Segmenter le réseau (VLAN, DMZ) pour isoler les données des plateformes sensibles.
- Offrir des accès distants sécurisés pour la mobilité sur le terrain et les sites temporaires.

### 3.2 Besoins système

- Remplacer les systèmes obsolètes : Windows 8, Office 2007/2016/2011 et OpenOffice, Internet
  Explorer 7 et 9, Exchange 2013, SQL Server 2012.
- Fiabiliser le stockage (baie unique) et la sauvegarde (bandes conservées au sous-sol du siège).
- Inventorier, documenter puis rationaliser les serveurs (une dizaine de serveurs rack, anciens serveurs
  de Lyon, serveur d'impression, serveur de fax).
- Unifier le déploiement des postes PC et Mac, en tenant compte des outils Apple et Adobe de création.
- Garantir la continuité de **SolarisAid** (intranet et CRM) et des applications de gestion sur Oracle
  (gestion des clients, finance, demandes, plannings, paye).

### 3.3 Besoins en cybersécurité

- Classer et protéger les données selon leur sensibilité : nucléaire, déchets dangereux, santé, secret
  industriel, données personnelles.
- Gérer les identités et les accès avec une authentification forte.
- Détecter et traiter les incidents : SOC, SIEM, antivirus centralisé, prévention d'intrusion.
- Formaliser la politique de sécurité, le plan de gestion de crise cyber et le PRA/PCA.
- Réaliser un **audit de sécurité après la mise en place de l'infrastructure** (exigence du cahier des
  charges).

## 4. Contraintes identifiées

| Type | Contrainte |
|---|---|
| Réglementaire | RGPD et CNIL ; sûreté et sécurité nucléaires ; traçabilité des déchets dangereux ; secret des affaires ; directive NIS2 |
| Méthodologique | Démarche ITIL v4 obligatoire ; équipe projet en 2 sous-équipes (Architecture Système, Réseau & Sécurité) ; instance de pilotage nommée |
| Organisationnelle | Deux sites (Paris, Lyon), ≈ 980 utilisateurs ; équipes informatiques internes réticentes ; aucune suppression de poste |
| Financière | Budget annuel de 12 M€ pour la maintenance du SI ; objectif de baisse des coûts de fonctionnement |
| Opérationnelle | Gêne temporaire admise, mais ni arrêt total d'un service, ni incapacité partielle durable de l'ensemble des services |
| Applicative | Applicatifs métiers hors maintenance (pris en charge par leurs éditeurs), mais leur infrastructure d'hébergement est dans le périmètre |
| Justification | Toutes les technologies retenues doivent être justifiées |

## 5. Méthode et mise en place de l'audit

Conformément à la démarche ITIL v4, MOM-TECH engage un audit structuré en trois volets, menés en
parallèle par les deux sous-équipes projet :

1. **Audit réseau** (Équipe Réseau & Sécurité) : architecture, équipements, segmentation, liaison VPN,
   mesures de charge et de latence.
2. **Audit systèmes** (Équipe Architecture Système) : inventaire des serveurs, des services (AD, DNS,
   DHCP, messagerie, fichiers, impression, fax), des postes PC et Mac, des sauvegardes.
3. **Audit cybersécurité** (transverse) : politiques de sécurité, accès, exposition, conformité, selon le
   chapitre 5 du cahier des charges.

Chaque volet suit la même méthode en quatre étapes : **inventaire exhaustif** → **entretiens avec les
parties prenantes** (DSI, direction QSE, responsables de plateforme, utilisateurs représentatifs des
deux sites) → **analyse des écarts** par rapport aux exigences du cahier des charges → **restitution
structurée** (constats, risques, recommandations).

## 6. Résultats attendus, délais et évaluation

- **Résultats attendus** : diagnostic global, architecture cible justifiée, plan de migration sans arrêt
  total de service, description des coûts, des délais et des **gains de performance** (productivité,
  délais réduits ou dysfonctionnements supprimés, conformément au §3.1 du cahier des charges).
- **Délais** : planning détaillé dans le diagramme de Gantt (cf. [gestion de projet](../03-gestion-de-projet/)).
- **Évaluation** : recette contractuelle lot par lot (cf. [Recette](../08-bilan-financier-recette/)),
  validée par la DSI de Solaris, suivie de l'audit de sécurité demandé par le cahier des charges.
