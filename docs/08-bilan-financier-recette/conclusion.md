# Conclusion

## Synthèse du projet

Le [cahier des charges](../02-cahier-des-charges/cahier-des-charges-solaris.md) de Solaris exprimait
un besoin double : moderniser un système d'information vieillissant et hétérogène, source de lenteurs, de
pertes de fichiers et d'usages parallèles, et protéger des données d'une confidentialité extrême (RGPD et
CNIL, sûreté nucléaire, traçabilité des déchets dangereux, NIS2). L'[audit de l'existant](../04-audit-existant/)
a mis en évidence vingt et un constats de criticité élevée (sur 29 relevés), concentrés sur trois axes : l'absence de redondance (réseau, stockage, pare-feu), l'absence de
dispositif de détection et de continuité (pas de SOC, pas de PRA/PCA formalisé), et une protection
insuffisante des données sensibles (pas de MFA, pas de GED sécurisée).

MOM-TECH a répondu à chacun de ces constats par une [architecture cible](../06-architecture/) cohérente,
construite autour de trois piliers technologiques limitant la fragmentation des éditeurs : Cisco/Fortinet
pour le réseau, VMware/Veeam pour la virtualisation et le PRA/PCA, et un socle Microsoft 365 E5/Entra ID
pour l'identité, la bureautique et une large part de la cybersécurité — complété par **Microsoft
Sentinel**, SOC exploitant la détection assistée par intelligence artificielle, cœur de métier de
MOM-TECH.

Le [plan de migration](../07-migration/) en sept étapes, construit sur un principe de coexistence
progressive, a permis d'atteindre l'exigence centrale du cahier des charges : **aucun arrêt total d'un
service** pendant toute la durée du projet. La [recette](recette.md) confirme la conformité de
l'ensemble des lots aux exigences du cahier des charges.

## Résultats au regard des objectifs initiaux

| Objectif du cahier des charges | Résultat |
|---|---|
| Fiabiliser le SI | Suppression de tous les points de défaillance unique identifiés ; RTO=0 sur le réseau et la virtualisation ; fin des pertes de fichiers et des partages parallèles |
| Sécuriser le SI | MFA généralisé, SOC opérationnel, GED sécurisée, conformité RGPD/CNIL et exigences de NIS2 vérifiées en recette ; audit de sécurité après mise en place |
| Gagner en performance | ≈ 28 700 heures par an rendues à l'activité (lenteurs du matin supprimées), applications disponibles aux heures de pointe |
| Moderniser les usages | Migration Office 365 achevée, parc harmonisé (Windows 11 et Mac gérés), VOIP unifié, fax dématérialisé |
| Faire face aux crises | Kits de sites temporaires opérationnels en moins d'une heure, accès nomades sécurisés |
| Maîtriser les coûts | Investissement (≈ 5,0 M€) et fonctionnement récurrent (≈ 1,6 M€/an) représentant ≈ 13 % du budget annuel de 12 M€ ; ≈ 150 k€/an d'économies de maintenance |
| Accompagner le changement | Plan de formation exécuté, référents pilotes désignés dans chaque service |

## Perspectives

Conformément à l'article 3.1 du cahier des charges, MOM-TECH poursuit dans le cadre du
[contrat de maintenance](contrat-maintenance.md) une **veille technologique continue** en matière
d'infrastructure, d'intelligence artificielle et de cybersécurité, avec deux axes prioritaires identifiés
pour les prochaines évolutions :

- l'usage de l'**intelligence artificielle** au service des plateformes : prévision des volumes de
  déchets à prendre en charge en situation de crise et détection d'anomalies dans les registres de
  traçabilité, à partir des données déjà centralisées ;
- l'évaluation d'une architecture **cloud souverain** pour les données les plus sensibles, à mesure que
  l'offre française/européenne se consolide, en cohérence avec les exigences de souveraineté
  numérique propres aux informations de la plateforme radioactive.

Cette démarche d'amélioration continue s'inscrit directement dans le principe directeur ITIL v4 retenu
dès le lancement du projet (cf. [démarche ITIL](../03-gestion-de-projet/demarche-itil.md)) : le projet ne
se referme pas sur la recette, mais ouvre un cycle de maintien en conditions opérationnelles et
d'évolution continue du système d'information de Solaris.
