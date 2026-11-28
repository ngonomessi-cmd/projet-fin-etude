---
title: "Fiche de révision — soutenance ISRC du 16 décembre 2026"
subtitle: "KHS Bank / MOM-TECH — ce qu'il faut maîtriser, compétence par compétence"
---

# 1. Le projet en 30 secondes

KHS Bank, banque de 920 collaborateurs (780 à Paris, 140 à Lyon), a un SI vieillissant (Windows 8,
Exchange 2013, SQL Server 2012, un seul cœur de réseau, un seul VPN) sous forte contrainte réglementaire
(ACPR, DSP2, PCI-DSS, RGPD). MOM-TECH, 4 ingénieurs en deux sous-équipes (Architecture Système ;
Réseau & Sécurité), audite l'existant, conçoit une architecture sans point de défaillance unique et migre
en 7 étapes de coexistence, **sans interruption des services bancaires**, en suivant ITIL v4.

> Le cahier des charges KHS Bank est **adapté du modèle Solaris** fourni par l'école. Le modèle le prévoit
> lui-même (§1.1 : « valeur de modèle […] se doit d'être adapté aux circonstances locales ») : mêmes
> lots A à J et 1 à 6, mêmes deux sous-équipes, ITIL v4, deux sites Paris/Lyon.

# 2. Les chiffres à connaître par cœur

| Sujet | Chiffre |
|---|---|
| Utilisateurs | 920 (780 Paris + 140 Lyon) — budget SI annuel 14 M€ |
| Durée du projet | 26 semaines, du 5 janvier au 26 juin 2026, 6 phases |
| Audit | 23 constats, dont **17 de criticité élevée** (5 réseau, 6 systèmes, 6 cybersécurité) |
| Investissement (CAPEX) | ≈ 4,8 M€, dont 10 % de marge pour aléas |
| Fonctionnement (OPEX) | ≈ 1,5 M€/an, soit ≈ 11 % du budget annuel |
| Plus gros postes | Virtualisation et stockage 900 k€ · réseau 780 k€ · postes 650 k€ · M365 E5 629 k€ · SOC 24/7 420 k€/an |
| PRA/PCA | KHS-Core : RPO 15 min, RTO 1 h · AD/DNS/DHCP : 15 min / 30 min · réseau : RTO 0 |
| Sauvegarde | Règle 3-2-1-1 (3 copies, 2 supports, 1 hors site, 1 immuable) |
| Risques majeurs | P5 incompatibilité KHS-Core (15) · P4 résistance au changement (12) · P1 retard matériel (12) |
| Maquette Packet Tracer | 20 équipements, 13/13 tests conformes, **bascule HSRP en 6 s**, 11 anomalies corrigées |
| GED (Lot F) | 6 rôles, MFA TOTP obligatoire, sécurité appliquée par la base (RLS), journal d'audit immuable |

# 3. Compétence par compétence : ce que le jury cherche, ce que vous dites

La grille du jury indique, pour chaque compétence, l'élément du dossier qu'il va vérifier. Coefficients :
**BC02 = 5**, **BC03 = 4**, BC01 = 2, BC04 = 1, BC05 = 1. Les blocs 2 et 3 pèsent 9 sur 13 : c'est là
qu'il faut être le plus solide.

## BC01 — Concevoir l'infrastructure (coef. 2)

| Comp. | Le jury vérifie | Votre réponse (où c'est dans le dossier) |
|---|---|---|
| C01 | Méthode d'audit | Inventaire exhaustif → entretiens (Resp. Infra, RSSI, panel d'utilisateurs) → analyse des écarts → restitution. Trois volets : réseau, systèmes, cybersécurité (partie 4) |
| C02 | Analyse de l'audit | Matrice de criticité, 17 constats élevés, trois axes : redondance, détection/continuité, protection des données |
| C03 | Besoins et choix des ressources | Local (cluster VMware 2 sites), cloud (M365, sauvegarde immuable), hybride (Entra ID Connect) |
| C04 | Besoins des utilisateurs | Profils : métiers sensibles (conseillers, back-office, ≈ 600) en client léger VDI ; fonctions support et nomades (≈ 320) en client lourd chiffré BitLocker (Lot B) |
| C05 | Conformité, RGPD, ITIL, RSE | RGPD/ACPR/DSP2/PCI-DSS dans chaque lot, ANSSI, ITIL v4 (4 dimensions, chaîne de valeur), RSE et accessibilité (§ 4) |
| C06 | HA et budget | Aucun point de défaillance unique : stack Catalyst, FortiGate en HA, double FAI, cluster VMware. Budget tenu (11 % du budget annuel) |

## BC02 — Déployer l'infrastructure (coef. 5)

| Comp. | Le jury vérifie | Votre réponse |
|---|---|---|
| C07 | HA réseau, VLAN, routage inter-VLAN, STP, stack | Cœurs N3 en redondance, VLAN par usage (10 bureautique, 20 KHS-Core, 30 serveurs, 40 invités, 50 voix, 99 administration), routage inter-VLAN sur le cœur, Rapid-PVST + PortFast + BPDU Guard (procédure partie 9). **Preuve : maquette, HSRP en 6 s** |
| C08 | PRA/PCA, cluster de basculement | Cluster vSphere HA/DRS réparti Paris/Lyon, SQL Server Always On pour KHS-Core, Lyon devient site de secours actif |
| C09 | Risques et monitoring | Registre des risques (probabilité × impact), supervision PRTG/Zabbix avec seuils d'alerte (partie 7, « éléments à surveiller »), dimensionnement des serveurs |
| C10 | Outil de déploiement, compatibilité | Intune + WSUS (Lot J), tests de compatibilité KHS-Core en préproduction (risque P5), migration en 7 étapes avec retour arrière |

## BC03 — Sécuriser (coef. 4)

| Comp. | Le jury vérifie | Votre réponse |
|---|---|---|
| C11 | SIEM, SOC, règles de pare-feu | Microsoft Sentinel (SIEM/SOAR, UEBA), SOC 24/7, règles FortiGate, segmentation |
| C12 | Simulation d'attaque, IDS/IPS, PSSI, bascule | Simulations d'incident et exercices de crise semestriels, pentest externe annuel (ANSSI), IPS FortiGate, PSSI, plan de cyber-crise |
| C13 | AV, IDS/IPS, SIEM, zones | Defender for Endpoint (EDR/XDR), IPS, Sentinel ; zones : DMZ, VLAN bancaire isolé, invités isolés (preuve PT04) |
| C14-15 | Accès distants | Entra ID Application Proxy et accès conditionnel avec MFA, VPN IPsec redondant entre sites (double FAI). Télétravail : § 4 |
| C16 | PSSI, MFA, IAM, AD | MFA Conditional Access (DSP2), Entra ID hybride, PIM pour les comptes à privilèges, Defender for Office 365 contre le phishing |
| C17 | CNIL, RGPD, droits d'accès | Classification et DLP Purview, GED avec droits par rôle et département, archivage scellé |
| C18 | ACL, chiffrement | ACL inter-VLAN, BitLocker, TLS, URL signées de 5 min dans la GED, sauvegarde immuable |

## BC04 — Performance (coef. 1)

| Comp. | Le jury vérifie | Votre réponse |
|---|---|---|
| C19-20 | Seuils, SNMP | PRTG/Zabbix via SNMP (configuré dans la procédure du cœur), tableau des seuils d'alerte |
| C21 | Automatisation | Playbooks SOAR Sentinel, déploiements Intune automatisés |
| C22 | Charge, QoS | QoS sur le VLAN voix, supervision de la charge, VLSM dimensionné avec marge |
| C23 | Axes d'amélioration | Perspectives : IA anti-fraude, cloud souverain, SSO de la GED |
| C24 | Gantt, risques, équipe | Gantt avec ressources par rôle, RACI, registre des risques, COPIL |

## BC05 — Nouveaux projets (coef. 1)

| Comp. | Le jury vérifie | Votre réponse |
|---|---|---|
| C25 | Gestion de projet | PBS, WBS, OBS, RACI, Gantt |
| C26 | SLA | SLA du contrat de maintenance, RPO/RTO par service |
| C27 | Faisabilité, budget | Audit + étude du cahier des charges + bilan financier |
| C28 | Maintenance | Contrat de maintenance préventive et corrective, OPEX ≈ 1,5 M€/an |
| C29-30 | Formation, transfert de compétences | Plan de formation (utilisateurs + équipes internes, 90 k€), référents désignés, réponse au risque P4 |
| C31 | Anglais technique | **Épreuve écrite à part** : compte-rendu de veille à partir de sources anglophones |

# 4. Les sujets ajoutés au dossier : à savoir présenter

Ces sujets, cités par la grille, ont été ajoutés au dossier. Sachez dire où ils se trouvent.

| Sujet | Où | L'essentiel |
|---|---|---|
| **RSE / Green IT** (titre du BC01, C05) | Partie 5, « Exigences transverses » | Consolidation sur 4 hôtes ESXi (veille DPM la nuit), VDI qui allonge la vie des postes, réemploi puis recyclage DEEE avec destruction certifiée des disques, stratégies d'alimentation Intune, indicateur kWh par utilisateur, critères environnementaux dans les achats |
| **Accessibilité / handicap** (C03, C05, C24, C30) | Partie 5, « Exigences transverses » | Outils natifs Windows 11 et M365 (Narrateur, sous-titres Teams, vérificateur Office), postes adaptés recensés et testés, RGAA pour la GED et les applications web, formations en petits groupes, référent handicap associé |
| **Télétravail et nomades** (C14-15) | Partie 5, « Exigences transverses » | Applications via Entra ID Application Proxy (sans VPN) ; KHS-Core via bureau virtuel Horizon ; nomades en VPN IPsec FortiClient avec certificat et MFA ; administrateurs via bastion PAM et Entra PIM |
| **MPLS / SD-WAN** (C14) | Même section | Deux FAI par site ; le SD-WAN des FortiGate répartit le trafic selon sa criticité, sans MPLS opérateur |
| **Méthode agile** (C24) | Partie 3, « Méthode de conduite » | Six phases ITIL validées en COPIL ; dans le déploiement, itérations de deux semaines, réunion quotidienne, revue avec les référents KHS |
| **Enquête utilisateurs** (C26) | Partie 4, introduction de l'audit | Entretiens + questionnaire en ligne à tous les collaborateurs (lenteurs, applications, mobilité, accessibilité) |
| **Threat intelligence** (C12) | Partie 5, SOC | Indicateurs de compromission Microsoft et CERT-FR (ANSSI) importés dans Sentinel |
| **KHS Bank au lieu de Solaris** | Annexe A, en tête | Le modèle demande à être adapté ; tous les lots et exigences du modèle sont traités |

# 5. Ce que vous devez pouvoir faire en direct

1. **Expliquer HSRP** : deux cœurs, une passerelle virtuelle ; priorité 110/90 ; préemption ; bascule en 6 s.
2. **Lire un TTL** : 128 au départ, −1 par routeur ; TTL 122 = 6 routeurs, l'ISP invisible car tunnel GRE.
3. **Expliquer le NAT/PAT** : `10.10.4.10` sort en `203.0.113.2`, une adresse publique partagée.
4. **Expliquer la RLS de la GED** : la base filtre chaque requête par rôle, département et classification.
5. **Justifier un choix** : « moins d'éditeurs, moins de failles d'intégration » (Cisco/Fortinet, VMware/Veeam, M365).
6. **Calculer un sous-réseau** : `/22` = 1 022 hôtes (VLAN 10, 780 postes avec marge) ; `/29` = 6 hôtes, `.7` = diffusion.
