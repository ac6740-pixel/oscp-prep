---
titre: "Réseau — Nmap : découverte et scan"
theme: "Réseau"
niveau: "Intermédiaire"
langue: fr
salles_liees:
  - "Nmap: The Basics"
tags: [reseau, nmap, scan, ports, decouverte, nse, enumeration, reconnaissance]
maj: 2026-09-20
---

# Réseau — Nmap : découverte et scan

> **En une phrase.** Avant d'attaquer, il faut **savoir ce qui existe** : quelles machines
> sont en ligne, quels ports elles ouvrent, quels services et quelles versions écoutent
> derrière. **Nmap** (*Network Mapper*) est l'outil qui répond à ces questions — la première
> étape de presque tout engagement offensif, et le geste que tout défenseur doit apprendre à
> détecter.

**Analogie directrice.** Nmap, c'est le repérage d'un cambrioleur professionnel avant le
casse : il fait le tour du bâtiment (découverte d'hôtes), note chaque porte et fenêtre
(ports), teste lesquelles sont ouvertes ou verrouillées (état des ports), et lit les
plaques des serrures pour connaître la marque et le modèle (détection de version — donc les
failles connues). On ne force jamais une porte avant de l'avoir repérée.

---

## 1. La logique en trois temps

Tout usage de Nmap suit la même progression :

```
1. DÉCOUVERTE D'HÔTES   Qui est en ligne sur le réseau ?          (couche 3)
2. SCAN DE PORTS        Quels ports sont ouverts sur ces hôtes ?  (couche 4)
3. DÉTECTION            Quel service, quelle version, quel OS ?    (couche 7)
```

Chaque étape affine la précédente : on découvre les hôtes vivants, puis on scanne *leurs*
ports, puis on identifie *ces* services. On ne scanne pas 65 535 ports sur 254 machines à
l'aveugle — on cible.

---

## 2. Découverte d'hôtes — qui est en ligne

```bash
nmap -sn 192.168.1.0/24          # SCAN PING : qui répond sur le sous-réseau (aucun port)
nmap -sn 10.10.10.1-50           # une plage d'IP
nmap -Pn 10.10.10.5              # NE PAS pinger : traiter l'hôte comme vivant d'office
```

| Option | Rôle |
|---|---|
| `-sn` | Découverte seule (ping scan), sans scan de ports |
| `-Pn` | Sauter la découverte : supposer l'hôte en ligne et scanner quand même |
| `-PR` | Découverte par ARP (réseau local, la plus fiable et rapide) |

> **Penser comme un agent — `-Pn`, la désobéissance au pare-feu.** Beaucoup d'hôtes sont
> configurés pour **ne pas répondre au ping** (ICMP bloqué). Nmap les croit alors « hors
> ligne » et ne les scanne pas. `-Pn` dit à Nmap : « ignore le silence, scanne quand même ».
> On ne se fie pas à l'absence de réponse — un hôte muet est souvent un hôte protégé, donc
> intéressant. Sur un réseau local, `-PR` (ARP) est imparable : ARP fonctionne même quand
> ICMP est bloqué (chapitre 06).

---

## 3. Scan de ports — quelles portes sont ouvertes

```bash
nmap 10.10.10.5                  # scan par défaut : 1000 ports TCP les plus courants
nmap -p 80,443,22 10.10.10.5     # ports précis
nmap -p 1-1000 10.10.10.5        # une plage
nmap -p- 10.10.10.5              # TOUS les 65535 ports (long mais exhaustif)
nmap -F 10.10.10.5               # rapide : les 100 ports les plus courants
nmap --top-ports 20 10.10.10.5   # les 20 ports les plus fréquents
```

### Les types de scan

```bash
nmap -sS 10.10.10.5              # SYN scan (semi-ouvert) : rapide, discret — DÉFAUT en root
nmap -sT 10.10.10.5              # Connect scan : handshake complet — sans root, plus bruyant
nmap -sU 10.10.10.5              # UDP scan : lent mais révèle DNS, SNMP, DHCP…
```

> **Le SYN scan (`-sS`) et le handshake.** Rappel du chapitre 06 : Nmap envoie un **SYN**,
> lit la réponse, et **n'achève jamais** le handshake (il envoie un RST au lieu du ACK
> final). Résultat : SYN-ACK = **port ouvert**, RST = **port fermé**, pas de réponse =
> **filtré** (pare-feu). C'est discret car aucune connexion complète n'est établie ni
> loggée par l'application. Le `-sT` (connect), lui, achève le handshake : plus bruyant, mais
> le seul possible sans les droits root.

### Les états de port — la nuance qui compte

| État | Signification |
|---|---|
| **open** | Un service écoute activement — une cible |
| **closed** | Le port répond mais aucun service n'écoute |
| **filtered** | **Aucune réponse** : un pare-feu bloque — le port peut cacher un service |

> **`closed` ≠ `filtered` — désobéir à l'apparence.** Un port `filtered` n'est pas « rien » :
> c'est un service **délibérément protégé** par un pare-feu, donc souvent quelque chose qui
> mérite d'être caché. La différence entre les deux est une information de renseignement à
> part entière : `closed` dit « pas de service », `filtered` dit « service + protection ».

---

## 4. Détection de version et d'OS — lire les plaques

```bash
nmap -sV 10.10.10.5              # VERSION des services (Apache 2.4.41, OpenSSH 8.2…)
nmap -O 10.10.10.5              # deviner le système d'exploitation
nmap -A 10.10.10.5             # AGRESSIF : -sV + -O + scripts + traceroute
```

> **Penser comme un agent — la version *est* la vulnérabilité.** `-sV` est l'option la plus
> précieuse : connaître **`OpenSSH 7.2`** ou **`vsftpd 2.3.4`**, c'est pouvoir chercher
> immédiatement les CVE associées (`searchsploit`, la base Exploit-DB). Un service à jour est
> une impasse ; un service obsolète est une porte. La détection de version transforme une
> liste de ports en une **liste d'exploits potentiels**. `vsftpd 2.3.4`, par exemple, est
> tristement célèbre pour sa porte dérobée intégrée.

---

## 5. NSE — les scripts, la vraie puissance

Le **NSE** (*Nmap Scripting Engine*) transforme Nmap d'un scanner en une plateforme
d'énumération et d'exploitation légère. Des centaines de scripts prêts à l'emploi.

```bash
nmap -sC 10.10.10.5                          # scripts par défaut (sûrs et utiles)
nmap --script vuln 10.10.10.5                # chercher des vulnérabilités connues
nmap --script smb-enum-shares 10.10.10.5     # énumérer les partages SMB
nmap --script http-enum 10.10.10.5           # découvrir des répertoires web
nmap --script ftp-anon 10.10.10.5            # tester l'accès FTP anonyme
nmap -p 445 --script smb-vuln-ms17-010 10.10.10.5  # tester EternalBlue !
```

Les scripts sont rangés par catégorie : `default`, `safe`, `vuln`, `exploit`, `brute`,
`discovery`, `auth`. `--script vuln` à lui seul repère quantité de failles classiques.

---

## 6. Timing, sortie et discrétion

```bash
# --- Vitesse (T0 = paranoïaque/lent … T5 = insensé/bruyant) ---
nmap -T4 10.10.10.5              # rapide, bon défaut sur un réseau stable
nmap -T2 10.10.10.5              # lent, discret (contre les IDS)

# --- Sortie (garder une trace exploitable) ---
nmap -oN scan.txt 10.10.10.5     # texte normal
nmap -oG scan.grep 10.10.10.5    # format greppable (pour scripts)
nmap -oX scan.xml 10.10.10.5     # XML (pour d'autres outils)
nmap -oA scan 10.10.10.5         # les trois formats d'un coup

# --- Évasion (contre pare-feu / IDS) ---
nmap -f 10.10.10.5              # fragmenter les paquets
nmap -D RND:10 10.10.10.5      # leurres : noyer sa vraie IP dans 10 fausses
nmap --source-port 53 10.10.10.5  # se faire passer pour du trafic DNS
nmap -sS -T2 -f 10.10.10.5     # combinaison discrète
```

> **Penser comme un agent — le compromis vitesse/discrétion.** `-T4` va vite mais **hurle**
> dans les logs d'un IDS. `-T2`/`-T1` rampe mais passe souvent sous le radar. Les leurres
> (`-D`) et l'usurpation de port source (`--source-port 53`) exploitent la confiance du
> pare-feu envers certains ports « légitimes » (chapitre 06). Toujours **sauvegarder la
> sortie** (`-oA`) : un scan `-p-` complet prend du temps, on ne le refait pas — et la trace
> sert au rapport.

> **Côté défense.** Un scan Nmap laisse une signature nette : une seule IP qui frappe des
> centaines de ports en quelques secondes. C'est exactement ce que détectent Snort/IDS
> (chapitre [[26-defense-pare-feu-ids]]) : un pic de SYN vers de nombreux ports = scan en
> cours. D'où l'intérêt offensif de ralentir (`-T2`) et de fragmenter.

---

## 7. La commande d'énumération type

Le canevas qu'un pentesteur lance en ouverture sur une cible :

```bash
# 1. Rapide : identifier vite les ports ouverts sur TOUTE la plage
nmap -p- --min-rate 1000 -T4 10.10.10.5 -oN ports.txt

# 2. Approfondi : versions + scripts SEULEMENT sur les ports trouvés ouverts
nmap -p 22,80,445 -sC -sV -A 10.10.10.5 -oN detail.txt
```

> **La méthode en deux temps.** On ne lance pas `-sC -sV -p-` d'un bloc (interminable). On
> **découvre** d'abord tous les ports ouverts (scan léger sur `-p-`), **puis** on lance
> l'artillerie (`-sV -sC -A`) uniquement sur ces ports-là. Rapidité *et* profondeur. C'est
> la traduction directe de la logique en trois temps du §1.

---

## 8. Désobéir

- **On te dit « cet hôte est hors ligne » (pas de ping).** `-Pn` scanne quand même. Le
  silence n'est pas l'absence — c'est souvent une protection, donc une cible.
- **On te dit « ce port est filtré, rien à voir ».** `filtered` signale un service
  *protégé*, pas inexistant. C'est plus intéressant qu'un port fermé, pas moins.
- **On te dit « le pare-feu bloque les scans ».** Fragmentation (`-f`), leurres (`-D`), port
  source usurpé (`--source-port 53`), lenteur (`-T1`) : autant de façons de passer sous ou à
  travers. Le pare-feu applique des règles ; les règles ont des exceptions qu'on habite.
- **On te dit « il faut être root pour scanner ».** Pour le SYN scan (`-sS`), oui. Sans root,
  `-sT` (connect scan) fonctionne — plus bruyant, mais il passe. La contrainte de privilège
  change la *technique*, pas l'objectif.

> **Principe.** Nmap matérialise une vérité de la sécurité : **on n'attaque que ce qu'on a
> d'abord cartographié**. La qualité d'un engagement se joue dans la reconnaissance, pas dans
> l'exploit final. Un agent médiocre lance un exploit au hasard ; un bon agent scanne
> méthodiquement jusqu'à ce que la cible lui révèle son maillon faible — la version obsolète,
> le port oublié, le partage anonyme. Le scan patient bat l'exploit précipité.

---

## À retenir

1. **Trois temps** : découverte d'hôtes (`-sn`) → scan de ports (`-p-`) → détection
   (`-sV -sC`).
2. **`-sS`** (SYN, discret, root) vs **`-sT`** (connect, sans root, bruyant).
3. **`open` / `closed` / `filtered`** : `filtered` = service protégé, pas absent.
4. **`-sV` transforme les ports en vulnérabilités** (version → CVE → exploit).
5. **NSE** (`-sC`, `--script vuln`) : énumération et détection de failles automatisées.
6. **`-Pn`** scanne les hôtes qui ne répondent pas au ping.
7. **Méthode en deux temps** : `-p-` rapide, puis `-sV -sC` sur les ports trouvés.
8. **`-oA`** : toujours sauvegarder ; **`-T2`/`-f`/`-D`** pour la discrétion face aux IDS.

---

## Voir aussi

- [[06-reseau-modeles-protocoles]] — ports, handshake TCP, couches (le socle du scan)
- [[26-defense-pare-feu-ids]] — comment un IDS détecte un scan Nmap
- [[27-defense-scanners-vulnerabilites]] — Nessus/OpenVAS : le cran au-dessus
- [[20-web-enumeration]] — enchaîner sur l'énumération web des services trouvés
- [[31-exploits-notables]] — EternalBlue (`smb-vuln-ms17-010`) trouvé par NSE
- Fiche salle : [[../salles/nmap-the-basics]]
