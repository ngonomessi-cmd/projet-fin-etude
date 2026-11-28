# Abstract

Solaris is a French industrial ecology company, founded in 2011, that handles radioactive, chemical and
medical waste and develops sorting solutions. It runs a head office in Paris and a secondary site in Lyon
for about 980 users. Its information system has aged badly: Windows 8 workstations, an unsupported
Exchange 2013 server, a single storage array, tapes kept in the basement and a weakly redundant network.
Users suffer from slowness, lost files and applications that stop responding, and some now bypass the
network through 4G and FTP. The data at stake is extremely sensitive: nuclear safety, hazardous waste
traceability, trade secrets and personal data under GDPR, with NIS2 obligations on top.

MOM-TECH, a consultancy specialising in cybersecurity, cloud and artificial intelligence, was engaged to
audit the infrastructure, design a resilient target architecture and deploy it without ever stopping a
service, following ITIL v4. The audit identified twenty-one high-severity findings out of 29, mainly the
lack of redundancy, the absence of a security operations centre and the poor protection of documents.

The target architecture removes every single point of failure, brings 1 Gbit/s to every desk, unifies
identity on Microsoft 365 with multi-factor authentication and relies on Microsoft Sentinel as an
AI-assisted security operations centre. A secure document management system developed by MOM-TECH
enforces access rules in the database and keeps an immutable audit trail. Backups follow a 3-2-1-1
policy, and the network design was validated on a Cisco Packet Tracer model. Migration proceeds in seven
stages of coexistence; it gives back about 28,700 working hours a year, within 13 % of the annual budget.
