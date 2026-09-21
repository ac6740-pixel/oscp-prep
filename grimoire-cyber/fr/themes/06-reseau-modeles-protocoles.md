---
titre: "Réseau — Modèles, protocoles et ports"
theme: "Réseau"
niveau: "Fondamental → Intermédiaire"
langue: fr
salles_liees:
  - "Networking Essentials"
  - "Networking Core Protocols"
tags: [reseau, osi, tcp-ip, ip, dhcp, arp, icmp, dns, http, ftp, smtp, ports, nat]
maj: 2026-09-20
---

# Réseau — Modèles, protocoles et ports

> **En une phrase.** Toute attaque distante voyage par le réseau. Comprendre *comment*
> deux machines se parlent — les couches qu'un paquet traverse, les protocoles qu'il porte,
> les ports où il frappe — c'est comprendre la surface d'attaque elle-même. Un port ouvert
> est une porte ; un protocole en clair est une conversation qu'on écoute.

**Analogie directrice.** Le réseau est un système postal mondial. L'**adresse IP** est
l'adresse du bâtiment, le **port** est le numéro d'appartement, le **protocole** est la
langue dans laquelle est écrite la lettre. Les **couches** (OSI) sont les services
successifs qui prennent en charge le courrier : l'expéditeur, le tri postal, le camion, la
route, le facteur. À chaque étage, on peut intercepter, lire ou falsifier.

---

## 1. Les deux modèles en couches

Un message ne saute pas d'une machine à l'autre : il **descend** une pile de couches chez
l'expéditeur (chaque couche l'emballe), traverse le réseau, puis **remonte** la pile chez le
destinataire (chaque couche le déballe). Deux modèles décrivent cet empilement.

| # | OSI (théorique, 7 couches) | TCP/IP (réel, 4 couches) | Exemple | Unité |
|---|---|---|---|---|
| 7 | Application | Application | HTTP, DNS, FTP | Données |
| 6 | Présentation | Application | TLS, chiffrement | Données |
| 5 | Session | Application | Sessions | Données |
| 4 | Transport | Transport | **TCP, UDP** | Segment |
| 3 | Réseau | Internet | **IP, ICMP** | Paquet |
| 2 | Liaison | Accès réseau | **Ethernet, ARP, MAC** | Trame |
| 1 | Physique | Accès réseau | Câble, Wi-Fi | Bits |

> **Le réflexe de l'agent : penser en couches.** Une attaque cible toujours une couche
> précise. *ARP spoofing* → couche 2. *IP spoofing* → couche 3. *Scan de ports / SYN
> flood* → couche 4. *Injection SQL / XSS* → couche 7. Savoir à quelle couche on opère, c'est
> savoir quel outil sortir et quelle défense on affronte. « À quelle couche est le
> problème ? » est la première question de tout diagnostic — offensif comme défensif.

---

## 2. Adressage : IP, MAC, sous-réseaux

**L'adresse IP** identifie une machine sur un réseau (couche 3). Deux versions coexistent :

- **IPv4** : `192.168.1.10` — quatre octets, ~4 milliards d'adresses (épuisées).
- **IPv6** : `2001:db8::1` — 128 bits, un espace quasi infini.

**L'adresse MAC** identifie une **carte réseau** physiquement (couche 2) :
`00:0C:29:AB:CD:EF`. Elle est censée être unique et gravée — mais **falsifiable** en une
commande (`macchanger`, `ip link set ... address`). Encore une contrainte qu'on désobéit.

**Adresses privées vs publiques.** Certaines plages sont réservées aux réseaux internes et
non routables sur Internet :

| Plage privée | Usage |
|---|---|
| `10.0.0.0/8` | Grands réseaux d'entreprise |
| `172.16.0.0/12` | Réseaux moyens |
| `192.168.0.0/16` | Réseaux domestiques et petites structures |

**Le CIDR** (`/24`) indique combien de bits définissent le réseau. `192.168.1.0/24` = les
adresses de `192.168.1.1` à `192.168.1.254` (254 hôtes). Un pentesteur lit un `/24` comme
« 254 cibles potentielles à scanner ».

---

## 3. Transport : TCP contre UDP

La couche 4 offre deux transports, au choix opposé :

| | TCP | UDP |
|---|---|---|
| Fiabilité | **Garantie** (accusés de réception, retransmission) | **Aucune** (envoie et oublie) |
| Ordre | Préservé | Non garanti |
| Vitesse | Plus lent | Rapide |
| Connexion | Établie (*handshake*) | Sans connexion |
| Usage | Web, mail, SSH, transfert de fichiers | DNS, DHCP, VoIP, streaming |

**Le *three-way handshake* TCP** — la poignée de main en trois temps qui ouvre toute
connexion TCP :

```
Client                    Serveur
  │──────── SYN ─────────▶│   "Je veux parler" (synchronise)
  │◀────── SYN-ACK ───────│   "D'accord, moi aussi"
  │──────── ACK ─────────▶│   "Parfait, on y va"
  │                       │
  │═════ connexion établie ═══│
```

> **Penser comme un agent — le handshake est la base du scan de ports.** Nmap manipule
> précisément ce handshake pour découvrir les ports ouverts (voir [[09-reseau-nmap]]). Un
> **SYN scan** envoie le SYN, observe la réponse (SYN-ACK = ouvert, RST = fermé) et
> **n'achève jamais** le handshake — discret, car aucune connexion complète n'est loggée.
> Un **SYN flood** envoie des milliers de SYN sans jamais répondre, saturant la table des
> connexions du serveur : c'est un déni de service (couche 4). Comprendre les trois flèches,
> c'est comprendre la moitié des attaques réseau.

---

## 4. Les protocoles de service (couche 2/3)

Ces protocoles font fonctionner le réseau local lui-même :

| Protocole | Rôle | Analogie |
|---|---|---|
| **DHCP** | Attribue automatiquement une IP à une machine qui arrive | Le concierge qui donne un numéro d'appartement au nouvel arrivant |
| **ARP** | Traduit une IP (couche 3) en MAC (couche 2) sur le réseau local | L'annuaire qui associe « appartement 10 » au nom sur la boîte aux lettres |
| **ICMP** | Messages de contrôle et diagnostic (`ping`, `traceroute`) | Les accusés « colis non livrable », le sondage de route |
| **NAT** | Traduit les IP privées en une IP publique partagée | Le standard téléphonique d'une entreprise (un seul numéro pour cent postes) |

> **Penser comme un agent — l'empoisonnement ARP.** ARP est **naïf par conception** : une
> machine croit sur parole quiconque répond « c'est moi qui ai cette IP ». Un attaquant sur
> le réseau local envoie de fausses réponses ARP pour se faire passer pour la passerelle :
> tout le trafic des victimes transite alors **par lui** (*Man-in-the-Middle*). Il peut
> lire, modifier, injecter. Aucune faille logicielle — juste un protocole qui fait confiance
> sans vérifier. C'est le cas d'école du chapitre [[08-reseau-analyse-trafic]].

> **ICMP et la reconnaissance.** `ping` (ICMP echo) dit si un hôte est en ligne ;
> `traceroute` révèle le chemin réseau, machine par machine. Mais ICMP sert aussi de canal
> **d'exfiltration** discret (*ICMP tunneling*) : on cache des données dans le champ de
> données des paquets ping, que peu de pare-feu inspectent.

---

## 5. Les protocoles applicatifs (couche 7) et leurs ports

C'est ici que vivent les services qu'on attaque. Un **port** identifie le service visé sur
une machine. Les connaître par cœur, c'est lire un résultat de scan en un clin d'œil.

| Port | Protocole | Rôle | En clair ? |
|---|---|---|---|
| **20/21** | FTP | Transfert de fichiers | **Oui** — identifiants sniffables |
| **22** | SSH | Shell distant sécurisé | Non (chiffré) |
| **23** | Telnet | Shell distant | **Oui** — tout en clair, à bannir |
| **25** | SMTP | Envoi d'e-mail | **Oui** (historiquement) |
| **53** | DNS | Résolution de noms | **Oui** — tunneling, exfiltration |
| **67/68** | DHCP | Attribution d'IP | — |
| **80** | HTTP | Web | **Oui** — tout lisible |
| **110** | POP3 | Réception d'e-mail | **Oui** |
| **143** | IMAP | Synchronisation d'e-mail | **Oui** |
| **443** | HTTPS | Web chiffré | Non (TLS) |
| **445** | SMB | Partage de fichiers Windows | — (**EternalBlue**, mouvement latéral) |
| **3389** | RDP | Bureau à distance Windows | Non (chiffré) — force brute |

### 5.1 DNS — l'annuaire d'Internet

Le **DNS** traduit `exemple.com` en `93.184.216.34`. Sans lui, il faudrait retenir des IP.

```bash
nslookup exemple.com          # résolution simple
dig exemple.com               # plus détaillé (Linux)
dig exemple.com MX            # les serveurs de messagerie du domaine
dig exemple.com ANY           # tous les enregistrements
whois exemple.com             # propriétaire, dates, contacts du domaine
```

Types d'enregistrements clés : **A** (nom → IPv4), **AAAA** (→ IPv6), **MX** (serveurs
mail), **NS** (serveurs de noms), **CNAME** (alias), **TXT** (texte libre, souvent SPF/DKIM).

> **Penser comme un agent — le DNS, mine de reconnaissance et canal d'exfiltration.** En
> reconnaissance, le DNS révèle l'infrastructure d'une cible : sous-domaines
> (`mail.`, `vpn.`, `dev.`), serveurs mail, plages d'IP. Le **transfert de zone**
> (`dig AXFR`) mal configuré livre parfois *toute* la cartographie DNS d'un coup. Et comme
> le DNS sort de presque tous les réseaux (les pare-feu le laissent passer), il est le canal
> d'**exfiltration** favori : on encode les données volées dans des requêtes de sous-domaines
> (`donneesvolees.attaquant.com`) que le serveur DNS de l'attaquant récupère. Le WHOIS, lui,
> donne noms, e-mails et dates — matière première du *phishing* ciblé.

### 5.2 Les protocoles de messagerie

| Protocole | Rôle |
|---|---|
| **SMTP** (25) | **Envoyer** un e-mail (du client vers le serveur, et entre serveurs) |
| **POP3** (110) | **Télécharger** ses e-mails (puis souvent les supprimer du serveur) |
| **IMAP** (143) | **Synchroniser** ses e-mails (restent sur le serveur, multi-appareils) |

> **POP3 contre IMAP.** POP3 *rapatrie et efface* (un seul appareil, hors-ligne). IMAP
> *synchronise et conserve* (plusieurs appareils, le serveur fait foi). Aujourd'hui IMAP
> domine. En clair, ces trois protocoles exposent identifiants et contenu des mails à
> quiconque écoute — d'où leurs versions chiffrées (voir [[07-reseau-protocoles-securises]]).

---

## 6. Penser comme un agent — le réseau comme surface d'attaque

Tout ce chapitre se résume à une grille de lecture offensive :

| Élément réseau | Ce que l'agent en fait |
|---|---|
| Un **port ouvert** | Une porte : chaque service écoutant est une cible potentielle |
| Un **protocole en clair** (FTP, HTTP, Telnet, POP3) | Une conversation qu'on sniffe : identifiants, données, sessions |
| **ARP** | Se placer en Man-in-the-Middle sur le réseau local |
| **DNS** | Cartographier la cible, puis exfiltrer par un canal toléré |
| **NAT / IP privée** | Une fois *dans* le réseau, tout l'interne devient accessible |
| **ICMP** | Découvrir les hôtes vivants, tunneliser des données |
| Le **handshake TCP** | Scanner discrètement, ou saturer (DoS) |

> **Le fil rouge.** Le réseau a été conçu dans les années 70-80 pour **fonctionner**, pas
> pour **résister**. Une immense partie des protocoles fondateurs (ARP, DNS, HTTP, SMTP,
> Telnet) fait **confiance sans vérifier** et **parle en clair**. La sécurité a été ajoutée
> par-dessus (le « S » de HTTPS, SSH, etc. — chapitre 07). L'agent exploite précisément
> cette couche de confiance native que personne n'a jamais retirée.

---

## 7. Désobéir

- **On te dit « cette adresse MAC est unique et gravée ».** `macchanger -r eth0` la change en
  une seconde. L'identité matérielle « immuable » est un simple champ modifiable — utile pour
  contourner un filtrage MAC ou brouiller les pistes.
- **On te dit « ce service n'écoute qu'en interne ».** Une IP privée n'est inaccessible que
  *depuis l'extérieur*. Une fois un pied dans le réseau (ou un *pivot*), tout l'interne est à
  portée. La frontière intérieur/extérieur est un pare-feu, pas une loi physique.
- **On te dit « le pare-feu bloque tout ».** Il bloque ce qu'on lui a dit de bloquer. Le DNS
  (53) et souvent HTTP/HTTPS (80/443) sortent presque toujours — on fait passer shells et
  exfiltration *dans* ces protocoles autorisés (*tunneling*).
- **On te dit « ce port est fermé ».** Fermé aujourd'hui ne dit rien de *filtré* : un port
  filtré (pas de réponse) cache souvent un service protégé par pare-feu, pas absent. La
  différence entre `closed` et `filtered` (Nmap) est une information à part entière.

> **Principe.** Chaque protocole réseau incarne un compromis entre fonctionner et se
> protéger, tranché à une époque où la menace était théorique. L'agent connaît l'histoire de
> chaque protocole : ce qu'il vérifie, ce qu'il croit sur parole, ce qu'il chiffre, ce qu'il
> laisse en clair. La faille est presque toujours dans ce que le protocole a choisi de **ne
> pas** faire.

---

## À retenir

1. **Penser en couches** : chaque attaque vise une couche (ARP=2, IP=3, scan=4, web=7).
2. **TCP fiable (handshake), UDP rapide sans garantie.** Le handshake SYN/SYN-ACK/ACK est la
   base du scan de ports.
3. **Les ports par cœur** : 21 FTP, 22 SSH, 25 SMTP, 53 DNS, 80 HTTP, 443 HTTPS, 445 SMB,
   3389 RDP.
4. **Protocoles en clair = écoute** : FTP, HTTP, Telnet, POP3/IMAP/SMTP exposent tout.
5. **ARP fait confiance sans vérifier** → Man-in-the-Middle sur le LAN.
6. **Le DNS** cartographie la cible et sert de canal d'exfiltration toléré.
7. La sécurité réseau a été **ajoutée après coup** : la confiance native des vieux
   protocoles est la surface d'attaque.

---

## Voir aussi

- [[07-reseau-protocoles-securises]] — TLS, SSH, VPN : la sécurité ajoutée par-dessus
- [[08-reseau-analyse-trafic]] — capturer et lire ce trafic (Wireshark, tcpdump)
- [[09-reseau-nmap]] — découvrir hôtes, ports et services
- [[31-exploits-notables]] — EternalBlue (SMB/445) et autres
- Fiches salles : [[../salles/networking-essentials]], [[../salles/networking-core-protocols]]
