# Introduction

Solaris est une entreprise d'écologie industrielle créée en 2011. Elle prend en charge les résidus
radioactifs de l'industrie nucléaire, les déchets chimiques et les déchets médicaux des hôpitaux, et
développe des produits pour le tri sélectif. Son siège parisien et son site de Lyon réunissent environ
980 utilisateurs. Depuis plusieurs années, son système d'information ne suit plus : postes sous
Windows 8, messagerie et bases de données hors support, données concentrées sur une seule baie de
stockage, réseau peu redondant. Les utilisateurs subissent des lenteurs, des pertes de fichiers et des
applications qui cessent de répondre, au point que certains contournent le réseau par la 4G ou par des
partages FTP. Ces dérives inquiètent d'autant plus que Solaris traite des données très sensibles,
soumises au RGPD, aux règles de sûreté nucléaire, à la traçabilité des déchets dangereux et à la
directive européenne NIS2.

Solaris a confié la refonte de l'ensemble de son système d'information à MOM-TECH, cabinet spécialisé
en cybersécurité, cloud et intelligence artificielle. Notre équipe de quatre ingénieurs, organisée en
deux sous-équipes, Architecture Système et Réseau & Sécurité, a conduit le projet selon la démarche
ITIL v4 demandée par le cahier des charges, avec une contrainte forte : une gêne temporaire est
acceptée, mais aucun service ne doit être arrêté totalement pendant la migration.

Ce dossier suit l'ordre dans lequel le projet a été mené. Il présente d'abord les deux sociétés, puis
l'analyse du cahier des charges et l'organisation du projet. Il expose ensuite l'audit de l'existant,
les solutions retenues lot par lot, l'architecture cible et le plan de migration, avant de terminer par
le bilan financier, la recette et nos conclusions. Deux réalisations concrètes appuient la démarche :
une maquette réseau construite et testée dans Cisco Packet Tracer, et une plateforme de gestion
électronique des documents sécurisée, développée par MOM-TECH pour le lot F. La procédure de stockage et de
sauvegarde figure en partie 9 ; celle du commutateur de cœur et le cahier des charges complet sont en
annexe.

# Introduction (English version)

Solaris is an industrial ecology company founded in 2011. It handles radioactive residues from the
nuclear industry, chemical waste and medical waste from hospitals, and develops products for waste
sorting. Its head office in Paris and its site in Lyon bring together about 980 users. For several years
its information system has been falling behind: Windows 8 workstations, unsupported mail and database
servers, all data held on a single storage array and a network with little redundancy. Users face
slowdowns, lost files and applications that stop responding, and some of them now bypass the network
through 4G or FTP shares. This is all the more worrying because Solaris handles highly sensitive data,
subject to the GDPR, to nuclear safety rules, to hazardous waste traceability and to the European NIS2
directive.

Solaris entrusted the overhaul of its entire information system to MOM-TECH, a consultancy
specialising in cybersecurity, cloud and artificial intelligence. Our team of four engineers, organised
in two sub-teams, System Architecture and Network & Security, ran the project following the ITIL v4
approach required by the specification, under one firm constraint: temporary disruption is accepted,
but no service may be completely stopped during the migration.

This report follows the order in which the project was carried out. It first presents the two
companies, then the analysis of the specification and the project organisation. It goes on to the audit
of the existing system, the solutions chosen for each work package, the target architecture and the
migration plan, and ends with the financial review, the acceptance tests and our conclusions. Two
practical achievements support this work: a network model built and tested in Cisco Packet Tracer, and
a secure document management platform developed by MOM-TECH for work package F. The storage and backup
procedure is in part 9; the core switch procedure and the full specification are in the appendix.
