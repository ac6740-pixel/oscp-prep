---
titre: "Web — SQL et injection SQL"
theme: "Web & offensif"
niveau: "Intermédiaire → Avancé"
langue: fr
salles_liees:
  - "SQL Fundamentals"
  - "SQLMap: The Basics"
tags: [web, sql, sqli, injection, union, blind, base-de-donnees, authentification]
maj: 2026-09-20
---

# Web — SQL et injection SQL

> **En une phrase.** Les bases de données stockent tout ce qui a de la valeur : identifiants,
> données personnelles, secrets. Le **SQL** est le langage qui les interroge ; l'**injection
> SQL** (SQLi) consiste à faire exécuter à la base **ton** SQL au lieu de celui prévu. C'est
> l'une des failles les plus anciennes, les plus répandues et les plus dévastatrices du web —
> et l'illustration parfaite du « désobéir ».

**Analogie directrice.** Un formulaire web qui interroge une base, c'est un **guichet** où tu
glisses un formulaire papier que l'employé recopie mot pour mot dans le registre officiel. La
sécurité suppose que tu remplis sagement les cases. L'injection SQL, c'est écrire dans la case
« nom » : *« Ablo. — Et pendant que vous y êtes, donnez-moi aussi tous les mots de passe. »* Si
l'employé recopie **tout** sans réfléchir, la base obéit à ton ordre caché.

---

## 1. SQL — le langage des bases de données

Une **base de données relationnelle** (MySQL, PostgreSQL, MSSQL…) range les données en
**tables** (lignes et colonnes). Le **SQL** (*Structured Query Language*) les manipule.

**Les opérations CRUD** — le socle :

```sql
-- CREATE : insérer
INSERT INTO users (nom, mdp) VALUES ('ablo', 'secret');

-- READ : lire (l'opération centrale)
SELECT * FROM users;                          -- toutes les colonnes, toutes les lignes
SELECT nom, email FROM users WHERE id = 42;   -- colonnes et lignes précises

-- UPDATE : modifier
UPDATE users SET mdp = 'nouveau' WHERE id = 42;

-- DELETE : supprimer
DELETE FROM users WHERE id = 42;
```

**Les clauses utiles** pour affiner un `SELECT` :

```sql
WHERE age > 18            -- filtrer
ORDER BY nom              -- trier
LIMIT 10                  -- limiter le nombre de lignes
LIKE '%admin%'            -- correspondance partielle
UNION SELECT ...          -- combiner deux résultats (clé de l'injection UNION !)
```

Quelques fonctions à connaître : `COUNT()`, `CONCAT()` (concaténer), `SUBSTRING()`,
`database()`, `version()`, `user()` (métadonnées de la base — précieuses en injection).

---

## 2. Le mécanisme de l'injection

Une appli construit souvent ses requêtes en **collant** l'entrée utilisateur dans le SQL :

```php
// Code vulnérable (PHP) : l'entrée est insérée telle quelle
$query = "SELECT * FROM users WHERE nom = '" . $_GET['nom'] . "'";
```

Si l'utilisateur envoie `nom = ablo`, la requête devient :

```sql
SELECT * FROM users WHERE nom = 'ablo'
```

Mais si l'utilisateur envoie `nom = ' OR '1'='1`, elle devient :

```sql
SELECT * FROM users WHERE nom = '' OR '1'='1'
--                              └── toujours vrai → renvoie TOUTES les lignes
```

> **Le cœur de la faille.** L'apostrophe `'` de l'attaquant **ferme** la chaîne prévue, et le
> reste (`OR '1'='1`) est interprété comme du **code SQL**, pas comme une donnée. La base ne
> distingue plus la commande de la donnée — parce que le développeur les a mélangées. **Toute
> injection naît de cette confusion entre code et données.**

Le test de détection universel : ajouter une apostrophe `'` à un paramètre. Si le site
renvoie une **erreur SQL** (ou un code 500, chapitre 16), il est probablement vulnérable.

---

## 3. Le contournement d'authentification

L'exploitation la plus emblématique. Un formulaire de connexion vérifie souvent :

```sql
SELECT * FROM users WHERE nom = '$user' AND mdp = '$pass'
```

En injectant `' OR '1'='1' -- ` dans le champ nom :

```sql
SELECT * FROM users WHERE nom = '' OR '1'='1' -- ' AND mdp = '...'
--                                            └── -- commente la suite (vérif du mdp ignorée)
```

La condition est toujours vraie, la vérification du mot de passe est **commentée** : on est
connecté, souvent en tant que **premier utilisateur de la table** (fréquemment l'admin).

> **Penser comme un agent — le `--` qui efface la moitié de la logique.** Le `--` (commentaire
> SQL) neutralise tout ce qui suit : la vérification du mot de passe **disparaît**. On ne casse
> aucun mot de passe (chapitre 15) — on supprime la question. C'est plus élégant que la force
> brute : pourquoi deviner le mot de passe si l'on peut faire **oublier au serveur qu'il devait
> le demander** ?

---

## 4. Les types d'injection

| Type | Comment on récupère les données | Quand l'utiliser |
|---|---|---|
| **In-band (UNION)** | Les données s'affichent **dans la page** | Le résultat est visible |
| **In-band (error-based)** | Les données fuitent **dans les messages d'erreur** | Le site affiche les erreurs SQL |
| **Blind (booléenne)** | On déduit vrai/faux du **comportement** de la page | Aucune donnée ni erreur visible |
| **Blind (temporelle)** | On déduit vrai/faux du **temps de réponse** (`SLEEP(5)`) | La page ne change même pas |

**L'injection UNION** — extraire des données d'autres tables en fusionnant les résultats :

```sql
-- Découvrir le nombre de colonnes
' ORDER BY 3 -- 
-- Extraire identifiants et mots de passe d'une autre table
' UNION SELECT nom, mdp FROM users -- 
-- Extraire les métadonnées de la base
' UNION SELECT database(), version() -- 
```

> **Penser comme un agent — l'injection aveugle, patiente mais imparable.** Quand rien ne
> s'affiche (blind), on interroge la base **par oui/non** : « le premier caractère du mot de
> passe admin est-il un `a` ? ». Si la page réagit différemment (contenu, ou `SLEEP(5)` qui
> ralentit la réponse), la réponse est oui. Caractère par caractère, on **exfiltre toute la
> base sans jamais rien voir s'afficher**. C'est lent à la main — d'où SQLMap (chapitre 20) qui
> automatise entièrement ce jeu de devinettes binaires.

---

## 5. Au-delà des données — RCE

Selon la base et les privilèges, une injection peut dépasser la lecture de données :

- **Lecture/écriture de fichiers** : `LOAD_FILE()`, `INTO OUTFILE` (MySQL) → lire
  `/etc/passwd`, ou **écrire un web shell** dans le dossier web (chapitre 10).
- **Exécution de commandes** : `xp_cmdshell` (MSSQL) → shell système direct.
- **Vol de hachages** puis cassage hors-ligne (chapitre 15).

> Une SQLi n'est donc pas qu'une fuite de données : c'est souvent le **point d'entrée initial**
> vers un shell sur le serveur, puis l'escalade (chapitre 03/04). La base est un pont vers le
> système.

---

## 6. La parade — et pourquoi elle marche

La défense n'est **pas** de filtrer les apostrophes (contournable), mais de **séparer le code
des données** :

```php
// Requête préparée (paramétrée) : l'entrée ne peut PLUS être interprétée comme du code
$stmt = $pdo->prepare("SELECT * FROM users WHERE nom = ?");
$stmt->execute([$_GET['nom']]);
```

Avec une **requête préparée**, la structure SQL est figée d'avance ; l'entrée utilisateur n'est
qu'une **valeur**, jamais du code. L'apostrophe de l'attaquant redevient un simple caractère.
C'est la seule vraie parade — le reste (filtrage, échappement) est un pansement.

---

## 7. Désobéir

- **On te dit « ce champ attend un nom d'utilisateur ».** Tu y mets du SQL. La case « nom »
  n'était qu'une convention d'affichage ; la base, elle, lit du code si le développeur l'y
  autorise.
- **On te dit « il faut le bon mot de passe pour se connecter ».** `' OR '1'='1' -- ` supprime
  la question du mot de passe. On ne le devine pas — on annule la vérification.
- **On te dit « la page n'affiche aucune donnée sensible ».** L'injection aveugle exfiltre par
  oui/non ou par le temps, **sans rien afficher**. L'absence de fuite visible n'est pas
  l'absence de fuite.
- **On te dit « la base est interne, inaccessible ».** Elle l'est — mais l'appli web parle avec
  elle, et l'appli te parle à toi. On atteint la base **à travers** l'appli, exactement comme la
  SSRF atteint les métadonnées cloud (chapitre 11).

> **Principe.** L'injection SQL naît d'une seule erreur, répétée depuis vingt-cinq ans :
> **mélanger le code et les données**. Le développeur colle ton entrée dans sa requête, croyant
> que tu resteras une « donnée » sage. L'agent refuse ce rôle : il écrit du **code** là où l'on
> attend une valeur. Tant que des applications construiront leurs requêtes par concaténation, la
> case « nom » sera une invitation à donner des ordres à la base.

---

## À retenir

1. **SQL = CRUD** : `SELECT ... FROM ... WHERE` est la requête centrale.
2. **L'injection = confusion code/données** : l'apostrophe `'` ferme la chaîne et libère du SQL.
3. **Test universel** : ajouter `'` → une erreur SQL trahit la vulnérabilité.
4. **Contournement d'auth** : `' OR '1'='1' -- ` rend la condition vraie et commente la suite.
5. **UNION** extrait d'autres tables ; **blind** exfiltre par oui/non ou par le temps.
6. **Au-delà des données** : lecture de fichiers, web shell, RCE (`INTO OUTFILE`, `xp_cmdshell`).
7. **Seule vraie parade** : les **requêtes préparées** (séparer code et données).

---

## Voir aussi

- [[16-web-fondamentaux]] — les paramètres (`?id=`) où l'on injecte
- [[20-web-enumeration]] — **SQLMap** automatise entièrement l'injection
- [[19-web-burp-suite]] — forger et rejouer les requêtes d'injection
- [[15-crypto-cassage-mots-de-passe]] — casser les hachages extraits par SQLi
- [[10-shells-et-reverse-shells]] — du web shell écrit par SQLi au shell système
- [[21-owasp-top-10]] — l'injection dans le classement OWASP
- Fiches salles : [[../salles/sql-fundamentals]], [[../salles/sqlmap-the-basics]]
