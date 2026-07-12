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
3. Commandes et systèmes (Linux, Windows, Active Directory)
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
| `python3 -m http.server` | Lancer un mini serveur web pour partager des fichiers | `python3 -m http.server 8000` |

> En cyber : `ssh` sert au mouvement latéral ; `wget` + `python3 -m http.server` servent à transférer ses outils sur la cible ou à exfiltrer des fichiers. Rappel : `wget` télécharge, il faut ensuite `cat` pour LIRE le contenu.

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

| Windows (cmd) | Équivalent Linux | Rôle |
|---|---|---|
| `dir` | `ls` | Lister le contenu d'un dossier |
| `cd` | `cd` | Changer de dossier |
| `type` | `cat` | Afficher le contenu d'un fichier |
| `cls` | `clear` | Nettoyer l'écran |
| `ipconfig` | `ip a` | Configuration réseau |
| `whoami` | `whoami` | Utilisateur courant |
| `net user` | (gestion users) | Lister/gérer les comptes |
| `systeminfo` | `uname -a` | Infos sur le système |

> En cyber : `whoami /priv`, `net user`, `ipconfig /all`, `systeminfo` sont les commandes d'énumération de base sur une cible Windows.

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
- (à enrichir au fil des galères)

---

## 7. Liens utiles

- Room faite : Offensive Security Intro (https://tryhackme.com/room/offensivesecurityintro)
- (cheatsheets externes à ajouter)

---

> **Portabilité :** ce fichier est en Markdown, lisible partout. Pour l'avoir sur tous mes appareils, le synchroniser via un dossier cloud (OneDrive/Drive) ou l'ouvrir dans Obsidian (qui a une app mobile).
