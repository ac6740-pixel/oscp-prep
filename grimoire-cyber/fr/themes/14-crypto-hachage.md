---
titre: "Cryptographie — Hachage et intégrité"
theme: "Cryptographie"
niveau: "Fondamental → Intermédiaire"
langue: fr
salles_liees:
  - "Hashing Basics"
tags: [crypto, hachage, hash, sha256, md5, sel, salt, bcrypt, integrite, pass-the-hash]
maj: 2026-09-20
---

# Cryptographie — Hachage et intégrité

> **En une phrase.** Un hachage transforme n'importe quelle donnée en une empreinte de taille
> fixe, **à sens unique** : on ne peut pas revenir en arrière. C'est ainsi qu'on stocke les
> mots de passe sans les connaître, qu'on prouve qu'un fichier n'a pas été altéré, et qu'on
> identifie un malware. Comprendre le hachage, c'est comprendre pourquoi on **casse** les mots
> de passe au lieu de les **déchiffrer**.

**Analogie directrice.** Le hachage est un **hachoir à viande**. Tu peux transformer un steak
en viande hachée, jamais l'inverse. Deux steaks identiques donnent la même viande hachée
(déterministe) ; changer un seul gramme donne une viande totalement différente (effet
avalanche). Et il est impossible, en regardant la viande hachée, de reconstituer le steak. Le
hachage est cette opération irréversible et reproductible.

---

## 1. Ce qu'est une fonction de hachage

Une **fonction de hachage** prend une entrée de taille quelconque et rend une **empreinte** de
taille fixe.

```bash
echo -n "password" | sha256sum
# → 5e884898da28047151d0e56f8dc6292773603d0d6aabbdd62a11ef721d1542d8
echo -n "password!" | sha256sum   # un seul caractère change…
# → …empreinte TOTALEMENT différente (effet avalanche)
```

Quatre propriétés à connaître :

| Propriété | Signification |
|---|---|
| **Déterministe** | La même entrée donne toujours la même empreinte |
| **Sens unique** | De l'empreinte, on ne retrouve **pas** l'entrée |
| **Effet avalanche** | Un bit changé → empreinte entièrement différente |
| **Résistance aux collisions** | Trouver deux entrées de même empreinte doit être infaisable |

| Algorithme | Longueur (hex) | État |
|---|---|---|
| **MD5** | 32 | **Cassé** (collisions) — identifiant rapide seulement |
| **SHA-1** | 40 | **Cassé** (2017) — obsolète |
| **SHA-256** | 64 | Sûr — standard actuel |
| **bcrypt / argon2** | variable | Conçus **pour** les mots de passe (lents exprès) |

---

## 2. Hachage ≠ chiffrement (le piège fondamental)

Rappel du chapitre 12, à ne jamais oublier :

- **Chiffrer** est réversible **avec la clé** (confidentialité).
- **Hacher** est **irréversible**, sans clé (empreinte).

C'est pourquoi on ne « déchiffre » jamais un mot de passe haché : il n'y a rien à déchiffrer.
On le **casse** — en hachant des candidats jusqu'à retrouver la même empreinte (§5).

---

## 3. Le stockage des mots de passe — la bonne et la mauvaise façon

Un site ne doit **jamais** stocker les mots de passe en clair. S'il est piraté, tous les
comptes tombent (et les utilisateurs réutilisent leurs mots de passe ailleurs). La bonne
pratique : stocker seulement le **hachage**. À la connexion, on hache ce que l'utilisateur
tape et on compare aux empreintes — sans jamais connaître le mot de passe.

Mais hacher ne suffit pas. Deux fléaux :

**Les tables arc-en-ciel (*rainbow tables*).** Un attaquant précalcule les empreintes de
milliards de mots de passe courants. Si `password` → `5e8848…` toujours, il lui suffit de
chercher `5e8848…` dans sa table pour retrouver `password`. Le hachage seul ne protège pas les
mots de passe faibles.

**La parade : le sel (*salt*).** On ajoute à chaque mot de passe une valeur **aléatoire et
unique** (le sel) avant de hacher :

```
hash( "password" + "x7Qa9" ) → empreinte1
hash( "password" + "k2Lm4" ) → empreinte2   (même mot de passe, empreinte différente !)
```

> **Penser comme un agent — pourquoi le sel change tout.** Le sel rend les tables arc-en-ciel
> **inutiles** : il faudrait une table par sel. Il fait aussi que deux utilisateurs avec le
> même mot de passe ont des empreintes **différentes** (impossible de repérer les mots de
> passe communs). Un dump de base sans sel se casse en masse en quelques minutes ; le même
> dump **salé** oblige à attaquer chaque hachage individuellement. C'est la différence entre
> une fuite catastrophique et une fuite gérable. **bcrypt/argon2** ajoutent en plus la
> **lenteur volontaire** : chaque tentative coûte cher, ce qui ruine la force brute.

---

## 4. Reconnaître un hachage

Avant de casser, il faut **identifier** l'algorithme — sinon on lance le mauvais outil.

| Indice | Algorithme probable |
|---|---|
| 32 caractères hexa | MD5 |
| 40 caractères hexa | SHA-1 |
| 64 caractères hexa | SHA-256 |
| Commence par `$2a$`, `$2b$` | bcrypt |
| Commence par `$6$` | SHA-512 crypt (Linux `/etc/shadow`) |
| Commence par `$1$` | MD5 crypt |
| `aad3b435...` (32 hexa) | NTLM (Windows) |

```bash
hashid '5e884898da28047151d0e56f8dc6292773603d0d6aabbdd62a11ef721d1542d8'
hash-identifier      # outil interactif
```

> **Le préfixe qui parle.** Les hachages Linux de `/etc/shadow` embarquent leur type entre `$`
> : `$6$sel$empreinte` = SHA-512. Ce format porte **l'algorithme, le sel et l'empreinte** en
> une chaîne — tout ce qu'il faut pour lancer le cassage (chapitre 15).

---

## 5. Le hachage pour l'intégrité

Au-delà des mots de passe, le hachage **prouve qu'un fichier n'a pas changé**. On publie
l'empreinte attendue ; tu recalcules la tienne ; si elles concordent, le fichier est intact.

```bash
sha256sum image.iso                     # calculer l'empreinte d'un fichier téléchargé
# comparer à celle publiée par l'éditeur → identiques = fichier authentique et intact
```

> **Penser comme un agent — l'empreinte comme IOC.** En analyse de malware, le **SHA-256**
> d'un fichier est son identité universelle : on le colle dans **VirusTotal** ou
> **MalwareBazaar** pour savoir instantanément s'il est connu, malveillant, et depuis quand
> (chapitre [[28-malware-analyse-statique]]). C'est **l'IOC le plus partagé** entre équipes de
> sécurité. À l'inverse, un attaquant modifie un octet insignifiant de son malware pour en
> changer le hachage et échapper aux détections basées sur les empreintes connues.

---

## 6. Le cas Windows — quand le hachage EST le mot de passe

Rappel crucial du chapitre 04 : sous Windows, pour de nombreux protocoles d'authentification,
le **hachage NTLM sert directement à s'authentifier**. On n'a pas besoin de le casser : on le
**rejoue** (*Pass-the-Hash*).

> **Penser comme un agent — la faille de conception.** Normalement, le sens unique du hachage
> protège : voler l'empreinte ne donne pas le mot de passe. Mais si le **système accepte
> l'empreinte elle-même** comme preuve d'identité (cas NTLM), alors voler le hachage **suffit**
> — le sens unique ne protège plus rien. C'est pourquoi extraire les hachages de la base SAM ou
> du `NTDS.dit` (chapitre 04) est si dévastateur : pas besoin de les casser pour s'en servir.
> Le hachage, censé être une empreinte inutilisable, devient la clé elle-même.

---

## 7. Désobéir

- **On te dit « les mots de passe sont hachés, ils sont en sécurité ».** Pas si le hachage est
  **MD5/SHA-1 sans sel** : tables arc-en-ciel, cassage en masse. « Haché » ne dit rien de
  *comment* — l'algorithme et le sel décident tout.
- **On te dit « on ne peut pas inverser un hachage ».** Vrai — mais on n'a pas besoin de
  l'inverser : on **devine** l'entrée et on hache jusqu'à correspondance (chapitre 15). Le sens
  unique n'empêche pas la force brute sur des mots de passe faibles.
- **On te dit « voler l'empreinte ne sert à rien ».** Sous Windows (NTLM), l'empreinte *est* la
  clé (Pass-the-Hash). La propriété « sens unique » ne protège que si le système exige le mot de
  passe, pas son hachage.
- **On te dit « ce fichier est légitime, son hachage le prouve ».** Un hachage prouve
  l'**intégrité** (non modifié), pas la **bienveillance** : un malware a aussi un hachage
  parfaitement valide. Intact ≠ inoffensif.

> **Principe.** Le hachage est une garantie **à sens unique** dont la force dépend entièrement
> du contexte : l'algorithme choisi, la présence d'un sel, la lenteur, et surtout **ce que le
> système fait de l'empreinte**. L'agent ne casse pas la fonction de hachage — il exploite les
> mots de passe faibles derrière, l'absence de sel, ou un système qui confond l'empreinte avec
> la clé.

---

## À retenir

1. **Hacher est à sens unique** : on **casse**, on ne déchiffre pas.
2. **MD5/SHA-1 cassés**, **SHA-256 sûr**, **bcrypt/argon2** faits pour les mots de passe.
3. **Sel = valeur aléatoire unique** : ruine les tables arc-en-ciel, masque les mots de passe
   communs.
4. **Reconnaître d'abord** (`hashid`) : le préfixe `$6$`, `$2b$`, la longueur.
5. **SHA-256 d'un fichier** = IOC universel (VirusTotal, MalwareBazaar).
6. **Windows NTLM** : le hachage *est* la clé → Pass-the-Hash, pas besoin de casser.
7. Un hachage prouve l'**intégrité**, jamais l'**innocence**.

---

## Voir aussi

- [[15-crypto-cassage-mots-de-passe]] — casser concrètement ces hachages (John, hashcat)
- [[12-crypto-bases]] — encoder ≠ chiffrer ≠ hacher
- [[04-windows-fondamentaux]] — SAM, NTDS.dit, Pass-the-Hash
- [[03-linux-escalade-privileges]] — extraire et casser un hash de `/etc/shadow`
- [[28-malware-analyse-statique]] — le hash comme identité d'un binaire
- Fiche salle : [[../salles/hashing-basics]]
