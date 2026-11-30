# Étape post-migration (tests et vérification)

## Tests techniques

| Test | Objectif | Méthode |
|---|---|---|
| Connectivité réseau | Valider tous les VLAN, sur les deux sites | Tests ping/traceroute inter-VLAN, contrôle des ACL |
| Bascule PRA/PCA | Vérifier les RTO/RPO définis au [Lot G](../05-solutions/lot-g-pra-pca.md) | Simulation de panne (arrêt contrôlé d'un hôte VMware, coupure d'un lien pare-feu) |
| Restauration de sauvegarde | Vérifier l'intégrité et la disponibilité des sauvegardes | Restauration réelle d'un jeu de données sur environnement isolé (cf. [Lot 1](../05-solutions/lots-complementaires.md)) |
| Fonctionnel SolarisAid | Non-régression métier | Jeu de tests réalisé avec l'éditeur (demandes de prise en charge, suivi client, intranet) |
| Détection SOC | Vérifier la remontée d'alertes | Injection d'événements de test dans Sentinel (cf. [démonstration SOC](../05-solutions/cybersecurity-framework-soc.md)) |
| Conformité des accès | Vérifier l'activation du MFA | Contrôle Entra ID : 100 % des comptes soumis à Conditional Access |
| Performance | Prouver le gain de performance (§3.1 du cahier des charges) | Mesures PRTG avant/après : délai d'ouverture de session, temps de réponse de SolarisAid et du serveur de fichiers depuis Paris et Lyon |
| Applications métier et modèles Excel | Vérifier qu'aucun utilisateur ne perd son application (échec de 2018) | Recette par chaque service, dont la direction financière sur ses modèles de simulation |

## Période d'hypercare

Une période d'**hypercare de deux semaines** suit la mise en production généralisée : support renforcé
(présence sur site des ingénieurs MOM-TECH), suivi quotidien des tickets GLPI, ajustement des règles de
détection Sentinel pour réduire les faux positifs, et point quotidien avec la DSI de Solaris.

## Validation formelle

L'ensemble de ces tests alimente le **cahier de tests** et donne lieu au **procès-verbal de recette**
(cf. [Recette](../08-bilan-financier-recette/recette.md)), condition de la validation contractuelle du
projet par Solaris.
