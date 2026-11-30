# Audit réseau

## 1. Architecture réseau actuelle

L'infrastructure réseau de Solaris repose sur une architecture à trois niveaux (cœur, distribution,
accès), présente uniquement au siège de Paris et **faiblement redondante** ; le site de Lyon ne dispose
que d'un niveau d'accès raccordé au siège par un lien VPN unique. Le réseau local est un Ethernet mixte :
**liens de terminaison en 100BaseTX** (100 Mbit/s vers les postes) et dorsale en 1000BaseTX.

![Architecture réseau existante et points de défaillance relevés lors de l'audit](../figures/reseau-existant.png)

## 2. Segmentation réseau actuelle

La segmentation est quasi inexistante : quelques VLAN ont été créés au fil du temps (postes utilisateurs,
serveurs, invités) sans plan d'adressage documenté ni cohérence entre les deux sites. Aucune DMZ
formalisée n'isole les services exposés (portail intranet/extranet) du réseau interne. Les flux de
l'application métier **SolarisAid** (intranet et CRM) et ceux des quatre plateformes, dont la plateforme
radioactive, transitent sur le même réseau que la bureautique et les invités, sans cloisonnement dédié —
un écart majeur au regard de la confidentialité extrême exigée par le cahier des charges.

## 3. Inventaire des équipements réseau

| Équipement | État matériel | Marque | Modèle | Quantité | État de la garantie |
|---|---|---|---|---|---|
| Switch cœur (N3) | Souhait de remplacement | Cisco | Catalyst 3560-X | 1 (siège uniquement) | Expirée |
| Switch distribution | Utilisable | Cisco | Catalyst 2960-X | 6 (siège) | Expire bientôt |
| Switch accès — siège | Souhait de remplacement | Cisco | Catalyst 2960 (48 ports 100BaseTX) | 22 | Expirée |
| Switch accès — Lyon | Souhait de remplacement | Cisco | Catalyst 2960 (48 ports 100BaseTX) | 4 | Expirée |
| Routeurs | Souhait de remplacement | Cisco | ISR 2911 | 2 (1 par site) | Expirée |
| Pare-feu | Souhait de remplacement | Fortinet | FortiGate 100E | 1 (siège uniquement) | Expirée |
| Points d'accès Wi-Fi | Performant | Cisco | Aironet 2802 | 22 (18 siège / 4 Lyon) | Active |
| Câblage | Souhait de remplacement | — | Catégorie 5e | — | N/A |
| Ligne Internet — siège | Utilisable, sans secours | Orange Business | Fibre 1 Gbps symétrique | 1 lien | N/A |
| Ligne Internet — Lyon | Utilisable, sans secours | Orange Business | Fibre 200 Mbps symétrique | 1 lien | N/A |
| Lien VPN inter-sites | Utilisable, non redondant | — | IPsec site-to-site | 1 tunnel | N/A |

*Légende : État de la garantie — Expirée / Expire bientôt / Active.*

## 4. Les liens VPN

Le lien VPN IPsec entre le siège et Lyon est l'unique voie d'accès du site secondaire à l'annuaire Active
Directory, à la messagerie, au serveur de fichiers et à l'application **SolarisAid**. Aucune redondance
n'est en place (pas de second tunnel, pas de FAI de secours) : une rupture de ce lien isole intégralement
le site de Lyon, y compris pour le suivi des demandes de prise en charge des clients — alors que le
cahier des charges interdit l'arrêt total d'un service.

## 5. Mesures de charge et usages observés

Les relevés de trafic effectués pendant une semaine confirment les symptômes décrits par le cahier des
charges :

- **lien VPN saturé** aux heures d'arrivée (8 h 30 – 9 h 30) : ouverture des sessions, profils itinérants
  et scripts de connexion des utilisateurs de Lyon, qui interrogent le contrôleur de domaine et le
  serveur de fichiers du siège ;
- **liens de terminaison à 100 Mbit/s** saturés lors des transferts de fichiers volumineux (création
  graphique et vidéo, rapports techniques des plateformes) ;
- **partage « sauvage »** monté depuis Lyon sur un ancien serveur local, hors annuaire et hors sauvegarde ;
- **connexions en 4G** depuis des smartphones utilisés en partage de connexion, et dépôts de fichiers sur
  des **partages FTP** temporaires prévus pour les liens de secours : ces flux échappent au pare-feu, au
  filtrage et aux sauvegardes.

## 6. Constats de l'audit réseau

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

Ces constats alimentent directement la [conclusion de l'audit](conclusion-audit.md) et la proposition de
solutions du [lot A — Architecture réseau](../05-solutions/lot-a-architecture-reseau.md).
