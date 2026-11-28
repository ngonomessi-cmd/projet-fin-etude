# Audit de l'existant — Solaris

Cette section détaille l'audit mené par MOM-TECH conformément à la méthode décrite dans
[l'étude du cahier des charges](../02-cahier-des-charges/etude-cahier-des-charges.md) : inventaire
exhaustif, entretiens avec les parties prenantes, analyse des écarts, restitution structurée.

L'audit couvre les trois domaines du périmètre (lots principaux, lots complémentaires, cybersécurité) sur
les deux sites de Solaris :

- [Audit réseau](audit-reseau.md)
- [Audit systèmes](audit-systemes.md)
- [Audit cybersécurité](audit-cybersecurite.md)
- [Conclusion de l'audit](conclusion-audit.md) — synthèse des constats et matrice de criticité, base des
  [propositions de solutions](../05-solutions/)

## Périmètre et méthode de réalisation

| Site | Rôle | Population | Éléments audités |
|---|---|---|---|
| Paris (siège) | Direction, DSI, fonctions support, équipes des quatre plateformes, salle serveurs principale — un seul immeuble | ≈ 850 utilisateurs | Réseau cœur, serveurs, sécurité, postes PC et Mac, impression |
| Lyon (site secondaire) | Équipes opérationnelles et commerciales régionales | ≈ 130 utilisateurs | Réseau local, anciens serveurs locaux, partage « sauvage », liaison au siège |

L'audit a été mené par les deux sous-équipes projet, en s'appuyant sur : la documentation existante
fournie par la DSI de Solaris, des relevés techniques sur site (câblage, baies, configurations
d'équipements), des entretiens avec le Responsable Infrastructure & Réseau, le RSSI, la direction QSE, les
responsables des quatre plateformes et un panel d'utilisateurs représentatif de chaque service, dont la
direction financière (modèles Excel de simulation) et les équipes de création (postes Mac).

Les entretiens sont complétés par un **questionnaire en ligne** adressé à l'ensemble des collaborateurs :
lenteurs ressenties et moments de la journée concernés, applications utilisées, besoins de mobilité et de
travail à distance, difficultés d'accessibilité éventuelles. Ses résultats ont servi à définir les profils
d'usage du Lot B et les besoins d'accès distants.
