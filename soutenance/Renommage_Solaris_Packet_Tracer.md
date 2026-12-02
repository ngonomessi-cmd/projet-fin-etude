---
title: "Maquette Packet Tracer — passage de KHS Bank à Solaris"
subtitle: "Commandes à taper équipement par équipement (10 minutes)"
---

# 1. Principe

Le nom KHS Bank apparaît dans la maquette à cinq endroits : les **bannières** affichées à la connexion, le
**nom du domaine**, le **nom du VLAN 20**, le **nom de deux postes** et le **SSID** de la borne Wi-Fi. Les
commandes ci-dessous remplacent tout par Solaris, sans toucher au fonctionnement (adresses, VLAN, HSRP, NAT
et ACL ne changent pas).

Sur chaque commutateur ou routeur : onglet **CLI**, puis `enable` (mot de passe `Cisco123!`). On peut copier
chaque bloc d'un coup et le coller dans le CLI (clic droit → *Paste*).

À la fin : **File → Save As** → `Solaris-MOMTECH-Maquette.pkt` (en gardant l'ancien fichier en secours).
Vérifier avant d'enregistrer que **CORE-PARIS-SW1 n'est pas éteint** (ports en `no shutdown`).

# 2. Paris

**CORE-PARIS-SW1**

```
configure terminal
banner motd #Solaris - Coeur reseau PARIS (SW1/HSRP actif) - Acces reserve MOM-TECH#
ip domain-name solaris.internal
vlan 20
 name METIER-SOLARISAID
exit
end
write memory
```

**CORE-PARIS-SW2**

```
configure terminal
banner motd #Solaris - Coeur reseau PARIS (SW2/HSRP secours) - Acces reserve MOM-TECH#
ip domain-name solaris.internal
vlan 20
 name METIER-SOLARISAID
exit
end
write memory
```

**ACC-PARIS-SW**

```
configure terminal
banner motd #Solaris - Acces PARIS - Acces reserve MOM-TECH#
ip domain-name solaris.internal
vlan 20
 name METIER-SOLARISAID
exit
interface FastEthernet0/4
 description PC-METIER-PARIS-1
exit
end
write memory
```

**RTR-PARIS**

```
configure terminal
banner motd #Solaris - Routeur de bordure PARIS - Acces reserve MOM-TECH#
ip domain-name solaris.internal
end
write memory
```

# 3. Lyon

**CORE-LYON-SW**

```
configure terminal
banner motd #Solaris - Coeur reseau LYON - Acces reserve MOM-TECH#
ip domain-name solaris.internal
vlan 20
 name METIER-SOLARISAID
exit
end
write memory
```

**ACC-LYON-SW**

```
configure terminal
banner motd #Solaris - Acces LYON - Acces reserve MOM-TECH#
ip domain-name solaris.internal
vlan 20
 name METIER-SOLARISAID
exit
interface FastEthernet0/3
 description PC-METIER-LYON-1
exit
end
write memory
```

**RTR-LYON**

```
configure terminal
banner motd #Solaris - Routeur de bordure LYON - Acces reserve MOM-TECH#
ip domain-name solaris.internal
end
write memory
```

# 4. Internet simulé

**ISP-RTR**

```
configure terminal
banner motd #Equipement ISP simule - hors perimetre Solaris#
end
write memory
```

# 5. Ce qui se change à la souris

| Élément | Où | Nouvelle valeur |
|---|---|---|
| Nom du poste métier de Paris | Clic sur **PC-BANCAIRE-PARIS-1** → onglet **Config** → *Display Name* | `PC-METIER-PARIS-1` |
| Nom du poste métier de Lyon | Clic sur **PC-BANCAIRE-LYON-1** → onglet **Config** → *Display Name* | `PC-METIER-LYON-1` |
| SSID de la borne | Clic sur **AP-PARIS** → **Config** → **Port 1** → *SSID* | `SOLARIS-GUEST-PARIS` |
| Phrase de passe Wi-Fi | Même écran, **WPA2-PSK** → *Pass Phrase* | `SolGuest2026!` |
| Étiquettes de texte posées sur la topologie (s'il y en a) | Double-clic sur l'étiquette | Remplacer « KHS Bank » par « Solaris » |

Le portable invité est branché en filaire : changer le SSID ne lui coupe pas l'accès.

# 6. Vérification

Sur chaque équipement, taper `exit` jusqu'à revenir à *Press RETURN to get started*, puis **Entrée** : la
bannière doit afficher **Solaris**. Sur un commutateur : `show vlan brief` doit afficher `METIER-SOLARISAID`
pour le VLAN 20.
