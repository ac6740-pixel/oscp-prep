---
titre: "Cryptographie — Cassage de mots de passe (John, hashcat, Hydra)"
theme: "Cryptographie"
niveau: "Intermédiaire"
langue: fr
salles_liees:
  - "John the Ripper: The Basics"
  - "Hydra"
tags: [crypto, cassage, john, hashcat, hydra, wordlist, rockyou, brute-force, ntlm, shadow]
maj: 2026-09-20
---

# Cryptographie — Cassage de mots de passe (John, hashcat, Hydra)

> **En une phrase.** On ne déchiffre pas un mot de passe haché (chapitre 14) : on le
> **casse** — en hachant des millions de candidats jusqu'à retrouver la même empreinte. C'est
> l'aboutissement pratique de toute la crypto : la théorie du sens unique se heurte à la
> réalité des mots de passe humains, faibles et prévisibles.

**Analogie directrice.** Casser un mot de passe haché, c'est comme retrouver la clé qui ouvre
un cadenas dont on n'a que la photo : on ne peut pas « inverser » la photo, mais on peut
**essayer toutes les clés** d'un trousseau jusqu'à ce qu'une ouvre. Le trousseau, c'est le
dictionnaire (*wordlist*) ; l'astuce, c'est que les humains choisissent presque toujours leurs
clés dans un trousseau déjà connu.

---

## 1. Deux mondes : hors-ligne et en-ligne

Distinction fondatrice qui dicte l'outil et la stratégie :

| | Cassage **hors-ligne** | Cassage **en-ligne** |
|---|---|---|
| Sur quoi ? | Un **hachage volé** (SAM, `/etc/shadow`, dump de base) | Un **service vivant** (SSH, FTP, formulaire web) |
| Outils | **John the Ripper**, **hashcat** | **Hydra**, medusa |
| Vitesse | Des milliards d'essais/seconde (limité par ta machine) | Lent (limité par le réseau et le service) |
| Discrétion | **Total** : la cible ne voit rien | **Bruyant** : chaque essai est une tentative de connexion loggée |
| Limite | Il faut d'abord avoir le hachage | Verrouillage de compte, journalisation, lenteur |

> **Le réflexe stratégique.** Si tu as le **hachage**, casse hors-ligne (rapide, invisible).
> Si tu n'as qu'un **service** face à toi, attaque en-ligne (lent, bruyant, risque de
> verrouillage). Toujours préférer le hors-ligne quand c'est possible : c'est plus rapide et
> ça ne déclenche aucune alerte.

---

## 2. Les dictionnaires (wordlists)

Le cassage moderne repose sur des **dictionnaires** : des listes de mots de passe probables.
Le plus célèbre, **rockyou.txt** (14 millions de mots de passe issus d'une vraie fuite), est
le point de départ universel.

```bash
ls /usr/share/wordlists/           # rockyou.txt, dirb, etc. (Kali)
gunzip /usr/share/wordlists/rockyou.txt.gz   # décompresser au besoin
wc -l /usr/share/wordlists/rockyou.txt        # ~14 millions de lignes
```

**SecLists** est la collection de référence (mots de passe, noms d'utilisateurs, répertoires).

> **Pourquoi les dictionnaires gagnent.** Les humains ne choisissent pas des mots de passe
> aléatoires : `Password1`, `Été2024`, `nomdelentreprise123`. Un bon dictionnaire, enrichi de
> **règles** (§4), couvre l'immense majorité des mots de passe réels. La force brute pure
> (essayer *toutes* les combinaisons) est réservée aux mots de passe très courts ; au-delà,
> c'est le dictionnaire intelligent qui l'emporte.

---

## 3. John the Ripper — le couteau suisse du cassage

**John** (JtR) casse une énorme variété de hachages, souvent en autodétectant le format.

```bash
# Cassage par dictionnaire (le mode le plus courant)
john --wordlist=/usr/share/wordlists/rockyou.txt hash.txt

# Préciser le format si l'autodétection échoue
john --format=raw-md5 --wordlist=rockyou.txt hash.txt

# Afficher les mots de passe déjà cassés (stockés dans john.pot)
john --show hash.txt

# Mode "single" : dérive des candidats du nom d'utilisateur (rapide, ciblé)
john --single hash.txt
```

**Casser `/etc/shadow` (Linux).** Il faut d'abord combiner `passwd` et `shadow` avec
`unshadow` :

```bash
unshadow /etc/passwd /etc/shadow > combine.txt
john --wordlist=rockyou.txt combine.txt
```

**Les convertisseurs `*2john`** — la vraie puissance : ils extraient un hachage cassable de
formats variés :

```bash
ssh2john id_rsa > sshhash.txt          # passphrase d'une clé SSH privée
zip2john secret.zip > ziphash.txt      # mot de passe d'une archive ZIP
office2john doc.docx > offhash.txt     # document Office protégé
john --wordlist=rockyou.txt sshhash.txt
```

> **Penser comme un agent — la chaîne de valeur.** John relie tout le grimoire : le hachage
> extrait de `/etc/shadow` (chapitre 03), de la base SAM (chapitre 04), la passphrase d'une
> clé SSH volée (chapitre 13). Chaque « `*2john` » transforme un fichier protégé en un hachage
> qu'on soumet au dictionnaire. C'est le pont entre « j'ai trouvé un fichier chiffré » et
> « j'ai le mot de passe ».

---

## 4. hashcat et les règles — la vitesse et l'intelligence

**hashcat** exploite la **carte graphique (GPU)** : des milliards d'essais par seconde, bien
plus vite que John sur CPU. Sa syntaxe repose sur des **modes** numériques.

```bash
hashcat -m 0 -a 0 hash.txt rockyou.txt         # -m 0 = MD5, -a 0 = attaque par dico
hashcat -m 1000 -a 0 ntlm.txt rockyou.txt      # -m 1000 = NTLM (Windows)
hashcat -m 1800 -a 0 shadow.txt rockyou.txt    # -m 1800 = SHA-512 crypt (/etc/shadow)
hashcat --show -m 1000 ntlm.txt                # afficher les résultats
```

**Les règles (*rules*)** transforment chaque mot du dictionnaire en dizaines de variantes :

```bash
hashcat -m 0 -a 0 hash.txt rockyou.txt -r /usr/share/hashcat/rules/best64.rule
# "password" → "Password", "password1", "p@ssw0rd", "PASSWORD!", "password2024"…
```

> **Penser comme un agent — les règles battent la taille du dictionnaire.** Un utilisateur
> transforme rarement `password` en aléatoire : il fait `Password1!`, `P@ssw0rd`. Les règles
> encodent exactement ces habitudes humaines (majuscule initiale, chiffre final, substitutions
> `a→@`, `o→0`). Le jeu **best64** ou **OneRuleToRuleThemAll** décuple un dictionnaire modeste
> en couvrant les mutations réelles. La qualité des **règles** compte souvent plus que la
> taille du dictionnaire.

---

## 5. Hydra — le cassage en-ligne des services

**Hydra** attaque les services **vivants** en essayant des couples identifiant/mot de passe :

```bash
# SSH
hydra -l ablo -P rockyou.txt ssh://10.10.10.5
# FTP
hydra -l admin -P rockyou.txt ftp://10.10.10.5
# Formulaire web POST (le plus délicat : préciser le champ et le message d'échec)
hydra -l admin -P rockyou.txt 10.10.10.5 http-post-form \
  "/login:user=^USER^&pass=^PASS^:Invalid credentials"
```

| Option | Rôle |
|---|---|
| `-l` / `-L` | Un identifiant / une liste d'identifiants |
| `-p` / `-P` | Un mot de passe / une liste (dictionnaire) |
| `-t` | Nombre de tâches parallèles (prudence : trop = déni de service) |
| `-f` | S'arrêter dès le premier succès |

> **Penser comme un agent — le compromis du cassage en-ligne.** Hydra est **bruyant** :
> chaque tentative est une connexion loggée, et beaucoup de services **verrouillent** le compte
> après N échecs. On limite donc les essais (une petite liste ciblée, pas rockyou entier), on
> ralentit (`-t 4`), et on préfère le **password spraying** — tester **un** mot de passe très
> courant (`Été2024!`) sur **beaucoup** de comptes, plutôt que beaucoup de mots de passe sur
> un compte. Le spraying passe sous les seuils de verrouillage.

---

## 6. Désobéir

- **On te dit « ce mot de passe est haché, on ne peut pas le retrouver ».** On ne l'inverse
  pas — on **devine** l'entrée. Contre un mot de passe humain faible, le sens unique du hachage
  ne protège quasiment rien.
- **On te dit « ce fichier est protégé par mot de passe ».** `ssh2john`, `zip2john`,
  `office2john` transforment la protection en un simple hachage à soumettre au dictionnaire. La
  « protection » n'est forte que si le mot de passe l'est.
- **On te dit « le compte se verrouille après 3 échecs ».** On ne fait pas 3 essais sur un
  compte : on fait **1 essai sur 300 comptes** (spraying). Le verrouillage compte les échecs
  par compte, pas les mots de passe testés globalement.
- **On te dit « notre politique impose 8 caractères ».** `Password1` fait 9 caractères et tombe
  en une seconde. La longueur imposée ne dit rien de l'**imprévisibilité** — et les règles
  ciblent exactement les mots de passe « conformes mais évidents ».

> **Principe.** Le cassage de mots de passe est la revanche de la **prévisibilité humaine** sur
> la solidité mathématique. La crypto du hachage est parfaite ; ce sont les mots de passe
> derrière qui sont faibles, réutilisés, dérivés de la date ou du nom de l'entreprise. L'agent
> ne casse pas SHA-256 — il exploite le fait que l'humain, sommé de créer un secret, en crée un
> devinable. C'est pourquoi la vraie défense n'est pas « haché », mais **long, aléatoire,
> unique** (un gestionnaire de mots de passe) et **la double authentification**.

---

## À retenir

1. **On casse, on ne déchiffre pas** : hacher des candidats jusqu'à correspondance.
2. **Hors-ligne** (John/hashcat, rapide, invisible) vs **en-ligne** (Hydra, lent, bruyant).
3. **rockyou.txt** + **SecLists** : les dictionnaires de départ.
4. **John** + les convertisseurs **`*2john`** (ssh2john, zip2john) : casser n'importe quel
   format protégé.
5. **hashcat** (GPU) + **règles** (best64) : la vitesse et les mutations humaines.
6. **`unshadow`** pour `/etc/shadow` ; **`-m 1000`** pour NTLM.
7. **Hydra** : limiter, ralentir, préférer le **password spraying** (1 mot de passe × N
   comptes).

---

## Voir aussi

- [[14-crypto-hachage]] — pourquoi on casse (sens unique), reconnaître les hachages
- [[03-linux-escalade-privileges]] — extraire un hash de `/etc/shadow`
- [[04-windows-fondamentaux]] — extraire les hachages NTLM (SAM, NTDS.dit)
- [[13-crypto-cle-publique]] — casser une passphrase de clé SSH (`ssh2john`)
- [[20-web-enumeration]] — Hydra contre les formulaires web
- Fiches salles : [[../salles/john-the-ripper]], [[../salles/hydra]]
