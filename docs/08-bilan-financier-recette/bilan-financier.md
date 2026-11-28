# Bilan financier

## 1. Investissement initial (CAPEX)

| Poste | Détail | Coût estimé |
|---|---|---:|
| Réseau ([Lot A](../05-solutions/lot-a-architecture-reseau.md)) | Switches Cisco Catalyst 9300/9200 (2 sites), cluster FortiGate 200F HA (2 sites), câblage Cat 6A | 780 000 € |
| Sites temporaires ([Lot A](../05-solutions/lot-a-architecture-reseau.md)) | 3 kits prêts à l'emploi : FortiGate 40F avec modem 4G/5G, commutateur PoE, borne Wi-Fi | 30 000 € |
| Postes clients ([Lot B](../05-solutions/lot-b-postes-clients.md)) | 980 postes (≈ 600 clients légers, ≈ 320 PC Windows 11, ≈ 60 Mac) + infrastructure VDI (VMware Horizon) + impression gérée | 720 000 € |
| Virtualisation & stockage ([Lot 3](../05-solutions/lots-complementaires.md) + [Lot 1](../05-solutions/lots-complementaires.md)) | 4 hôtes ESXi, 2 baies SAN répliquées, Veeam Backup & Replication | 900 000 € |
| Sécurité ([Lot D/E/F](../05-solutions/)) | Bastion PAM, déploiement Purview/DLP, paramétrage IPS | 150 000 € |
| SOC ([Sentinel](../05-solutions/cybersecurity-framework-soc.md)) | Mise en œuvre, connecteurs, playbooks SOAR | 200 000 € |
| Licences Microsoft 365 E5 (980 utilisateurs, 1ʳᵉ année) | 57 €/utilisateur/mois × 980 × 12 mois | 670 320 € |
| Bases de données ([Lot 5](../05-solutions/lots-complementaires.md)) | Licences SQL Server 2022 Enterprise (Always On), migration Oracle 19c | 380 000 € |
| VOIP ([Lot 6](../05-solutions/lots-complementaires.md)) | Licences Teams Phone + SBC | 120 000 € |
| Prestations d'ingénierie MOM-TECH | Audit, conception, déploiement, recette — 4 ingénieurs × 6 mois | 480 000 € |
| Formation | Utilisateurs et équipes techniques internes | 90 000 € |
| **Sous-total** | | **4 520 320 €** |
| Marge pour aléas (cf. risque **P3**, [registre des risques](../03-gestion-de-projet/gestion-des-risques.md)) | 10 % | 452 032 € |
| **Total investissement (CAPEX)** | | **≈ 4 972 000 €** |

## 2. Facturation récurrente (OPEX — contrat de maintenance)

| Poste | Coût mensuel | Coût annuel |
|---|---:|---:|
| Licences Microsoft 365 E5 (run) | 55 860 € | 670 320 € |
| Maintenance réseau (support et abonnements Cisco/Fortinet) | 12 000 € | 144 000 € |
| Astreinte SOC 24/7 (MOM-TECH) | 35 000 € | 420 000 € |
| Contrat de maintenance infrastructure (préventive/corrective) | 18 000 € | 216 000 € |
| Sauvegarde et réplication (stockage cloud immuable) | 8 000 € | 96 000 € |
| Adobe Creative Cloud (≈ 60 utilisateurs des équipes de création) | 5 400 € | 64 800 € |
| **Total facturation mensuelle** | **≈ 134 260 €** | **≈ 1 611 120 €/an** |

## 3. Analyse au regard du budget contractuel

Le cahier des charges indique que Solaris dispose d'un **budget annuel de 12 000 000 €** destiné à la
maintenance de son système d'information (tous postes confondus).

- L'investissement initial (CAPEX, ≈ 5,0 M€) est un coût **ponctuel**, amorti sur la durée du projet
  (6 mois) et financé sur l'exercice budgétaire en cours.
- Le coût de fonctionnement récurrent (OPEX, ≈ 1,6 M€/an) représente environ **13 %** du budget annuel
  disponible, laissant une marge significative pour les autres postes de dépenses IT de Solaris
  (applicatifs métiers, autres projets, personnel interne).

Ce dimensionnement respecte l'exigence du cahier des charges de « diminution des coûts de
fonctionnement » : la rationalisation du parc, la mutualisation des éditeurs (socle Microsoft unique pour
la bureautique, l'identité et une large partie de la sécurité) et la fin des coûts cachés identifiés lors de
l'audit (partages « sauvages », matériel racheté en pure perte) génèrent une économie structurelle par
rapport à la situation antérieure, malgré l'investissement initial.

## 4. Gains de performance et économies attendues

Le cahier des charges (§3.1) demande de chiffrer les **gains de performance** : hausse de productivité,
délai réduit ou dysfonctionnement supprimé. Les valeurs ci-dessous sont des estimations établies à partir
de l'audit ; les sondes de supervision du [Lot H](../05-solutions/lot-h-monitoring-ticketing.md) les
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
