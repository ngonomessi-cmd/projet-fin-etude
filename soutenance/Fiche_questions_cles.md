---
title: "Fiche : questions clés du jury"
subtitle: "RSE · PRA et PCA · RPO et RTO · SOC · audit · sauvegarde immuable"
---

# 1. C'est quoi la RSE ?

> « La RSE, la Responsabilité Sociétale des Entreprises, c'est la prise en compte des impacts sociaux et
> environnementaux de l'entreprise. Pour un projet informatique, on parle aussi de numérique responsable ou
> Green IT. Chez Solaris, c'est cohérent avec son métier : une entreprise d'écologie industrielle doit avoir un
> SI sobre. »

**Ce que nous avons fait** (dossier 5.15.1, page 65) :

- **Consolidation :** une dizaine de serveurs physiques remplacée par 4 hôtes en cluster, mis en veille la nuit
  quand ils sont peu chargés.
- **Durée de vie :** environ 600 postes en client léger, renouvelés bien moins souvent qu'un PC complet.
- **Fin de vie :** réemploi d'abord (dons à des associations, après effacement certifié), puis recyclage agréé
  (DEEE, déchets d'équipements électriques et électroniques).
- **Sobriété :** mise en veille automatique des postes, impression recto verso par défaut.
- **Mesure :** un indicateur annuel en kWh par utilisateur, présenté au COPIL.
- **Volet social :** aucun poste supprimé, formation et montée en compétences de l'équipe interne.

# 2. Différence entre PRA et PCA ?

> « Le PCA, Plan de Continuité d'Activité, permet de **continuer à travailler pendant** l'incident, sans
> interruption ou presque : c'est la redondance. Le PRA, Plan de Reprise d'Activité, permet de **redémarrer
> après** un sinistre, dans un délai défini : c'est la reprise. »

**Chez Solaris** (lot G, page 59) :

- **PCA :** deux cœurs de réseau, pare-feu en cluster, deux accès Internet, deux tunnels VPN. Une panne ne coupe
  pas le service.
- **PRA :** réplication des serveurs vers Lyon toutes les 15 minutes, et sauvegardes 3-2-1-1. Si le siège brûle,
  on redémarre à Lyon.

**Image simple :** le PCA, c'est la roue de secours qu'on n'a même pas besoin de changer. Le PRA, c'est la
dépanneuse qui permet de repartir.

# 3. Différence entre RTO et RPO ?

> « Le RPO, *Recovery Point Objective*, c'est la **quantité de données qu'on accepte de perdre**, exprimée en
> temps : avec un RPO de 15 minutes, on perd au plus les 15 dernières minutes de travail. Le RTO, *Recovery
> Time Objective*, c'est le **temps maximal pour redémarrer** le service. »

**Les chiffres du dossier** (tableau 53, page 59) :

| Service | RPO (données perdues au plus) | RTO (redémarrage en au plus) |
|---|---|---|
| SolarisAid (intranet et CRM) | 15 min | 1 h |
| Gestion et paye (Oracle) | 15 min | 2 h |
| Active Directory, DNS, DHCP | 15 min | 30 min |
| Fichiers et GED | 1 h | 2 h |
| Réseau | 0 | 0 (bascule automatique) |

**Moyen mnémotechnique :** RP**O** regarde le **passé** (jusqu'où je remonte dans mes données) ; RT**O** regarde
le **futur** (combien de temps avant que ça remarche).

# 4. C'est quoi un SOC ?

> « Le SOC, *Security Operations Center* ou centre opérationnel de sécurité, c'est l'équipe et les outils qui
> **surveillent en permanence** le système d'information pour détecter les attaques et y réagir. Son outil
> central est le SIEM, qui collecte et met en relation les journaux de tous les équipements. »

**Chez Solaris :**

- **L'outil :** le SIEM **Microsoft Sentinel**, qui collecte les journaux des pare-feu, des postes (Defender),
  de la messagerie, de l'identité et de la GED.
- **Les règles :** des règles de détection, de l'analyse comportementale assistée par l'IA (UEBA), et des
  réponses automatiques (SOAR).
- **L'équipe :** une astreinte **24 heures sur 24, 7 jours sur 7**, assurée par MOM-TECH, pour 420 000 € par an.
- **Dans le démonstrateur** (chapitre 11), c'est **Wazuh**, un SIEM libre, qui joue le rôle de Sentinel.

# 5. Pourquoi un SOC hybride ?

« Hybride » veut dire que la surveillance est **partagée entre un prestataire externe et l'équipe interne** de
Solaris.

> « Solaris n'a qu'un RSSI, sans équipe de sécurité. Monter un SOC interne 24 heures sur 24 demanderait une
> dizaine d'analystes : c'est hors de portée. Tout externaliser ferait perdre la connaissance du contexte et la
> maîtrise de données très sensibles. Nous avons donc choisi un modèle hybride : MOM-TECH assure la surveillance
> 24 heures sur 24 et l'astreinte, et l'équipe interne avec le RSSI garde la main sur les décisions et traite les
> alertes en journée. »

**Si le jury creuse :**

- L'équipe interne est formée à la lecture des alertes Sentinel et à la procédure d'escalade : 2 jours, dans le
  plan de formation.
- C'est aussi « hybride » techniquement : un outil dans le cloud (Sentinel) qui surveille des équipements
  installés chez Solaris.
- Le coût est maîtrisé (420 000 € par an) pour une couverture permanente.

# 6. C'est quoi un audit ?

> « Un audit, c'est un **état des lieux objectif** de l'existant, comparé à ce qui est attendu : le cahier des
> charges, les bonnes pratiques de l'ANSSI, la réglementation. Il ne propose pas encore de solutions : il
> constate et il hiérarchise les risques. »

**Notre méthode** (chapitre 4, page 35), en quatre étapes :

1. **Inventaire** exhaustif du matériel, des logiciels et des configurations.
2. **Entretiens** avec la DSI, le RSSI, la direction QSE, les responsables de plateforme et des utilisateurs,
   plus un questionnaire en ligne envoyé à tous.
3. **Analyse des écarts** par rapport aux exigences.
4. **Restitution :** constats, risques, recommandations.

Trois volets (réseau, systèmes, cybersécurité). **Résultat : 29 constats, dont 21 critiques.**

# 7. Quels outils pour faire l'audit ?

> « Nous avons combiné des outils techniques et des outils humains. Côté humain : des grilles d'entretien et un
> questionnaire en ligne. Côté technique : un inventaire automatique du parc, une cartographie du réseau, des
> mesures de charge pendant une semaine, et un scan des vulnérabilités. »

| Besoin | Outil | Dans le dossier ? |
|---|---|---|
| Inventaire du parc | GLPI avec son agent d'inventaire | Oui (lot I) |
| Cartographie du réseau et des ports ouverts | **Nmap** | Oui (démonstrateur, chapitre 11) |
| Mesure de la charge et des lenteurs | Relevés de trafic, sondes **PRTG** | Oui (audit réseau, lot H) |
| Analyse fine du trafic | **Wireshark** | Non, à citer comme exemple |
| Recherche de vulnérabilités | **Nessus** ou **OpenVAS** | Non, à citer comme exemple |
| Sécurité de l'Active Directory | **PingCastle** (outil recommandé en France) | Non, à citer comme exemple |
| Recueil des besoins | Grilles d'entretien, questionnaire en ligne | Oui (chapitre 4) |

Les outils marqués « Non » ne sont pas nommés dans le dossier : présente-les comme des **exemples d'outils
utilisables** (« on peut utiliser par exemple… »), pas comme des outils réellement employés.

# 8. C'est quoi une sauvegarde immuable ?

> « Une sauvegarde immuable est une copie qui **ne peut être ni modifiée ni supprimée** pendant une durée fixée,
> par exemple 30 jours, même par un administrateur. C'est la protection contre les rançongiciels : leur première
> cible est justement de chiffrer ou d'effacer les sauvegardes, pour empêcher la victime de restaurer sans
> payer. »

**Chez Solaris :**

- **La règle 3-2-1-1 :** 3 copies, sur 2 supports différents, dont 1 hors du site et **1 immuable**.
- **Où est la copie immuable :** sur un stockage cloud verrouillé en écriture (Veeam, verrou de 30 jours dans la
  procédure du lot 1).
- **Pour les données nucléaires :** elles ne partent pas dans le cloud. Leur copie immuable est sur un dépôt
  Linux durci (*hardened repository*), à Lyon.

**Image simple :** c'est un coffre à ouverture retardée. Même avec la clé, on ne peut pas l'ouvrir avant la date
prévue.
