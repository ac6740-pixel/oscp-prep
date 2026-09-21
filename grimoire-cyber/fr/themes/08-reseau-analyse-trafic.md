---
titre: "Réseau — Analyse de trafic (Wireshark, tcpdump, tshark)"
theme: "Réseau"
niveau: "Intermédiaire"
langue: fr
salles_liees:
  - "Wireshark: The Basics"
  - "Tcpdump: The Basics"
  - "TShark Challenge I: Teamwork"
tags: [reseau, pcap, wireshark, tcpdump, tshark, sniffing, ioc, forensique, filtres]
maj: 2026-09-20
---

# Réseau — Analyse de trafic (Wireshark, tcpdump, tshark)

> **En une phrase.** Capturer et lire le trafic réseau, c'est **écouter la conversation des
> machines**. Côté offensif, on y récolte des identifiants en clair et on cartographie une
> cible ; côté défensif, on y reconstitue une intrusion paquet par paquet. Le même fichier
> de capture (`.pcap`) sert l'attaquant et l'analyste — seule l'intention diffère.

**Analogie directrice.** Une capture réseau est l'**enregistrement de toutes les
communications** passant par un point. Wireshark est la table d'écoute avec transcription
complète et surlignage ; tcpdump est le micro discret qu'on pose et qu'on relève ; tshark
est le même micro, mais scriptable pour traiter des milliers d'heures d'enregistrement
automatiquement.

---

## 1. Trois outils, une même matière

Tous manipulent des **paquets**, souvent stockés dans un fichier **`.pcap`** (*packet
capture*).

| Outil | Interface | Force | Quand l'utiliser |
|---|---|---|---|
| **Wireshark** | Graphique | Analyse visuelle, dissection, suivi de flux | Investigation fine, apprentissage |
| **tcpdump** | Ligne de commande | Léger, partout, capture rapide | Sur un serveur, une cible, sans GUI |
| **tshark** | Ligne de commande | Wireshark scriptable | Automatiser, traiter en masse |

> **Le réflexe de terrain.** On **capture** souvent avec tcpdump (léger, présent sur presque
> toute machine Linux) et on **analyse** avec Wireshark (sur sa propre machine, confort
> visuel). tshark comble le milieu quand il faut automatiser sans interface.

---

## 2. tcpdump — capturer en ligne de commande

```bash
# --- Capture ---
sudo tcpdump -i eth0                     # écouter l'interface eth0
sudo tcpdump -i eth0 -w capture.pcap     # écrire dans un fichier (-w)
sudo tcpdump -i eth0 -c 100              # s'arrêter après 100 paquets
sudo tcpdump -i any                      # toutes les interfaces

# --- Lecture d'un fichier ---
tcpdump -r capture.pcap                  # relire un pcap
tcpdump -r capture.pcap -n               # SANS résolution DNS (plus rapide, plus lisible)
tcpdump -r capture.pcap -A -n            # payload en ASCII (lire du HTTP)
tcpdump -r capture.pcap -X -n            # hexa + ASCII côte à côte
tcpdump -r capture.pcap -v -n            # verbeux (TTL, IP ID, flags…)
tcpdump -r capture.pcap -e               # en-têtes Ethernet (adresses MAC)
```

Options les plus utiles :

| Option | Effet |
|---|---|
| `-i <interface>` | Interface d'écoute (`-i any` = toutes) |
| `-r <fichier>` | Lire un pcap au lieu d'écouter |
| `-w <fichier>` | Écrire la capture dans un pcap |
| `-n` | Pas de résolution DNS/ports (plus rapide, plus clair) |
| `-A` | Afficher le payload en ASCII |
| `-X` | Payload en hexa **et** ASCII |
| `-v` / `-vv` | Verbeux (TTL, IP ID, flags) |
| `-c N` | S'arrêter après N paquets |
| `-e` | Afficher les en-têtes de liaison (MAC) |

### Filtres BPF (à la capture)

Les filtres **BPF** sélectionnent les paquets *au moment de la capture* — syntaxe partagée
avec Wireshark côté capture :

```bash
tcpdump -r capture.pcap host 192.168.1.1          # trafic d'/vers une IP
tcpdump -r capture.pcap src host 10.0.0.5         # source uniquement
tcpdump -r capture.pcap dst host 10.0.0.5         # destination uniquement
tcpdump -r capture.pcap port 445                  # un port précis
tcpdump -r capture.pcap portrange 8000-8100       # une plage
tcpdump -r capture.pcap tcp                        # un protocole
tcpdump -r capture.pcap 'tcp port 80 and host 10.0.0.1'   # combinaison
tcpdump -r capture.pcap 'tcp[tcpflags] & tcp-syn != 0'    # paquets SYN
tcpdump -r capture.pcap net 192.168.1.0/24        # un sous-réseau
```

---

## 3. Wireshark — l'analyse visuelle

Wireshark ouvre un `.pcap` et le décortique en trois panneaux : la **liste** des paquets, le
**détail** par couches (Ethernet → IP → TCP → HTTP), et les **octets bruts**.

### Filtres d'affichage (≠ filtres de capture !)

**Distinction cruciale** : les filtres **de capture** (BPF, `host 1.1.1.1`) décident ce
qu'on *enregistre* ; les filtres **d'affichage** (syntaxe Wireshark, `ip.addr == 1.1.1.1`)
décident ce qu'on *montre* d'une capture déjà faite. Confondre les deux syntaxes est
l'erreur du débutant.

```
ip.addr == 10.10.10.5              # tout paquet avec cette IP (source OU dest)
ip.src == 10.10.10.5               # source précise
tcp.port == 443                    # un port
http                               # uniquement le protocole HTTP
http.request.method == "POST"      # les requêtes POST (souvent des identifiants)
dns                                # les requêtes DNS
tcp.flags.syn == 1 && tcp.flags.ack == 0   # les SYN (débuts de connexion → scans)
frame contains "password"          # tout paquet contenant le mot "password"
tcp.stream eq 3                    # isoler une conversation TCP entière
```

### Suivre un flux (*Follow Stream*)

La fonction reine : clic droit sur un paquet → **Follow → TCP Stream** reconstitue **toute
la conversation** entre deux machines, dans l'ordre, lisible. Sur du HTTP ou du FTP en clair,
on y lit directement identifiants, requêtes et réponses.

> **Penser comme un agent — la moisson d'identifiants.** Sur une capture contenant du trafic
> **en clair**, quelques filtres suffisent à récolter des secrets :
> - `http.request.method == "POST"` → les formulaires de connexion (identifiants dans le
>   corps).
> - `ftp` → les commandes `USER` et `PASS` s'affichent en toutes lettres.
> - `telnet` → toute la session, frappe par frappe.
> - *Follow TCP Stream* sur l'un d'eux → la conversation complète.
>
> C'est la démonstration vivante du chapitre 06 : un protocole en clair est une
> conversation offerte à qui écoute. C'est aussi pourquoi l'attaquant ARP-spoofe (chapitre
> 06) pour d'abord faire **passer** le trafic des victimes par sa machine.

---

## 4. tshark — Wireshark scriptable

tshark applique la puissance de Wireshark en ligne de commande, donc **automatisable** :

```bash
tshark -r capture.pcap                                   # lire un pcap
tshark -r capture.pcap -Y "http.request.method==POST"    # filtre d'AFFICHAGE (-Y)
tshark -r capture.pcap -Y "dns" -T fields -e dns.qry.name  # extraire les noms DNS demandés
tshark -r capture.pcap -q -z conv,tcp                    # statistiques : conversations TCP
tshark -r capture.pcap -T fields -e ip.src -e ip.dst | sort | uniq -c | sort -rn
#   → top des couples source/destination (qui parle le plus à qui)
```

> **Penser comme un agent — tshark pour l'échelle.** Face à une capture de plusieurs Go,
> l'œil humain abdique. tshark extrait en une ligne *tous* les domaines DNS interrogés (utile
> pour repérer un domaine de C2 ou une exfiltration), *tous* les User-Agents, *toutes* les
> IP contactées. On chaîne ensuite avec les outils du chapitre 01 (`sort | uniq -c | sort
> -rn`) pour faire ressortir l'anomalie : le domaine contacté 4000 fois, l'IP qui n'a émis
> qu'un seul paquet étrange.

---

## 5. Extraction d'IOC — d'une capture aux indicateurs

Un **IOC** (*Indicator of Compromise*) est une trace exploitable : IP, domaine, hash,
chaîne. Les extraire d'une capture est le cœur de l'analyse.

```bash
# En-têtes HTTP lisibles
tcpdump -r capture.pcap -A -n 2>/dev/null | grep -aE "^(GET|POST|Host|User-Agent)"

# User-Agents (identifient le client/malware)
tcpdump -r capture.pcap -A -n 2>/dev/null | grep -a "User-Agent:" | sort -u

# Hôtes contactés
tcpdump -r capture.pcap -A -n 2>/dev/null | grep -a "Host:" | sort -u

# URL complètes
tcpdump -r capture.pcap -A -n 2>/dev/null | grep -oaE 'https?://[^ "]+' | sort -u

# Chaînes Base64 longues (candidates au décodage — souvent des charges)
tcpdump -r capture.pcap -A -n 2>/dev/null | grep -oaE '[A-Za-z0-9+/]{40,}={0,2}' | sort -u
```

> **Le workflow défensif type.** *Détecter* une alerte (un IDS a levé un drapeau) →
> *isoler* la capture correspondante → *lire* le payload (`tcpdump -A`) → *extraire* les IOC
> (`grep -oaE`) → *décoder* les charges (`base64 -d`) → *contextualiser* (IP ID, TTL, ports).
> C'est le pont entre ce chapitre et [[26-defense-pare-feu-ids]] (Snort) et
> [[28-malware-analyse-statique]] (décoder la charge).

---

## 6. Désobéir

- **On te dit « c'est chiffré, la capture est inutile ».** Même chiffrée, une capture livre
  les **métadonnées** (qui, quand, combien), le **SNI** (quel site), les **certificats**, et
  révèle un TLS mal configuré. On capture d'abord, on trie ensuite (voir
  [[07-reseau-protocoles-securises]]).
- **On te dit « ce trafic est normal ».** Le « normal » est précisément ce derrière quoi se
  cache le malveillant : un tunnel dans du DNS, une exfiltration dans de l'HTTPS, un C2 qui
  imite un CDN. L'agent défensif suspecte la régularité trop parfaite (des connexions
  *battantes*, à intervalle fixe = *beaconing* de malware).
- **On te dit « il faut être root pour capturer ».** Souvent vrai — mais un compte du groupe
  `wireshark`, ou une interface déjà en mode moniteur, ou une capture déjà écrite par
  quelqu'un d'autre dans `/tmp` contournent l'obstacle. La contrainte de privilège a des
  angles.
- **On te dit « le filtre de capture n'a rien gardé ».** Vérifie que tu n'as pas confondu
  filtre de **capture** (BPF) et filtre d'**affichage** (Wireshark) : un `ip.addr==` en BPF
  ne matche rien, un `host` en filtre d'affichage non plus. La moitié des « 0 paquet » vient
  de là.

> **Principe.** Une capture réseau est une **vérité brute** : contrairement aux logs qu'on
> peut effacer (chapitre 02), elle enregistre ce qui s'est *réellement* passé sur le fil.
> L'attaquant s'en sert pour voler ce qui passe en clair ; le défenseur s'en sert pour
> prouver l'intrusion que les logs effacés voulaient cacher. Qui contrôle le point de
> capture voit tout — d'où l'importance, des deux côtés, de savoir *où* se placer.

---

## À retenir

1. **Capturer avec tcpdump** (léger, partout), **analyser avec Wireshark** (visuel),
   **automatiser avec tshark**.
2. **Filtre de capture (BPF, `host`) ≠ filtre d'affichage (`ip.addr==`)** : ne pas
   confondre les syntaxes.
3. **`-n`** partout : pas de résolution DNS, plus rapide et lisible.
4. **Follow TCP Stream** reconstitue une conversation entière — identifiants en clair
   compris.
5. **En clair = moisson** : `http POST`, `ftp`, `telnet` livrent les secrets.
6. **tshark + `sort | uniq -c`** fait ressortir l'anomalie dans des captures massives.
7. La capture est une **vérité brute** que les logs effacés ne peuvent pas contredire.

---

## Voir aussi

- [[06-reseau-modeles-protocoles]] — les protocoles et couches qu'on observe
- [[07-reseau-protocoles-securises]] — ce que le chiffrement laisse (ou non) fuiter
- [[26-defense-pare-feu-ids]] — Snort : des règles qui détectent dans ce même trafic
- [[28-malware-analyse-statique]] — décoder les charges extraites d'une capture
- [[01-linux-ligne-de-commande]] — `grep`/`sort`/`uniq` pour trier les extractions
- Fiches salles : [[../salles/wireshark-the-basics]], [[../salles/tcpdump-the-basics]], [[../salles/tshark-challenge-i]]
