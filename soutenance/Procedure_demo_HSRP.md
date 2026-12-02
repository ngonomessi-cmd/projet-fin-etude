---
title: "Procédure de démonstration — bascule HSRP en 6 secondes"
subtitle: "Maquette Packet Tracer Solaris / MOM-TECH — test PT11 et retour à la normale (PT12)"
---

# 1. Ce que l'on démontre

Le siège de Paris a deux commutateurs de cœur, **CORE-PARIS-SW1** (actif, priorité 110) et
**CORE-PARIS-SW2** (secours, priorité 90). Ils partagent une passerelle virtuelle grâce à **HSRP** (*Hot
Standby Router Protocol*) : les postes utilisent toujours la même adresse de passerelle (`10.10.0.1` pour la
bureautique), quel que soit le commutateur qui la porte.

On coupe SW1 pendant un ping continu vers Internet : le ping s'interrompt environ **6 secondes**, puis
reprend tout seul parce que SW2 a pris le relais. C'est la levée du constat d'audit **R1** (cœur de réseau
unique).

**Durée de la démonstration : 3 minutes environ.**

# 2. Où taper les commandes

| Équipement | Comment ouvrir la fenêtre | Ce qu'on y fait |
|---|---|---|
| **PC-BUR-PARIS-1** | Clic sur le PC → onglet **Desktop** → **Command Prompt** | Ping continu vers Internet |
| **CORE-PARIS-SW1** | Clic sur le commutateur → onglet **CLI** | Vérifier l'état, puis simuler la panne |
| **CORE-PARIS-SW2** | Clic sur le commutateur → onglet **CLI** | Montrer qu'il a pris le relais |
| **ACC-PARIS-SW** | Clic sur le commutateur → onglet **CLI** | Nettoyage après la démonstration |

**Mot de passe** demandé après `enable` sur les commutateurs : `Cisco123!`

> **Packet Tracer garde-t-il les anciennes commandes ?** La **configuration** de chaque équipement est
> enregistrée dans le fichier `.pkt` quand tu l'enregistres : tu n'as rien à reconfigurer. En revanche,
> l'**historique** des commandes tapées (flèche du haut) n'existe que tant que le fichier reste ouvert : il est
> perdu à la fermeture. Les commandes de la démonstration sont donc toutes recopiées ci-dessous.

# 3. Préparation (avant d'entrer dans la salle)

1. Ouvrir le fichier `.pkt`. Vérifier en bas à droite que le mode est **Realtime** (pas *Simulation*).
2. Attendre que tous les voyants des liens soient **verts**. Pour accélérer, cliquer 3 ou 4 fois sur
   **Fast Forward Time** (en bas à gauche).
3. Dans le CLI de **CORE-PARIS-SW1** :

```
enable
Cisco123!
show standby brief
```

   Attendu : **7 lignes**, une par VLAN (Vl10, Vl20, Vl30, Vl40, Vl50, Vl99, Vl100), avec **`110`**, **`P`**
   et **`Active`**.

   ⚠ Si les interfaces de SW1 sont éteintes (fichier enregistré pendant un ancien test), faire d'abord
   l'étape 6 (remise en service).

4. Dans le CLI de **CORE-PARIS-SW2** :

```
enable
Cisco123!
show standby brief
```

   Attendu : les 7 lignes en **`Standby`**, priorité **`90`**.

5. Disposer les trois fenêtres côte à côte : PC-BUR-PARIS-1 (Command Prompt), CORE-PARIS-SW1 (CLI),
   CORE-PARIS-SW2 (CLI).

# 4. Démonstration devant le jury

**Étape 1 — Lancer le ping continu** (sur **PC-BUR-PARIS-1**, Command Prompt)

```
ping -t 203.0.113.10
```

Les réponses `Reply from 203.0.113.10` défilent, une par seconde.

> À dire : « Ce poste du siège joint Internet. Sa passerelle est portée par le cœur numéro 1. »

**Étape 2 — Montrer qui est actif** (sur **CORE-PARIS-SW1**)

```
show standby brief
```

> À dire : « SW1 est actif sur les sept VLAN, priorité 110, avec préemption. »

**Étape 3 — Simuler la panne de SW1** (sur **CORE-PARIS-SW1**)

Le 3560 de Packet Tracer n'a pas d'interrupteur : on coupe **tous ses ports**, ce qui revient, vu du réseau,
à une coupure d'alimentation.

```
configure terminal
interface range FastEthernet0/1 - 24 , GigabitEthernet0/1 - 2
shutdown
```

> À dire : « Nous coupons le cœur actif, comme s'il tombait en panne. »

**Étape 4 — Observer le PC** (sur **PC-BUR-PARIS-1**)

Attendu : **6 lignes `Request timed out`** environ, puis les réponses **reprennent seules**.

> À dire : « Six secondes de coupure, sans aucune intervention. En audit, la même panne coupait tout le
> siège. »

**Étape 5 — Montrer que SW2 a pris le relais** (sur **CORE-PARIS-SW2**)

```
show standby brief
```

Attendu : les 7 lignes en **`Active`**, priorité **`90`**, colonne Standby **`unknown`** (SW1 ne répond plus),
adresses virtuelles **inchangées**. Des messages `%HSRP-6-STATECHANGE: ... Standby -> Active` peuvent aussi
apparaître.

Puis arrêter le ping sur **PC-BUR-PARIS-1** avec **Ctrl + C** : le résumé indique le nombre de paquets
perdus (`Lost = 6` environ).

# 5. Retour à la normale (devant le jury ou juste après)

**Étape 6 — Remettre SW1 en service** (sur **CORE-PARIS-SW1**, toujours dans la plage d'interfaces)

```
no shutdown
end
```

Attendre 15 à 20 secondes (ou cliquer sur **Fast Forward Time**), puis :

```
show standby brief
```

Attendu : SW1 redevient **`Active`** sur les 7 VLAN grâce à la **préemption** (messages
`Standby -> Active`).

> À dire : « Au retour du cœur 1, il reprend automatiquement son rôle : c'est la préemption. »

**Étape 7 — Vider les tables** (indispensable avant tout autre test)

Sur **CORE-PARIS-SW1** et **CORE-PARIS-SW2** :

```
clear mac address-table dynamic
clear arp-cache
```

Sur **ACC-PARIS-SW** :

```
enable
Cisco123!
clear mac address-table dynamic
```

# 6. Si quelque chose ne se passe pas comme prévu

| Symptôme | Cause probable | Que faire |
|---|---|---|
| Le ping ne répond pas dès le départ | Réseau pas encore convergé à l'ouverture du fichier | Cliquer plusieurs fois sur **Fast Forward Time**, relancer le ping |
| Plus de 6 `Request timed out` | Packet Tracer calcule plus lentement selon la machine | Normal : l'important est la **reprise automatique**. Dire « quelques secondes » |
| Le ping ne reprend jamais | SW2 n'est pas passé `Active` | `show standby brief` sur SW2 ; patienter 10 s (délai de détection HSRP) |
| Après `no shutdown`, des pings échouent | Tables MAC/ARP encore orientées vers SW2 | Faire l'étape 7 |
| SW1 reste `Standby` au retour | Convergence pas terminée | Attendre 20 s ou **Fast Forward Time**, puis `show standby brief` |

**Ne jamais enregistrer le fichier `.pkt` pendant que SW1 est éteint** : à la réouverture, SW1 serait
toujours en panne. Si cela arrive, faire l'étape 6 avant la démonstration.

**Plan B :** les captures de la recette du 15 novembre (document *Recette de la maquette Packet Tracer*,
test PT11) montrent les 6 `Request timed out` et la bascule de SW2.

# 7. Pour répondre au jury

- **Pourquoi environ 6 secondes ?** SW1 et SW2 échangent un message « hello » toutes les 3 secondes. Le
  secours prend le relais quand il n'entend plus l'actif pendant le délai de détection (*hold time*,
  10 secondes par défaut). Packet Tracer simule ces délais de façon approchée : nous avons mesuré 6 paquets
  perdus, un par seconde, soit environ 6 secondes.
- **Peut-on faire moins ?** Oui, en réduisant les temporisateurs HSRP (commande `standby … timers`) ; en
  production, le dossier prévoit deux Catalyst 9300 en StackWise Virtual, dont la bascule est bien plus
  rapide.
- **Pourquoi les PC n'ont-ils rien à changer ?** Leur passerelle est l'adresse **virtuelle** `10.10.0.1` :
  elle existe toujours, seul l'équipement qui la porte a changé.
