# Exigences transverses : RSE, accessibilité et travail à distance

Ces trois exigences ne relèvent d'aucun lot en particulier : elles s'appliquent à l'ensemble des
solutions retenues. Elles répondent aux obligations de Solaris en matière de responsabilité sociétale
(RSE), d'inclusion des collaborateurs en situation de handicap et de continuité du travail hors des locaux.

## 1. Responsabilité sociétale et numérique responsable (Green IT)

| Levier | Mesure retenue | Lot concerné |
|---|---|---|
| Consolidation des serveurs | La dizaine de serveurs physiques hétérogènes est remplacée par 4 hôtes ESXi en cluster : moins de matériel à alimenter et à refroidir, avec la fonction DPM de vSphere qui met en veille les hôtes peu chargés la nuit | Lot 3 |
| Durée de vie des postes | Les ≈ 600 postes métiers passent en client léger (VDI) : la puissance est mutualisée au centre de données et les terminaux se renouvellent beaucoup moins souvent qu'un PC complet | Lot B |
| Fin de vie du matériel | Les postes et équipements remplacés sont d'abord proposés au réemploi (dons à des associations, après effacement certifié des données), puis confiés à une filière agréée de recyclage des DEEE, avec certificat de destruction des supports de stockage | Lot I |
| Sobriété d'usage | Stratégies d'alimentation Windows 11 déployées par Intune (veille automatique, extinction programmée hors horaires), impression recto verso par défaut | Lots B, J |
| Mesure | La supervision (PRTG/Zabbix) remonte la consommation électrique des baies et des hôtes : un indicateur annuel kWh par utilisateur est présenté au COPIL de clôture puis suivi dans le contrat de maintenance | Lots H, I |
| Achats | Critères environnementaux dans les appels d'offres matériels : labels énergétiques, disponibilité des pièces détachées, reprise du matériel en fin de vie par le constructeur | Planification |

Le volet social de la RSE est couvert par l'accompagnement des équipes internes : aucune suppression de
poste n'est prévue (cahier des charges §2), et les requalifications s'appuient sur le plan de formation
et le transfert de compétences du contrat de maintenance.

## 2. Accessibilité et prise en compte du handicap

**Pour les utilisateurs.** Windows 11 et Microsoft 365 intègrent nativement le lecteur d'écran Narrateur,
la loupe, les sous-titres en direct dans Teams et le vérificateur d'accessibilité des documents Office :
ces outils sont activés dans l'image système du Lot B et présentés pendant les formations. Les postes
adaptés existants (grands écrans, claviers spécifiques, plages braille) sont recensés pendant
l'inventaire, conservés et testés avant la migration de leur utilisateur.

**Pour les applications.** Les interfaces web publiées par Solaris, dont la GED, sont vérifiées
au regard du référentiel général d'amélioration de l'accessibilité (RGAA) : navigation au clavier,
contrastes, textes alternatifs. Les écarts relevés sont inscrits au plan d'amélioration continue.

**Pour les formations.** Les sessions se tiennent en petits groupes, avec supports accessibles et
possibilité de formation individuelle. Le référent handicap de Solaris est associé à la planification.

**Pour l'équipe projet.** Les plannings et les feuilles de route tiennent compte des aménagements de
poste et d'horaires dont un membre de l'équipe aurait besoin.

## 3. Travail à distance et accès nomades

| Population | Besoin | Accès retenu | Sécurité |
|---|---|---|---|
| Collaborateurs en télétravail | Messagerie, Teams, documents, applications web internes | Microsoft 365 en direct ; applications internes publiées par Entra ID Application Proxy, sans VPN | MFA et accès conditionnel : poste géré par Intune et conforme exigé |
| Métiers sensibles en télétravail | Accès à SolarisAid | Bureau virtuel VMware Horizon, via la passerelle Horizon en DMZ | MFA ; aucune donnée bancaire stockée sur le poste |
| Nomades (commerciaux, direction) | Accès complet au réseau interne | VPN IPsec FortiClient vers les FortiGate | Certificat machine et MFA ; contrôle de conformité du poste |
| Administrateurs | Administration des équipements | Bastion PAM uniquement, via le VPN | Entra PIM : droits accordés à la demande et limités dans le temps |

Le dimensionnement des liens Internet tient compte de ce trafic : un lien principal et un lien de secours
de deux opérateurs différents par site. Pour la suite, la fonction **SD-WAN** des FortiGate, déjà
présente dans l'équipement, permettra de répartir le trafic entre les deux liens selon sa criticité
(SolarisAid et la voix en priorité), sans recourir à un réseau MPLS opérateur plus coûteux.
