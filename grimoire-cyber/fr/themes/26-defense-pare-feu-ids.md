---
titre: "Défense — Pare-feu et IDS (Snort)"
theme: "Défense / Blue team"
niveau: "Intermédiaire → Avancé"
langue: fr
salles_liees:
  - "Firewall Fundamentals"
  - "IDS Fundamentals"
  - "Snort Challenge - The Basics"
tags: [defense, pare-feu, ids, ips, snort, regles, signature, detection, reseau]
maj: 2026-09-20
---

# Défense — Pare-feu et IDS (Snort)

> **En une phrase.** Le **pare-feu** décide *qui* peut passer sur le réseau ; l'**IDS/IPS** regarde
> *ce* qui passe et alerte (ou bloque) sur le suspect. Ensemble, ils forment le poste de garde du
> réseau — et **Snort** est l'outil libre de référence pour écrire soi-même les règles qui décident
> ce qui est suspect. C'est le versant défensif direct de l'analyse de trafic (chapitre 08).

**Analogie directrice.** Le **pare-feu** est le videur à l'entrée : il vérifie une **liste**
(cette IP, ce port, oui ou non) mais ne lit pas le contenu des sacs. L'**IDS**, lui, est le
**scanner à rayons X** : il inspecte *ce que contiennent* les paquets et reconnaît la forme d'une
arme (une signature d'attaque). Le premier filtre sur l'identité ; le second sur le contenu.

---

## 1. Le pare-feu — filtrer qui passe

Un **pare-feu** contrôle le trafic réseau selon des **règles** : autoriser ou bloquer selon l'IP
source/destination, le port, le protocole (les notions du chapitre 06).

| Type | Ce qu'il examine | Niveau |
|---|---|---|
| **Filtrage de paquets** (*stateless*) | Chaque paquet isolément (IP, port) | Basique, rapide |
| **À états** (*stateful*) | Le contexte de la connexion (fait-elle partie d'un échange établi ?) | Standard |
| **Applicatif / NGFW** | Le contenu applicatif (couche 7), l'identité, la réputation | Avancé |

> **Penser comme un agent — ce que le pare-feu ne voit pas.** Un pare-feu classique filtre par
> **port et IP**, pas par intention. D'où toutes les évasions du grimoire : le reverse shell
> **sortant** sur le port 443 (chapitre 10) ressemble à du web légitime ; le tunnel dans du DNS
> (chapitre 06) passe par un port toujours ouvert ; le pivoting SSH (chapitre 07) chiffre tout. Le
> pare-feu dit « ce port est autorisé » — il ne sait pas *ce qui* transite dedans. C'est
> précisément le rôle de l'IDS.

---

## 2. IDS vs IPS — détecter ou bloquer

| | **IDS** (Detection) | **IPS** (Prevention) |
|---|---|---|
| Action | **Alerte** (observe et signale) | **Bloque** (agit) |
| Position | En dérivation (copie du trafic) | En coupure (sur le chemin) |
| Risque | Ne stoppe rien | Un faux positif bloque du trafic légitime |
| Analogie | Caméra qui alerte le vigile | Porte blindée qui se verrouille seule |

Deux méthodes de détection (comme au chapitre 22) :

- **Par signatures** : reconnaître un motif d'attaque **connu** (précis, aveugle au nouveau).
- **Par anomalie** : repérer l'écart à la normale (détecte l'inconnu, plus de faux positifs).

---

## 3. Snort — écrire ses propres règles

**Snort** est l'IDS/IPS libre de référence. Il inspecte le trafic (en direct ou depuis un `.pcap`,
chapitre 08) et lève une alerte quand un paquet correspond à une **règle**.

**Anatomie d'une règle Snort :**

```
alert tcp any any -> any 80 (msg:"HTTP détecté"; content:"GET"; sid:1000001; rev:1;)
└─┬─┘ └┬┘ └┬┘ └┬┘ └┬┘└┬┘ └────────────────── options ──────────────────────┘
 action │  IP  │  dir │ port dst
     protocole port src
```

**Le header** (obligatoire, dans l'ordre) :

| Champ | Valeurs |
|---|---|
| **action** | `alert`, `log`, `pass`, `drop`, `reject` |
| **protocole** | `tcp`, `udp`, `icmp`, `ip` |
| **IP / port** | `any`, `192.168.1.0/24`, `80`, `[80,443]`, `!22` |
| **direction** | `->` (unidirectionnel) ou `<>` (bidirectionnel) |

> **Deux pièges de syntaxe à retenir.** `<-` **n'existe pas** : pour « B vers A », on écrit `B -> A`.
> Et même ICMP, qui n'a pas de ports, exige `any` à leur emplacement (`alert icmp any any -> any
> any`), sinon Snort ne sait plus où commence chaque champ.

**Les options les plus utiles :**

```
msg:"Description";          # libellé de l'alerte — toujours en mettre un
content:"GET";              # motif à chercher (SENSIBLE À LA CASSE)
content:"|47 45 54|";       # équivalent en hexadécimal (pipes)
nocase;                     # rend le content précédent insensible à la casse
sid:1000001;                # identifiant unique (≥ 1 000 000 pour les règles maison) — OBLIGATOIRE
rev:1;                      # numéro de révision
flow:established,to_server; # état de la session (évite les faux positifs sur les scans)
dsize:>100;                 # taille du payload
reference:cve,2017-0144;    # traçabilité vers une CVE
```

> **Penser comme un agent — la règle détecte ce qu'on sait décrire.** Écrire une règle Snort force
> à **connaître précisément la signature** de l'attaque : quel octet, à quel endroit, dans quel sens.
> Pour détecter Log4Shell (chapitre 31), il faut savoir que la charge contient `${jndi:` ; pour
> EternalBlue, connaître le motif SMB caractéristique. C'est le chapitre 22 en action : **on ne
> détecte que ce qu'on comprend**. Et réciproquement, l'attaquant qui connaît les règles cherche à
> **varier sa charge** (encodage, casse, fragmentation) pour ne matcher aucune signature — d'où les
> règles PCRE plus souples que le simple `content`.

---

## 4. Lancer Snort et lire la sortie

```bash
# Analyser un pcap avec un fichier de règles (sans préprocesseurs)
sudo snort -c local.rules -r capture.pcap -A console

# Avec la configuration complète (préprocesseurs — requis pour les modificateurs http_*)
sudo snort -c /etc/snort/snort.conf -r capture.pcap -A console

# Valider la syntaxe d'un fichier de règles sans analyser de trafic
sudo snort -c local.rules -T

# Compter les règles distinctes déclenchées
sudo snort -c local.rules -r capture.pcap -A console 2>&1 \
  | grep -oE '\[1:[0-9]+:[0-9]+\]' | sort -u | wc -l
```

> **Ne pas confondre alertes et règles.** Le nombre d'**alertes** (total d'événements) diffère du
> nombre de **règles** distinctes déclenchées (SID uniques). « 5 buts, 2 buteurs » : cinquante
> alertes peuvent venir d'une seule règle bruyante. On compte les SID distincts (`sort -u`) pour
> savoir *quelles* règles ont matché, et les occurrences (`uniq -c`) pour repérer la plus bavarde.

> **Le piège du « 0 alerte sans erreur ».** Si Snort démarre sans erreur mais ne lève aucune alerte,
> c'est une **erreur logique**, pas de syntaxe : la règle ne correspond pas au trafic réel. On
> inspecte alors le pcap (`tcpdump -A`, chapitre 08) pour comparer ce que la règle cherche à ce qui
> passe réellement. Erreur classique : `content:"|67 65 74|"` cherche `get` en minuscules, absent
> d'un vrai trafic HTTP (méthodes en majuscules) — corriger en `"GET"` ou ajouter `nocase`.

---

## 5. Désobéir (les deux côtés)

- **On te dit « le pare-feu bloque les intrusions ».** Il filtre l'**entrée** par port/IP. Un reverse
  shell sortant sur 443 (chapitre 10), un tunnel DNS (chapitre 06) le traversent : ils utilisent des
  canaux autorisés. Le pare-feu voit le port, pas l'intention.
- **On te dit « l'IDS repère les attaques ».** Il repère les attaques **connues** (signatures).
  Varier la charge — encodage, casse, fragmentation (`-f` de Nmap, chapitre 09) — la fait échapper à
  la signature. D'où la détection par anomalie et comportement, plus difficile à contourner.
- **On te dit (côté défense) « ma règle ne lève rien, elle est cassée ».** Vérifie d'abord la
  **logique** avant la syntaxe : compare la règle au trafic réel du pcap. Le « 0 alerte » est presque
  toujours une inadéquation, pas un bug.
- **On te dit « l'IPS bloque tout ce qui est suspect ».** Un IPS trop agressif bloque du trafic
  **légitime** (faux positifs) — un déni de service qu'on peut parfois **provoquer** en usurpant une
  IP de confiance pour la faire bannir. La prévention automatique a ses propres angles morts.

> **Principe.** Le pare-feu et l'IDS incarnent deux confiances : l'un fait confiance à des **règles
> d'identité** (ce port, cette IP), l'autre à un **catalogue de signatures** (cette forme = cette
> attaque). L'agent offensif attaque les deux hypothèses : passer par un canal autorisé (le pare-feu
> ne regarde pas dedans), varier la charge (aucune signature ne matche). L'agent défensif le sait, et
> superpose donc les couches — filtrage **et** signatures **et** anomalie **et** comportement. La
> sécurité d'un poste de garde ne tient jamais à un seul type de contrôle : c'est la **défense en
> profondeur** (chapitre 30) appliquée au réseau.

---

## À retenir

1. **Pare-feu = qui passe** (IP/port) ; **IDS/IPS = ce qui passe** (contenu/signature).
2. Un pare-feu classique **ne voit pas dedans** : reverse shell sur 443, tunnel DNS le traversent.
3. **IDS alerte, IPS bloque** ; détection par **signature** (connu) ou **anomalie** (inconnu).
4. **Règle Snort** : `action proto IP port -> IP port (options; sid; rev;)` — `<-` n'existe pas,
   ICMP exige quand même `any` au port.
5. **Options clés** : `content`/`nocase`, `sid` (≥ 1 000 000), `flow`, `reference:cve`.
6. **Alertes ≠ règles** : compter les SID distincts (`sort -u`), pas les événements.
7. **0 alerte sans erreur = erreur logique** : comparer la règle au pcap réel.

---

## Voir aussi

- [[08-reseau-analyse-trafic]] — le trafic que Snort inspecte (tcpdump/Wireshark)
- [[06-reseau-modeles-protocoles]] — ports, protocoles, le socle des règles
- [[09-reseau-nmap]] — le scan que l'IDS détecte (et l'évasion `-f`/`-T2`)
- [[22-defense-soc]] — l'IDS comme capteur du SOC
- [[31-exploits-notables]] — écrire des règles pour EternalBlue, Log4Shell
- [[../annexes/snort-aide-memoire]] — l'aide-mémoire Snort complet
- Fiches salles : [[../salles/firewall-fundamentals]], [[../salles/ids-fundamentals]], [[../salles/snort-challenge]]
