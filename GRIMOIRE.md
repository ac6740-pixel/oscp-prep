# Grimoire Cybersécurité - Abdoulaye

> Mon carnet de référence personnel : commandes, outils, concepts, techniques.
> En sécurité on ne mémorise pas tout, on note tout pour y revenir, surtout quand on est bloqué.
> Ce fichier grandit à chaque room, chaque CTF, chaque galère résolue.

---

## Mode d'emploi

- **À quoi ça sert :** retrouver en 10 secondes une commande, une définition ou une technique déjà croisée.
- **Comment je l'utilise :**
  - J'ajoute une entrée DÈS que je croise une commande, un outil ou un concept nouveau.
  - Pour chercher : Ctrl+F (le fichier est en Markdown, lisible partout).
  - Je note avec MES mots, pas du copier-coller que je ne comprends pas.
- **Convention par commande :** ce qu'elle fait, la syntaxe, un exemple concret, l'option à retenir.

---

## Sommaire

1. Méthodologie (workflow d'un test d'intrusion)
2. Outils
3. Commandes par outil
4. Glossaire (concepts & définitions)
5. Techniques par thème
6. Astuces, pièges, à retenir
7. Liens utiles

---

## 1. Méthodologie (workflow d'un test d'intrusion)

> Les grandes étapes. On les enrichira au fil du parcours.

1. **Reconnaissance** : récolter des infos sur la cible.
2. **Énumération / scan** : identifier services, ports, pages, technologies.
3. **Exploitation** : utiliser une faille pour obtenir un accès.
4. **Post-exploitation** : élévation de privilèges, persistance, mouvement latéral.
5. **Reporting** : documenter tout ce qui a été fait et trouvé.

---

## 2. Outils

| Outil | À quoi ça sert | Vu dans |
|---|---|---|
| Gobuster | Découvrir des répertoires/pages/fichiers cachés d'un site web par brute-force | Offensive Security Intro |

---

## 3. Commandes par outil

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

**Options utiles :**
- `dir` : mode découverte de répertoires/fichiers (autres modes : `dns`, `vhost`)
- `-u` : URL de la cible
- `-w` : wordlist (le dictionnaire de noms à tester)
- `-x php,txt,html` : tester aussi ces extensions de fichiers
- `-t 50` : nombre de threads (va plus vite)

**Idée clé :** Gobuster teste des milliers de noms d'une wordlist pour trouver les pages qui existent mais ne sont pas affichées publiquement (ex : une page /admin cachée).

**Attention (erreur classique) :** Gobuster ne sert PAS à casser des mots de passe. Il découvre du contenu web caché (pages, dossiers, fichiers). Pour les mots de passe, ce sont d'autres outils (Hydra en ligne, John/Hashcat hors ligne).

---

### Commandes Linux de base (Linux Fundamentals Part 1)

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

> À compléter à la reprise (2e moitié de Part 1) : recherche de fichiers (`find`, `grep`) et opérateurs du shell (`&&`, `>`, `>>`).

---

### Windows : système, ligne de commande et Active Directory (exploré le 28/06)

**Commandes système et invite de commande (cmd) :**

| Commande | Ce qu'elle fait |
|---|---|
| `compmgmt.msc` | Ouvre la Gestion de l'ordinateur (Computer Management) |
| `msconfig` | Ouvre la Configuration système. L'onglet **Outils** liste des commandes système avec leur chemin complet |
| `systeminfo` | Affiche les infos système : nom d'hôte, OS, build, fabricant, RAM... |
| `ver` | Affiche la version complète de Windows (Majeur.Mineur.Build.**Révision**). C'est `ver` qui donne la révision, pas `systeminfo` |
| `ipconfig /all` | Affiche la config réseau **détaillée** (toutes interfaces, DNS, DHCP, adresse MAC) |
| `driverquery` | Liste les pilotes installés |
| `<commande> /?` | Affiche l'aide et les options d'une commande. Réflexe universel Windows (équivalent de `--help` / `man`) |
| `help` | Liste / aide des commandes de l'invite |
| `cls` | Efface l'écran de l'invite de commande |

**Active Directory (via PowerShell) :**

- Réinitialiser le mot de passe d'un utilisateur :
```
Set-ADAccountPassword <user> -Reset -NewPassword (Read-Host -AsSecureString -Prompt 'New Password')
```
- **Délégation de contrôle** (Delegate Control) : donner à un utilisateur des droits précis sur une OU (ex : autoriser Phillip à reset les mots de passe de l'OU Sales). Clic droit sur l'OU puis Delegate Control.
- **Piège classique :** les droits d'un utilisateur sont chargés à l'**ouverture de session**. Si tu délègues un droit pendant qu'il est connecté, il doit se **déconnecter/reconnecter** pour en profiter, sinon `Access is denied`.
- **Politique de complexité :** AD refuse les mots de passe faibles (`ADPasswordComplexityException`). Il faut de la longueur + 3 catégories parmi majuscule/minuscule/chiffre/spécial, et surtout pas le nom du compte dedans.

**Lire une erreur PowerShell (champ `CategoryInfo`) :**

| Ce que tu vois | Ce que ça veut dire |
|---|---|
| `InvalidArgument` / `ParameterBindingException` | Erreur de **syntaxe** : commande mal formée |
| `PermissionDenied` / `UnauthorizedAccessException` / `Access is denied` | Problème de **droits** : pas la permission |
| `InvalidData` / `ADPasswordComplexityException` | La **donnée** fournie viole une règle (ici, mot de passe trop faible) |

> Savoir lire le type d'erreur, c'est savoir où chercher. Une erreur de syntaxe ne se règle pas comme une erreur de droits.

**Sécurité (BitLocker / TPM) :**
- **BitLocker** : chiffrement du disque dur.
- **TPM** : puce qui stocke la clé de chiffrement en sécurité et la fournit au démarrage.
- Sans TPM 1.2+ : la **startup key** (clé de démarrage) est stockée sur un **lecteur USB amovible**.

**Astuce transverse :** `Ctrl+F` dans le navigateur pour retrouver un mot dans le texte d'une room.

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
- **Test d'intrusion / pentest** : mission autorisée où on attaque un système pour évaluer sa sécurité, dans un cadre légal.
- **Ethical hacking (hacking éthique)** : utiliser les techniques de hacking légalement et avec autorisation.
- **Vulnérabilité** : une faiblesse d'un système qu'un attaquant peut exploiter.
- **Brute-force** : tout essayer automatiquement jusqu'à trouver (ici des noms de pages, ailleurs des mots de passe).
- **Énumération de répertoires (directory busting)** : utiliser une wordlist pour découvrir les pages/dossiers cachés d'un site.
- **Wordlist (dictionnaire)** : un fichier texte contenant une longue liste de mots/noms à tester.
- **Flag (drapeau)** : une chaîne de caractères secrète à trouver, qui prouve qu'on a réussi le challenge.

---

## 5. Techniques par thème

### Énumération web
- **Trouver les pages cachées d'un site :** lancer Gobuster avec une wordlist sur l'URL cible. Les pages trouvées (ex : /admin) sont des points d'entrée potentiels.

### Élévation de privilèges
- (à compléter)

### Active Directory
- (à compléter, gros morceau pour l'OSCP)

---

## 6. Astuces, pièges, à retenir

- Toujours bien ÉNUMÉRER avant d'attaquer. Une grande partie du pentest, c'est de l'énumération patiente.
- (à enrichir au fil des galères)

---

## 7. Liens utiles

- Room faite : Offensive Security Intro (https://tryhackme.com/room/offensivesecurityintro)
- (cheatsheets externes à ajouter)

---

> **Portabilité :** ce fichier est en Markdown, lisible partout. Pour l'avoir sur tous mes appareils, le synchroniser via un dossier cloud (OneDrive/Drive) ou l'ouvrir dans Obsidian (qui a une app mobile).
