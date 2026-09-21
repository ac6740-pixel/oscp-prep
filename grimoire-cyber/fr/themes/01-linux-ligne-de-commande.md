---
titre: "Linux — Fondamentaux et ligne de commande"
theme: "Systèmes / Linux"
niveau: "Fondamental → Intermédiaire"
langue: fr
salles_liees:
  - "Linux Fundamentals Part 1"
  - "Linux Fundamentals Part 2"
  - "Linux Fundamentals Part 3"
  - "Linux Shells"
tags: [linux, shell, bash, cli, filesystem, permissions, redirection, grep, find]
maj: 2026-09-20
---

# Linux — Fondamentaux et ligne de commande

> **En une phrase.** Savoir piloter une machine Linux sans souris, uniquement au
> clavier, est la compétence socle de toute la cybersécurité : le jour où tu obtiens
> un accès sur une cible, tu n'auras qu'un terminal — pas de bureau, pas de fenêtres.

**Analogie directrice.** Le terminal, c'est la salle des machines d'un navire.
L'interface graphique est la passerelle avec ses jolis cadrans ; la ligne de commande
est en dessous, dans la salle des moteurs, là où l'on touche réellement aux vannes.
Un attaquant comme un défenseur travaillent dans la salle des machines.

---

## 1. Pourquoi Linux, et pourquoi partout

Linux n'est pas « un » système : c'est une **famille** de systèmes bâtis autour du même
**noyau** (le *kernel* Linux, créé par Linus Torvalds en **1991**), lui-même inspiré
d'UNIX. On appelle chaque variante une **distribution** (ou *distro*).

| Distribution | Usage typique | Où tu la croiseras |
|---|---|---|
| **Ubuntu / Debian** | Serveurs web, postes, labos | La plus courante ; base de nombreuses cibles |
| **Kali / Parrot** | Tests d'intrusion | Ta machine d'attaque |
| **CentOS / RHEL / Rocky** | Serveurs d'entreprise | Environnements de production |
| **Alpine** | Conteneurs Docker | Microservices, images légères |
| **Android** | Téléphones | Noyau Linux sous le capot |

> **Pourquoi ça compte en sécurité.** La majorité des serveurs web, des équipements
> réseau, des systèmes embarqués et des conteneurs tournent sous Linux. Une cible sur
> deux que tu rencontreras en test d'intrusion est une machine Linux. Maîtriser son
> shell, ce n'est pas optionnel — c'est le terrain.

**Distribution ≠ noyau.** Le noyau gère le matériel (processeur, mémoire, disques,
réseau). La distribution, c'est le noyau **plus** tout l'habillage : gestionnaire de
paquets, environnement de bureau, utilitaires, configuration par défaut. Deux distros
peuvent partager le même noyau et se ressembler très peu en surface.

---

## 2. Anatomie de l'invite de commande (le *prompt*)

Avant toute commande, il faut savoir **lire** la ligne que le terminal t'affiche. Elle
est dense en informations :

```
tryhackme@linux1:~$
└───┬───┘ └──┬──┘└┬┘│
    │        │    │ └── $ = utilisateur normal | # = root (superutilisateur)
    │        │    └──── répertoire courant (~ = dossier personnel /home/tryhackme)
    │        └───────── nom de la machine (hostname)
    └────────────────── nom de l'utilisateur connecté
```

> **Le détail qui sauve.** Le dernier caractère est un signal de danger. `$` = tu es un
> utilisateur ordinaire. **`#` = tu es root**, tu peux tout détruire d'une commande.
> Avant chaque commande sensible, un coup d'œil à ce caractère.

Le `~` (tilde) est un raccourci universel pour **le dossier personnel** de l'utilisateur
courant (`/home/<utilisateur>`). Nous y reviendrons avec les chemins.

---

## 3. Les premières commandes : parler à la machine

### 3.1 `echo` — afficher du texte

`echo` renvoie à l'écran (ou ailleurs, voir les redirections) le texte qu'on lui donne.

```bash
echo Hello
# → Hello

echo "Hello Friend!"
# → Hello Friend!
```

> **Piège des guillemets.** Un mot seul n'a pas besoin de guillemets. Mais dès qu'il y a
> **un espace ou un caractère spécial**, il faut des guillemets, sinon le shell découpe
> ton texte en plusieurs arguments. `echo Hello Friend` marche par chance ; `echo Salut;
> rm fichier` exécuterait `rm fichier` — le `;` sépare deux commandes.

Distinction essentielle entre les deux types de guillemets :

| Écriture | Comportement | Exemple |
|---|---|---|
| `"..."` (doubles) | Interprète les variables | `echo "Bonjour $USER"` → `Bonjour ablo` |
| `'...'` (simples) | Texte **littéral**, rien n'est interprété | `echo 'Bonjour $USER'` → `Bonjour $USER` |

### 3.2 `whoami` — qui suis-je ?

```bash
whoami
# → tryhackme
```

Retourne le nom de l'utilisateur courant. Trivial en apparence, **capital en pratique** :
c'est le premier réflexe après avoir obtenu un accès sur une machine. « Suis-je un simple
utilisateur ou déjà root ? » détermine toute la suite de l'intrusion.

> **Réflexe de terrain.** Le trio de reconnaissance immédiate après un accès :
> `whoami` (qui je suis), `id` (mes groupes et privilèges), `hostname` (où je suis).

---

## 4. Naviguer dans le système de fichiers

Le système de fichiers Linux est un **arbre** unique, qui part de la **racine** notée `/`.
Il n'y a pas de « lecteur C: » comme sous Windows : tout descend d'un seul tronc.

**Analogie.** Le système de fichiers est un immeuble. `/` est le hall d'entrée au
rez-de-chaussée. Chaque `/` suivant est un étage ou une porte. Un **chemin absolu**
part toujours du hall (`/home/ablo/notes.txt`). Un **chemin relatif** part de là où tu te
trouves déjà dans l'immeuble (`notes.txt` si tu es déjà dans le bon appartement).

### 4.1 `pwd` — où suis-je ?

```bash
pwd
# → /home/ubuntu/Documents
```

`pwd` = *print working directory*. Affiche le **chemin absolu** du répertoire courant.
Indispensable quand on se perd : le prompt n'affiche souvent que le nom du dossier, pas
son chemin complet.

### 4.2 `ls` — lister le contenu

```bash
ls                # contenu du répertoire courant
ls Pictures       # contenu de Pictures, sans s'y déplacer
ls -l             # format long : permissions, propriétaire, taille, date
ls -a             # inclut les fichiers cachés (commençant par un .)
ls -la            # les deux combinés — LE réflexe
ls -lh            # tailles lisibles (Ko, Mo, Go) au lieu d'octets bruts
ls -lt            # trié par date de modification (le plus récent en haut)
ls -lS            # trié par taille (le plus gros en haut)
ls -R             # récursif : descend dans tous les sous-dossiers
```

> **Fichiers cachés.** Sous Linux, un fichier dont le nom commence par un **point** (`.`)
> est masqué par défaut. Ce n'est pas de la sécurité — juste une convention pour ranger
> les fichiers de configuration (`.bashrc`, `.ssh/`, `.env`). En audit, `ls -la` est
> obligatoire : les secrets se cachent souvent dans ces fichiers en point.

Décryptage d'une ligne `ls -l` — c'est un tableau dense qu'il faut savoir lire :

```
-rw-r--r--  1  ablo  staff  4096  Sep 20 10:30  notes.txt
└────┬───┘  │  └─┬─┘ └─┬─┘  └─┬─┘  └────┬────┘   └───┬───┘
     │      │    │     │      │         │           └── nom
     │      │    │     │      │         └────────────── date de modification
     │      │    │     │      └──────────────────────── taille (octets)
     │      │    │     └─────────────────────────────── groupe propriétaire
     │      │    └───────────────────────────────────── utilisateur propriétaire
     │      └────────────────────────────────────────── nombre de liens
     └───────────────────────────────────────────────── type + permissions
```

Le premier caractère donne le **type** : `-` fichier, `d` répertoire, `l` lien
symbolique. Les neuf suivants sont les permissions (voir §7).

### 4.3 `cd` — changer de répertoire

```bash
cd Pictures            # entrer dans Pictures (chemin relatif)
cd /home/ablo/Documents # aller à un emplacement précis (chemin absolu)
cd ..                  # remonter d'un niveau (dossier parent)
cd ../..               # remonter de deux niveaux
cd ~                   # revenir au dossier personnel
cd                     # idem : cd sans argument = retour maison
cd -                   # revenir au répertoire PRÉCÉDENT (bascule)
cd /                   # aller à la racine
```

| Raccourci | Signification |
|---|---|
| `.` | Le répertoire **courant** |
| `..` | Le répertoire **parent** (au-dessus) |
| `~` | Le dossier **personnel** (`/home/utilisateur`) |
| `-` | Le répertoire **précédent** (où j'étais juste avant) |
| `/` | La **racine** du système |

> **Piège du `cd -`.** Beaucoup l'ignorent : `cd -` fait la navette entre les deux
> derniers répertoires visités. Extrêmement pratique quand on jongle entre `/var/log` et
> `/etc` pendant une analyse.

### 4.4 `cat` — afficher le contenu d'un fichier

`cat` = *concatenate*. À l'origine conçu pour **coller** des fichiers bout à bout, on
l'utilise surtout pour cracher le contenu d'un fichier à l'écran.

```bash
cat notes.txt                          # affiche le fichier
cat /home/ablo/Documents/todo.txt      # via chemin absolu, sans s'y rendre
cat fichier1 fichier2                  # les deux à la suite (usage d'origine)
cat -n script.sh                       # numérote les lignes
```

> **Pertinence sécurité.** `cat` est l'outil numéro un de la fouille. Mots de passe en
> clair, clés d'API, jetons, drapeaux (*flags*) de CTF, configurations : tout se lit au
> `cat`. Les cibles classiques : `/etc/passwd`, les `.env`, `~/.ssh/id_rsa`,
> `~/.bash_history`, les fichiers de config d'applications web.

> **Piège.** `cat` sur un **fichier binaire** (une image, un exécutable) déverse des
> caractères illisibles et peut dérégler l'affichage du terminal. Si ça arrive, tape
> `reset` puis Entrée pour rétablir. Pour un binaire, utilise plutôt `strings`, `xxd` ou
> `file`.

**Alternatives utiles à connaître :**

| Commande | Usage |
|---|---|
| `less fichier` | Lecture page par page (quitter avec `q`, chercher avec `/`) |
| `head fichier` | Les 10 premières lignes (`head -n 20` pour 20) |
| `tail fichier` | Les 10 dernières lignes |
| `tail -f journal.log` | Suit un fichier **en temps réel** (logs qui défilent) |
| `wc -l fichier` | Compte les lignes |

---

## 5. Rechercher : `find` et `grep`

C'est ici que Linux prend l'avantage. Chercher une aiguille dans une botte de foin de
milliers de fichiers devient une seule ligne de commande.

### 5.1 `find` — chercher des fichiers par leurs attributs

`find` cherche des **fichiers** (par nom, taille, date, permissions…), pas leur contenu.

```bash
find -name passwords.txt          # par nom exact, depuis le dossier courant
find / -name passwords.txt        # depuis la racine (tout le système)
find -name "*.txt"                # par extension (joker * = n'importe quoi)
find /etc -name "*.conf"          # tous les .conf dans /etc
find / -type f -name "*.log"      # uniquement les fichiers (f), pas les dossiers
find / -type d -name "backup"     # uniquement les répertoires (d)
find / -size +100M                # fichiers de plus de 100 Mo
find / -mtime -1                  # modifiés il y a moins de 1 jour
find / -user ablo                 # appartenant à l'utilisateur ablo
```

**Le joker (*wildcard*) `*`** remplace n'importe quelle suite de caractères. `*.txt` =
« tout ce qui finit par .txt ». `rapport*` = « tout ce qui commence par rapport ».

> **La commande qui fait gagner un test d'intrusion.** La recherche de fichiers **SUID**
> — des exécutables qui tournent avec les droits de leur propriétaire, souvent root — est
> un classique de l'escalade de privilèges :
>
> ```bash
> find / -perm -4000 -type f 2>/dev/null
> ```
>
> `-perm -4000` = bit SUID positionné. `2>/dev/null` masque les erreurs « permission
> refusée » qui pollueraient la sortie. Un binaire SUID mal configuré = un chemin direct
> vers root.

> **Piège des permissions.** Sans les droits, `find /` déverse des centaines de lignes
> `Permission denied`. On les évacue avec `2>/dev/null` (voir §6 sur les redirections).

### 5.2 `grep` — chercher DANS le contenu des fichiers

Là où `find` cherche des fichiers, **`grep` cherche du texte à l'intérieur** des
fichiers. C'est probablement la commande la plus puissante de tout l'arsenal.

```bash
grep "erreur" journal.log              # lignes contenant "erreur"
grep "81.143.211.90" access.log        # toutes les visites d'une IP dans un log
grep -i "error" journal.log            # insensible à la casse (error, Error, ERROR)
grep -r "password" /etc/               # récursif : fouille tous les fichiers de /etc
grep -R "PRETTY_NAME" /etc/            # idem (-R suit aussi les liens symboliques)
grep -n "TODO" script.py               # affiche le numéro de ligne
grep -v "info" journal.log             # INVERSE : lignes qui NE contiennent PAS "info"
grep -c "erreur" journal.log           # compte le nombre de lignes correspondantes
grep -w "cat" fichier                  # mot entier (pas "concatenate")
grep -E "erreur|alerte|critique" log   # expression régulière : l'un OU l'autre
grep -A 3 "exception" log              # 3 lignes APRÈS chaque correspondance
grep -B 3 "exception" log              # 3 lignes AVANT
grep -C 3 "exception" log              # 3 lignes avant ET après (contexte)
```

**Exemple concret — retrouver une intrusion dans un journal web :**

```bash
# Combien de requêtes cette IP suspecte a-t-elle envoyées ?
grep -c "185.243.115.47" access.log

# Qu'a-t-elle tenté exactement ?
grep "185.243.115.47" access.log

# Et sans se laisser polluer par les images et le CSS ?
grep "185.243.115.47" access.log | grep -v -E "\.(css|js|png|jpg|ico)"
```

> **Analogie.** `find` est le documentaliste qui retrouve le bon **classeur** d'après son
> étiquette. `grep` est le lecteur qui **ouvre chaque page** de chaque classeur pour
> trouver la phrase exacte. On les combine souvent : trouver les fichiers, puis fouiller
> dedans.

**La combinaison find + grep** (via `xargs`, voir §8) :

```bash
# Chercher le mot "secret" dans tous les fichiers .conf du système
find / -name "*.conf" 2>/dev/null | xargs grep -l "secret" 2>/dev/null
```

---

## 6. Les opérateurs du shell : enchaîner et rediriger

Un opérateur relie des commandes ou détourne leurs flux. C'est ce qui transforme des
commandes isolées en véritables outils.

### 6.1 Enchaînement

| Opérateur | Nom | Comportement |
|---|---|---|
| `;` | Séquence | Exécute A **puis** B, quoi qu'il arrive |
| `&&` | ET logique | Exécute B **seulement si** A a réussi |
| `\|\|` | OU logique | Exécute B **seulement si** A a échoué |
| `&` | Arrière-plan | Lance A **en tâche de fond**, rend la main aussitôt |

```bash
mkdir projet && cd projet          # entre dans projet SEULEMENT si sa création réussit
apt update && apt upgrade          # ne met à niveau que si la mise à jour a marché
ping -c1 cible || echo "hors ligne" # affiche "hors ligne" si le ping échoue
cp gros_fichier.iso /backup/ &     # copie en arrière-plan, terminal libre
```

> **Pourquoi `&&` plutôt que `;`.** Avec `;`, la deuxième commande s'exécute même si la
> première a planté — dangereux. `cd /dossier/inexistant && rm *` ne supprimera **rien**
> si le `cd` échoue, car `&&` bloque. `cd /dossier/inexistant ; rm *` supprimerait les
> fichiers du **répertoire courant** — catastrophe. Le réflexe pro : `&&`.

**Comprendre le code de retour.** Chaque commande renvoie un **code de sortie** : `0` =
succès, tout autre nombre = échec. `&&` et `||` s'appuient dessus. On le lit avec `echo $?`
juste après une commande.

### 6.2 Redirection des flux

Toute commande a **trois flux** :

| Flux | Numéro | Rôle |
|---|---|---|
| **stdin** | 0 | Entrée (ce qu'on lui donne) |
| **stdout** | 1 | Sortie normale (résultat) |
| **stderr** | 2 | Sortie d'erreur (messages d'erreur) |

```bash
echo "hey" > welcome        # ÉCRASE welcome avec "hey" (crée le fichier au besoin)
echo "hello" >> welcome     # AJOUTE "hello" à la fin, sans écraser
commande 2> erreurs.log     # redirige SEULEMENT les erreurs vers un fichier
commande > sortie.txt 2>&1  # redirige sortie ET erreurs vers le même fichier
commande 2>/dev/null        # jette les erreurs dans le "trou noir"
commande < entree.txt       # nourrit la commande avec le contenu d'un fichier
```

> **`>` contre `>>` : la différence à un caractère qui coûte cher.** `>` **écrase** tout
> le contenu existant. `>>` **ajoute** à la fin. Confondre les deux sur un fichier de
> configuration important, et tu l'as vidé. Règle mnémotechnique : deux chevrons = deux
> fois plus prudent, on ajoute.

**`/dev/null`, le trou noir.** C'est un fichier spécial qui avale tout ce qu'on lui
envoie et n'en garde rien. `2>/dev/null` = « fais taire les messages d'erreur ».

### 6.3 Le tube (*pipe*) `|` — le plus important

Le **pipe** `|` prend la **sortie** d'une commande et la **branche en entrée** de la
suivante. C'est le cœur de la philosophie UNIX : de petits outils simples, chaînés,
accomplissent des tâches complexes.

```bash
cat access.log | grep "404" | wc -l        # combien d'erreurs 404 dans le log ?
ls -la | grep ".conf"                       # ne lister que les fichiers .conf
cat /etc/passwd | cut -d: -f1               # extraire uniquement les noms d'utilisateurs
history | grep "ssh"                        # retrouver mes commandes ssh passées
ps aux | grep nginx                         # les processus nginx en cours
cat access.log | sort | uniq -c | sort -rn  # compter et classer les lignes identiques
```

**Analogie.** Le pipe est une chaîne de montage. La première machine sort une pièce
brute, la deuxième la ponce, la troisième la peint. Chaque `|` passe le produit à
l'ouvrier suivant. `cat log | grep erreur | wc -l` = « sors le journal → ne garde que les
erreurs → compte-les ».

---

## 7. Permissions : le modèle de sécurité de Linux

Chaque fichier a un **propriétaire**, un **groupe**, et trois niveaux de permissions.
C'est la pierre angulaire de la sécurité du système.

### 7.1 Lire les permissions

```
-rwxr-xr--
│└┬┘└┬┘└┬┘
│ │  │  └── AUTRES (tout le monde) : r-- = lecture seule
│ │  └───── GROUPE : r-x = lecture + exécution
│ └──────── PROPRIÉTAIRE : rwx = lecture + écriture + exécution
└────────── type : - fichier, d dossier, l lien
```

Trois permissions, trois cibles :

| Lettre | Sur un fichier | Sur un dossier |
|---|---|---|
| **r** (read) | Lire le contenu | Lister les fichiers (`ls`) |
| **w** (write) | Modifier le contenu | Créer/supprimer des fichiers dedans |
| **x** (execute) | Exécuter le fichier | **Entrer** dans le dossier (`cd`) |

> **Piège classique.** Sur un **dossier**, le `x` ne veut pas dire « exécuter » mais
> « traverser ». Sans `x` sur un dossier, tu ne peux pas y entrer même si tu as `r`.
> C'est une source d'erreurs sans fin quand on débute.

### 7.2 La notation octale

Les permissions s'expriment aussi en chiffres, très utilisés avec `chmod` :

| Chiffre | Binaire | Permissions | |
|---|---|---|---|
| 7 | 111 | rwx | lecture + écriture + exécution |
| 6 | 110 | rw- | lecture + écriture |
| 5 | 101 | r-x | lecture + exécution |
| 4 | 100 | r-- | lecture seule |
| 0 | 000 | --- | aucune |

Chaque chiffre = propriétaire, groupe, autres. `chmod 755 script.sh` = `rwxr-xr-x`
(le propriétaire peut tout, les autres lisent et exécutent).

### 7.3 Modifier propriétaires et permissions

```bash
chmod +x script.sh          # rendre exécutable
chmod 600 ~/.ssh/id_rsa      # clé privée : lisible/modifiable par le seul propriétaire
chmod 755 script.sh          # rwx propriétaire, r-x pour les autres
chmod -R 644 /var/www/       # récursif sur toute une arborescence
chown ablo fichier           # changer le propriétaire
chown ablo:staff fichier     # changer propriétaire ET groupe
sudo chown -R www-data /var/www/  # récursif, en tant que root
```

> **Pertinence sécurité — les deux bits qui font gagner un pentest.**
> - **SUID (4000)** : un exécutable qui s'exécute avec les droits de son **propriétaire**,
>   pas de celui qui le lance. Si un binaire appartenant à root a le SUID et peut être
>   détourné, on devient root. Chasse : `find / -perm -4000 -type f 2>/dev/null`.
> - **SGID (2000)** : idem avec les droits du **groupe**.
>
> Une permission `rws` (au lieu de `rwx`) trahit un SUID. C'est la première chose qu'un
> attaquant énumère après un accès.

### 7.4 `sudo` — l'exécution privilégiée

```bash
sudo commande           # exécuter une commande en tant que root
sudo -l                 # LISTER ce que j'ai le droit d'exécuter en sudo
sudo -u ablo commande   # exécuter en tant qu'un autre utilisateur
sudo su                 # devenir root (shell interactif)
```

> **`sudo -l` : le premier réflexe post-accès.** Il révèle exactement quelles commandes
> l'utilisateur courant peut lancer en root. Une seule ligne mal configurée dans le
> fichier `/etc/sudoers` (par exemple `sudo` autorisé sur un éditeur ou un interpréteur)
> ouvre souvent la porte de root. À croiser avec le site **GTFOBins**.

---

## 8. Utilitaires de traitement de texte à connaître

Le shell brille par ses petits outils spécialisés qu'on enchaîne au pipe.

| Commande | Rôle | Exemple |
|---|---|---|
| `wc` | Compter | `wc -l fichier` (lignes), `wc -w` (mots) |
| `sort` | Trier | `sort fichier`, `sort -n` (numérique), `sort -r` (inverse) |
| `uniq` | Dédoublonner (lignes adjacentes) | `sort f \| uniq -c` (compter les occurrences) |
| `cut` | Découper en colonnes | `cut -d: -f1 /etc/passwd` (1er champ, séparateur `:`) |
| `tr` | Remplacer des caractères | `tr 'a-z' 'A-Z'` (mettre en majuscules) |
| `sed` | Éditer un flux | `sed 's/ancien/nouveau/g'` (remplacer) |
| `awk` | Traiter par colonnes | `awk '{print $1}'` (afficher la 1ère colonne) |
| `xargs` | Passer une liste en arguments | `find ... \| xargs grep motif` |
| `tee` | Écrire à l'écran ET dans un fichier | `commande \| tee sortie.txt` |

**Exemple avancé — top 10 des IP dans un journal web :**

```bash
cat access.log | awk '{print $1}' | sort | uniq -c | sort -rn | head -10
#     ↑              ↑                ↑        ↑          ↑          ↑
#   le log      1ère colonne (IP)   trier   compter    classer   les 10 premières
```

Cette seule ligne résume la puissance du shell : cinq outils simples chaînés répondent à
une question d'analyse réelle en une fraction de seconde.

---

## 9. Aide et documentation

On ne retient pas tout — on sait **où chercher**.

```bash
man ls          # manuel complet d'une commande (quitter : q, chercher : /)
ls --help       # aide rapide (résumé des options)
whatis grep     # description en une ligne
apropos réseau  # trouver les commandes liées à un mot-clé
which python3   # où se trouve l'exécutable
type cd         # nature d'une commande (intégrée au shell ? alias ? binaire ?)
```

> **Réflexe pro.** Face à une commande inconnue dans un writeup ou un script, `man` puis
> `--help` **avant** de la lancer en aveugle — surtout si elle touche à des fichiers.

---

## 10. Pièges à retenir

1. **`$` vs `#`** dans le prompt : `#` = tu es root, une erreur devient irréversible.
2. **`>` écrase, `>>` ajoute.** Confondre les deux détruit un fichier.
3. **`;` vs `&&`** : `;` exécute la suite même après un échec ; `&&` s'arrête. Toujours
   préférer `&&` pour les enchaînements à risque.
4. **`x` sur un dossier = traverser**, pas exécuter. Sans lui, `cd` est refusé.
5. **`rm` n'a pas de corbeille.** Pas de récupération. `rm -rf /` (ou une variante par
   variable vide `rm -rf $VIDE/`) peut effacer un système entier. Réfléchir avant Entrée.
6. **La casse compte.** `Fichier.txt` et `fichier.txt` sont deux fichiers différents.
7. **Les espaces dans les noms** cassent les commandes : `cat Mon Fichier` cherche deux
   fichiers. Utiliser des guillemets ou l'échappement : `cat "Mon Fichier"` ou
   `cat Mon\ Fichier`.
8. **`2>/dev/null`** n'efface pas les erreurs, il les cache. Utile pour la lisibilité,
   dangereux quand on débogue : on masque parfois l'indice le plus important.

---

## 11. À retenir — l'essentiel en dix commandes

| Commande | Ce qu'elle fait |
|---|---|
| `pwd` | Où suis-je ? |
| `ls -la` | Que contient ce dossier (tout, même caché) ? |
| `cd` | Me déplacer |
| `cat` / `less` | Lire un fichier |
| `find` | Retrouver un fichier |
| `grep` | Chercher du texte dans des fichiers |
| `chmod` / `chown` | Changer permissions / propriétaire |
| `sudo -l` | Que puis-je faire en root ? |
| `whoami` / `id` | Qui suis-je, quels privilèges ? |
| `\|` (pipe) | Chaîner des outils |

---

## 12. Penser comme un agent

Chaque commande de ce chapitre a deux visages. L'administrateur l'utilise pour gérer sa
machine ; l'attaquant l'utilise pour la retourner contre elle. Reprends la liste avec cet
œil-là :

| Geste « normal » | Lecture offensive / défensive |
|---|---|
| `whoami` / `id` | Mesurer immédiatement mon niveau de privilège après une intrusion |
| `ls -la` | Débusquer les fichiers en point (`.ssh`, `.env`, `.bash_history`) que le propriétaire croyait invisibles |
| `cat /etc/passwd` | Énumérer tous les comptes de la machine — la liste des cibles |
| `find / -perm -4000` | Trouver le binaire SUID mal configuré qui mène à root |
| `sudo -l` | Lire la carte des privilèges qu'on m'a laissés par erreur |
| `grep -r "password" /` | Moissonner les secrets en clair sur tout le disque |
| `history` / `cat ~/.bash_history` | Relire ce que l'administrateur a tapé — souvent un mot de passe passé en argument |
| `>` `>>` | Écrire dans un fichier de conf, une clé `authorized_keys`, un cron — c'est de la persistance |

> **Le réflexe.** Devant n'importe quel mécanisme — une commande, une permission, un
> service, un champ de formulaire — pose-toi toujours les deux questions de l'agent :
> **« qu'est-ce que ça me révèle ? »** et **« comment je le détourne ? »**. Le
> défenseur se pose les mêmes, à l'envers : « qu'est-ce que ça révèle sur moi, et comment
> je bloque le détournement ? ». Un outil n'est jamais neutre ; c'est l'intention qui
> tranche.

## 13. Désobéir

La sécurité, c'est l'art de faire ce que le système ne prévoyait pas. La règle annoncée
est presque toujours une **suggestion**, pas un mur — et le travail de l'agent consiste
à trouver où la suggestion n'est pas réellement appliquée.

- **On te dit « fichier caché ».** Un `.` en tête de nom ne *cache* rien : `ls -a` le
  révèle. La « discrétion » n'était qu'une convention d'affichage — désobéis, regarde.
- **On te dit « permission refusée ».** `find /` te jette des `Permission denied` : le
  système t'annonce une limite. Mais `2>/dev/null` ne supprime pas la limite, il supprime
  le *bruit* — et derrière, un seul fichier lisible par erreur suffit.
- **On te dit « ce champ n'accepte que des chiffres ».** C'est une validation
  **côté client**, dessinée pour l'utilisateur docile. Le serveur, lui, reçoit ce que tu
  veux : intercepte la requête, envoie des lettres, envoie `' OR 1=1--`. Le vrai contrôle
  est ailleurs que là où on te l'a montré (voir [[17-web-javascript]] et
  [[18-web-sql-injection]]).
- **On te dit « le bouton est grisé ».** Grisé en façade ≠ désactivé au fond. La fonction
  existe toujours dans le code ; on l'appelle directement.

> **Principe.** Chaque contrainte présentée à l'utilisateur — un format imposé, un bouton
> inactif, un message d'interdiction, un fichier « caché » — est une **hypothèse du
> concepteur** sur ton comportement. L'agent teste systématiquement l'hypothèse. Neuf
> fois sur dix elle tient. La dixième, c'est une faille. C'est *tout* le métier.

---

## Voir aussi

- [[02-linux-utilisateurs-processus]] — utilisateurs, processus, services, `systemctl`
- [[10-shells-et-reverse-shells]] — obtenir et stabiliser un shell sur une cible
- [[03-linux-escalade-privileges]] — SUID, sudo, GTFOBins, tâches cron
- Fiche salle : [[../salles/linux-fundamentals-part-1]]

> **Pour aller plus loin.** La maîtrise du shell ne se lit pas, elle se pratique. Ouvre un
> terminal, reproduis chaque commande de ce chapitre, casse des choses dans une machine
> virtuelle jetable. Le jour d'un vrai test, ces gestes doivent être automatiques.
