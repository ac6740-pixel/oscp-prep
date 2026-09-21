---
titre: "Annexe — Aide-mémoire Snort"
theme: "Annexe / Référence"
langue: fr
tags: [annexe, snort, ids, regles, syntaxe, depannage]
maj: 2026-09-20
---

# Annexe — Aide-mémoire Snort

Référence rapide pour l'écriture et le dépannage de règles Snort. Complète le chapitre
[[../themes/26-defense-pare-feu-ids]].

---

## Structure d'une règle

```
action protocole IP_src port_src -> IP_dst port_dst (option1:valeur; option2:valeur; sid:XXX; rev:1;)
└───────────────── HEADER ──────────────────────┘ └──────────── OPTIONS ──────────────────────────┘
```

**Règle d'or** : un espace entre chaque champ, et un espace avant la parenthèse ouvrante. Chaque option
se termine par `;`.

### Header

| Champ | Valeurs |
|---|---|
| action | `alert` `log` `pass` `drop` `reject` `sdrop` |
| protocole | `tcp` `udp` `icmp` `ip` |
| IP | `any` `192.168.1.1` `192.168.1.0/24` `!10.0.0.1` `[10.0.0.1,10.0.0.2]` |
| port | `any` `80` `[80,443]` `80:100` `:1024` `1024:` `!80` |
| direction | `->` (unidirectionnel) · `<>` (bidirectionnel) |

> `<-` **n'existe pas**. Pour « B vers A », écrire `B -> A`. ICMP n'a pas de ports mais exige `any`
> à leur emplacement.

---

## Options essentielles

```
msg:"Description lisible";     # libellé — toujours en mettre un
sid:1000001;                   # identifiant unique — OBLIGATOIRE (≥ 1 000 000 pour les règles maison)
rev:1;                         # numéro de révision
content:"GET";                 # texte brut (SENSIBLE À LA CASSE)
content:"|47 45 54|";          # hexadécimal (pipes) — équivalent à "GET"
content:"get"; nocase;         # insensible à la casse
content:"admin"; offset:10;    # commence la recherche à l'octet 10
content:"admin"; depth:20;     # ne cherche que dans les 20 premiers octets
content:!"ldap://";            # NÉGATION — matche si absent
pcre:"/\$\{jndi\:/i";          # expression régulière Perl
flow:established,to_server;    # état de session (évite les faux positifs sur les scans)
dsize:>100;                    # taille du payload
flags:S;                       # flags TCP (S=SYN, A=ACK, F=FIN, R=RST, P=PSH, U=URG)
reference:cve,2017-0144;       # lien vers une CVE
```

**Plages de `sid`** : 1–999 999 (officiel Talos), ≥ 1 000 000 (règles locales), 2xxxxxxx (Emerging
Threats).

**Modificateurs HTTP** (nécessitent le préprocesseur `http_inspect`, donc `-c snort.conf`) :
`http_method`, `http_uri`, `http_header`, `http_cookie`, `http_client_body`, `http_stat_code`.

---

## Lancement

```bash
sudo snort -r capture.pcap -c local.rules -A console      # pcap + règles directes (sans préproc.)
sudo snort -r capture.pcap -c /etc/snort/snort.conf -A console  # avec préprocesseurs (http_*)
snort -r capture.pcap -c local.rules -A console -l .      # rediriger le répertoire de log
sudo snort -c local.rules -T                              # valider la syntaxe seulement
```

### Modes de sortie (`-A`)

| Mode | Destination | Usage |
|---|---|---|
| `console` | Écran | Comptage rapide, lecture immédiate |
| `fast` | `/var/log/snort/alert` | Format compact une ligne |
| `full` | `/var/log/snort/alert` | Détaillé avec en-têtes |
| `cmg` | Écran | Console + dump hexa |

### Compter les règles déclenchées

```bash
sudo snort -c local.rules -r capture.pcap -A console 2>&1 \
  | grep -oE '\[1:[0-9]+:[0-9]+\]' | sort -u | wc -l      # nb de SID distincts
sudo snort -c local.rules -r capture.pcap -A console 2>&1 \
  | grep -oE '\[1:[0-9]+:[0-9]+\]' | sort | uniq -c | sort -rn   # la plus bruyante
```

> **Alertes ≠ règles** : le total d'événements diffère du nombre de SID distincts. « 5 buts,
> 2 buteurs. »

---

## Dépannage

| Message / symptôme | Cause | Correction |
|---|---|---|
| `PortVar Parse error` | Espace manquant avant `(`, ou port mal formé | `any (msg:` · `[80,443]` |
| `Unmatch quote in rule option` | `:` au lieu de `;`, ou guillemet non fermé | `"texte"; sid:` |
| `SID ... duplicates previous rule` | Deux règles avec le même `sid` | Renuméroter, ou commenter la redondante |
| `No preprocessors configured` | `-c local.rules` au lieu de `snort.conf` | Retirer les `http_*`, ou utiliser `snort.conf` |
| **`0 alerte` sans erreur** | **Erreur logique**, pas de syntaxe | Comparer la règle au pcap réel (`tcpdump -A`) |

### Checklist des erreurs fréquentes

- Espace entre chaque champ, et avant `(`
- Liste de ports entre crochets : `[80,443]`
- Direction `->` ou `<>` — jamais `<-`
- Port source présent même pour ICMP (`any`)
- `;` et non `:` pour terminer chaque option
- `sid` unique et ≥ 1 000 000, `rev` présent, `msg` présent
- Casse du `content` correcte, ou `nocase` ajouté

---

## Modèles réutilisables

```
# Extension de fichier dans une URI HTTP
alert tcp any any -> any 80 (msg:"Fichier .torrent"; content:".torrent"; nocase; http_uri; sid:1000001; rev:1;)

# Détection par taille de payload
alert tcp any any -> any any (msg:"Payload 770-855 octets"; dsize:770<>855; sid:1000003; rev:1;)

# Accès SMB avec état de session (base d'EternalBlue)
alert tcp any any -> any 445 (msg:"Acces IPC$"; flow:to_server,established; content:"\\IPC$"; sid:1000004; rev:1;)

# Détection avec négation (évasion Log4Shell)
alert tcp any any -> any any (msg:"jndi sans ldap"; flow:established,to_server; content:"${jndi:"; content:!"ldap://"; sid:1000006; rev:1;)
```

---

## Voir aussi

- [[../themes/26-defense-pare-feu-ids]] — le chapitre complet pare-feu / IDS
- [[../themes/08-reseau-analyse-trafic]] — inspecter le pcap que Snort analyse
- [[../themes/31-exploits-notables]] — détecter EternalBlue et Log4Shell
