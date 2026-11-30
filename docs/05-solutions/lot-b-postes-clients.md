# Lot B — Déploiement des postes clients : client léger / client lourd

## Constats traités

S5 (Windows 8 obsolète, navigateurs non sécurisés), S10 (parc PC/Mac hétérogène, compatibilité jamais
testée), S11 (serveur d'impression unique) — cf.
[audit systèmes](../04-audit-existant/audit-systemes.md).

## Solution proposée

Une approche **mixte client léger / client lourd**, selon le profil d'usage :

| Profil | Population | Solution |
|---|---|---|
| Métiers sensibles (équipes des plateformes radioactive, chimique et médicale, gestion financière, paye) | ≈ 600 postes | **Client léger / VDI** (VMware Horizon), aucune donnée sensible stockée localement |
| Fonctions support, commerciaux, équipes de terrain, direction, informatique | ≈ 320 postes | **Client lourd** Windows 11 Entreprise, chiffrement BitLocker |
| Création graphique et vidéo (communication, marketing) | ≈ 60 postes | **Mac** récents gérés par Intune, chiffrement FileVault, Adobe Creative Cloud à la place d'Adobe CS3 |

- Image système standardisée, déployée via **Microsoft Intune / MDT** (cf. [Lot J](lot-j-deploiements-mises-a-jour.md)).
- Suite bureautique unifiée : **Microsoft 365 Apps** (cf. [Lot C](lot-c-office365-entra-id.md)).
- Navigateur unique et à jour (Microsoft Edge, mises à jour automatiques).
- Postes clients légers administrés depuis le datacenter (cluster VMware, cf. [Lot 3](lots-complementaires.md#lot-3--virtualisation)) :
  aucune information persistée sur le poste physique, ce qui réduit fortement le risque en cas de vol ou
  de perte — essentiel pour les données de la plateforme radioactive.
- **Compatibilité testée avant tout déploiement**, pour ne pas reproduire l'échec de 2018 : inventaire
  des applications de chaque service, tests sur un pilote de 30 utilisateurs (dont ceux qui avaient
  demandé le retour à leur ancien poste), validation par le service avant généralisation
  (cf. [Lot J](lot-j-deploiements-mises-a-jour.md)). Les postes achetés en 2018 et remisés sont
  réévalués : ceux qui supportent Windows 11 sont réemployés.
- **Impression gérée** : le serveur d'impression unique devient une machine virtuelle redondée sur le
  cluster ([Lot 3](lots-complementaires.md#lot-3--virtualisation)), qui conserve l'application
  propriétaire des impressions en quantité ; la bureautique passe par **Microsoft Universal Print**
  (inclus dans Microsoft 365), avec impression sécurisée libérée au badge et recto verso par défaut.

## Justification

Le client léger pour les métiers manipulant des données sensibles répond directement à l'exigence de
« confidentialité extrême » du cahier des charges et facilite la conformité RGPD (les données ne quittent
jamais l'environnement contrôlé du centre de données). Les Mac sont conservés pour les équipes de création,
dont les outils Apple d'édition vidéo n'ont pas d'équivalent Windows : les gérer dans la même console
Intune que les PC met fin à l'hétérogénéité sans imposer un changement de métier. Le client lourd reste réservé aux
usages nécessitant de la mobilité ou une puissance de calcul locale, où le VDI apporterait plus de
contraintes que de bénéfices.

## Bénéfices attendus

- Fin de l'hétérogénéité du parc et de l'exposition liée à Windows 8/IE7-9 et Adobe CS3.
- Démarrage et ouverture de session raccourcis (image standard, profils allégés) : gain de productivité
  mesurable dès la première connexion du matin.
- Réduction du risque de fuite de données sur les postes exposés (vol, perte).
- Simplification du support (image standard, déploiement centralisé).
