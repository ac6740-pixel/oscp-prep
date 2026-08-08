# Grimoire Python - Abdoulaye

> Mon carnet de référence Python. Séparé du GRIMOIRE.md (cybersécurité) parce que c'est un langage, pas un outil.
> Objectif : savoir écrire seul un script de 30 lignes qui lit un fichier et en extrait ce qu'on cherche.
> Source de départ : room **Python Basics** (TryHackMe), terminée. Enrichi ensuite à chaque script écrit.

---

## Mode d'emploi

- **À quoi ça sert :** retrouver en 10 secondes une syntaxe, une règle ou un exemple copiable.
- **Convention par notion :** ce que c'est, la syntaxe, **un exemple complet exécutable**, le piège associé, et l'angle cyber quand il y en a un.
- **Une notion sans exemple n'est pas une entrée terminée.**
- Python est **sensible à la casse** : `print` fonctionne, `Print` non. `True` fonctionne, `true` non.

---

## Sommaire

1. Les bases (afficher, commenter, indenter)
2. Opérateurs mathématiques
3. Opérateurs de comparaison
4. Variables et types de données
5. Opérateurs logiques et booléens
6. Les conditions (if / elif / else)
7. Les boucles (while, for, range)
8. Les fonctions
9. Les fichiers
10. Les imports et bibliothèques
11. Erreurs du cours à corriger
12. Pièges et messages d'erreur
13. Mémo express
14. Projets réalisés

---

## 1. Les bases

### `print()` : afficher quelque chose

**Ce que c'est :** la fonction qui affiche du texte ou une valeur à l'écran. Sans elle, le programme calcule mais ne dit rien.

```python
print("Hello World")
```

**Règle :** tout ce qui est entre les parenthèses est affiché. Le **texte** doit être entre guillemets, les **nombres** non.

```python
print("Bonjour")     # affiche : Bonjour
print(42)            # affiche : 42
print("42")          # affiche : 42, mais c'est du texte, pas un nombre
print(21 + 43)       # affiche : 64, le calcul est fait avant l'affichage
```

**Afficher plusieurs choses**, séparées par des virgules (Python ajoute un espace) :

```python
nom = "Abdoulaye"
age = 30
print("Nom :", nom, "| Age :", age)
# affiche : Nom : Abdoulaye | Age : 30
```

### Les commentaires

**Ce que c'est :** une ligne ignorée par l'ordinateur, écrite pour un humain.

```python
# Ceci est un commentaire, Python ne le lit pas
print("Ceci est exécuté")  # un commentaire peut aussi être en fin de ligne
```

> **En cyber :** commente **pourquoi** tu fais quelque chose, pas **ce que** tu fais. `# incrémente i` est inutile, `# on saute les lignes vides du fichier de logs` est précieux quand tu relis ton script six mois plus tard.

### L'indentation : la règle la plus importante de Python

**Ce que c'est :** le décalage vers la droite. Dans la plupart des langages c'est décoratif. **En Python, c'est la syntaxe.** C'est l'indentation qui dit quelles lignes appartiennent à un `if`, une boucle ou une fonction.

```python
if age > 17:
    print("Cette ligne appartient au if")
    print("Celle-ci aussi")
print("Celle-ci est en dehors, elle s'exécute toujours")
```

**Règles :**
- **4 espaces** par niveau, c'est la convention universelle
- **Ne jamais mélanger espaces et tabulations** dans un même fichier, c'est l'erreur la plus pénible à trouver
- Toutes les lignes d'un même bloc doivent avoir **exactement** le même décalage

---

## 2. Opérateurs mathématiques

| Opération | Opérateur | Exemple | Résultat |
|---|---|---|---|
| Addition | `+` | `print(1 + 1)` | `2` |
| Soustraction | `-` | `print(5 - 1)` | `4` |
| Multiplication | `*` | `print(10 * 10)` | `100` |
| Division | `/` | `print(10 / 2)` | **`5.0`** (un décimal, toujours) |
| Division entière | `//` | `print(10 // 3)` | `3` (on jette le reste) |
| Modulo (reste) | `%` | `print(10 % 3)` | `1` |
| Puissance | `**` | `print(5 ** 2)` | `25` |

### Les trois pièges à connaître par cœur

**1. `/` renvoie toujours un décimal en Python 3.**

```python
print(10 / 2)    # 5.0  et non 5
print(10 // 2)   # 5    la division entière donne un entier
```
Le cours TryHackMe écrit `10 / 2 = 5`. C'est faux pour Python 3. Vérifie toi-même, c'est le genre de détail qui casse une comparaison plus tard.

**2. La puissance c'est `**`, jamais `^`.**

```python
print(5 ** 2)    # 25, la puissance
print(5 ^ 2)     # 7, c'est un XOR sur les bits, PAS une erreur
```
`^` ne déclenche aucun message d'erreur, il donne juste un résultat faux. C'est un bug qui se cherche longtemps.

> **Lien cyber :** ce `^` est l'opérateur XOR, celui de la fiche cryptographie du GRIMOIRE.md. Même symbole, deux contextes.

**3. Le modulo `%` donne le reste d'une division.**

```python
print(10 % 2)    # 0, donc 10 est pair
print(10 % 3)    # 1, car 3 tient 3 fois dans 10 et il reste 1
print(5 % 10)    # 5, car 10 ne tient pas dans 5
```

**Usage le plus fréquent : tester la parité.**
```python
nombre = 14
if nombre % 2 == 0:
    print("pair")
else:
    print("impair")
```

---

## 3. Opérateurs de comparaison

**Ce que c'est :** ils comparent deux valeurs et renvoient `True` ou `False`. Ce sont eux qui alimentent les `if` et les `while`.

| Comparaison | Opérateur | Exemple | Résultat |
|---|---|---|---|
| Égal à | `==` | `print(5 == 5)` | `True` |
| Différent de | `!=` | `print(5 != 3)` | `True` |
| Supérieur à | `>` | `print(5 > 10)` | `False` |
| Inférieur à | `<` | `print(5 < 10)` | `True` |
| Supérieur ou égal | `>=` | `print(5 >= 5)` | `True` |
| Inférieur ou égal | `<=` | `print(4 <= 5)` | `True` |

### Le piège numéro un de tous les débutants : `=` contre `==`

| Symbole | Rôle | Exemple |
|---|---|---|
| `=` | **Affecter** une valeur à une variable | `age = 30` (je mets 30 dans age) |
| `==` | **Comparer** deux valeurs | `age == 30` (est-ce que age vaut 30 ?) |

```python
age = 30          # j'affecte
if age == 30:     # je compare
    print("Il a 30 ans")
```

Écrire `if age = 30:` produit une `SyntaxError`. Retiens la phrase : **un seul égal je range, deux égals je demande.**

---

## 4. Variables et types de données

### Les variables

**Ce que c'est :** une étiquette posée sur une valeur, pour la stocker et la réutiliser.

```python
food = "ice cream"
money = 2000
```

**Modifier une variable :** la partie à **gauche** du `=` reçoit, la partie à **droite** est calculée d'abord.

```python
age = 30
age = age + 1    # on lit : "le nouvel age = l'ancien age + 1"
print(age)       # 31
```

**Raccourcis d'incrémentation**, très courants :

```python
compteur = 0
compteur += 1    # équivaut à compteur = compteur + 1
compteur -= 1    # soustraire
compteur *= 2    # multiplier
```

**Règles de nommage :**
- Lettres, chiffres et `_`, mais **jamais** de chiffre en première position
- Pas d'espace, pas d'accent
- Sensible à la casse : `age` et `Age` sont deux variables différentes
- Convention : en minuscules avec des `_` (`basket_cost`, pas `BasketCost`)

### Les types de données

| Type | Nom Python | Ce que c'est | Exemple |
|---|---|---|---|
| Chaîne | `str` | Du texte, entre guillemets | `nom = "Abdoulaye"` |
| Entier | `int` | Un nombre entier | `age = 30` |
| Décimal | `float` | Un nombre à virgule | `prix = 19.99` |
| Booléen | `bool` | Vrai ou faux | `connecte = True` |
| Liste | `list` | Une collection ordonnée | `ports = [22, 80, 443]` |

**Connaître le type d'une valeur :**

```python
print(type("Abdoulaye"))   # <class 'str'>
print(type(30))            # <class 'int'>
print(type(19.99))         # <class 'float'>
print(type(True))          # <class 'bool'>
print(type([22, 80]))      # <class 'list'>
```

### Convertir d'un type à l'autre

**Indispensable**, parce qu'on ne peut pas coller un nombre à du texte.

```python
age = 30
print("J'ai " + age + " ans")        # TypeError, ça plante
print("J'ai " + str(age) + " ans")   # correct : str() convertit en texte
```

| Fonction | Convertit en | Exemple |
|---|---|---|
| `str()` | Texte | `str(30)` donne `"30"` |
| `int()` | Entier | `int("42")` donne `42` |
| `float()` | Décimal | `float("3.14")` donne `3.14` |

> **En cyber, c'est constant :** tout ce qui sort d'un fichier ou d'une saisie utilisateur est du **texte**, même si ça ressemble à un nombre. Pour faire un calcul dessus, il faut convertir avec `int()` ou `float()`.

### Les f-strings : la façon moderne d'assembler du texte

**Hors du cours TryHackMe, mais c'est ce qu'on utilise en vrai.** On met un `f` devant les guillemets et on place les variables entre accolades.

```python
nom = "Abdoulaye"
age = 30

# L'ancienne façon, lourde
print("Je m'appelle " + nom + " et j'ai " + str(age) + " ans")

# La façon moderne, lisible, pas besoin de str()
print(f"Je m'appelle {nom} et j'ai {age} ans")
```

On peut même y mettre un calcul :

```python
prix = 34
poids = 44
print(f"Total : {prix + poids * 1.20} dollars")
```

---

## 5. Opérateurs logiques et booléens

**Ce que c'est :** ils combinent plusieurs conditions.

| Opérateur | Sens | Vrai quand |
|---|---|---|
| `and` | ET | **Les deux** conditions sont vraies |
| `or` | OU | **Au moins une** des deux est vraie |
| `not` | NON | La condition est fausse |

```python
age = 25
membre = True

if age >= 18 and membre == True:
    print("Accès autorisé")

if age < 13 or age > 65:
    print("Tarif réduit")

if not membre:
    print("Vous n'êtes pas membre")
```

**Encadrer une valeur :**
```python
x = 50
if x >= 5 and x <= 100:
    print("x est entre 5 et 100")
```

Python autorise même l'écriture mathématique, plus lisible :
```python
if 5 <= x <= 100:
    print("x est entre 5 et 100")
```

### Deux pièges de casse

**1. En Python, c'est `and`, `or`, `not` en MINUSCULES.**
Le cours TryHackMe écrit `AND`, `OR`, `NOT` en majuscules dans son tableau. **C'est faux en Python**, ça produit une `SyntaxError`. Les majuscules viennent d'autres langages ou du pseudo-code.

**2. Mais `True` et `False` prennent une MAJUSCULE.**
```python
connecte = True     # correct
connecte = true     # NameError, Python ne connaît pas "true"
```

C'est exactement l'inverse de la règle précédente, et c'est pour ça qu'on se trompe.

### Écrire une condition booléenne proprement

```python
hungry = True

if hungry == True:    # correct, mais verbeux
    print("il a faim")

if hungry:            # équivalent, et c'est ce qu'on écrit en vrai
    print("il a faim")

if not hungry:        # pour tester le contraire
    print("il n'a pas faim")
```

---

## 6. Les conditions (if / elif / else)

**Ce que c'est :** faire prendre une décision au programme selon une condition.

### La structure

```python
if condition:
    # exécuté si la condition est vraie
elif autre_condition:
    # exécuté si la première est fausse ET celle-ci vraie
else:
    # exécuté si aucune des précédentes n'est vraie
```

**Les 4 éléments obligatoires :**
1. Le mot-clé `if`
2. La condition
3. **Les deux points `:`** en fin de ligne
4. **L'indentation** du bloc en dessous

### Exemple complet

```python
age = 15

if age < 17:
    print("Tu n'as pas l'âge de conduire")
else:
    print("Tu as l'âge de conduire")
```

### Avec plusieurs cas

```python
name = "bob"
hungry = True

if name == "bob" and hungry:
    print("Bob a faim")
elif name == "bob" and not hungry:
    print("Bob n'a pas faim")
else:
    print("Je ne sais pas qui c'est")
```

> `elif` est la contraction de "else if". On peut en enchaîner autant qu'on veut. **Python s'arrête au premier `elif` vrai** et ignore les suivants.

### Le piège des bornes

```python
# "plus de 100" et "moins de 100" : que se passe-t-il à exactement 100 ?
if cost > 100:      # 100 pile tombe dans le else
if cost >= 100:     # 100 pile tombe dans le if
```

L'énoncé d'un exercice laisse souvent ce trou. **Ton code, lui, tranchera forcément.** Décide consciemment plutôt que par hasard, c'est ce genre d'oubli qui produit un bug six mois plus tard.

---

## 7. Les boucles

**Ce que c'est :** répéter des instructions plusieurs fois.

### La boucle `while` : tant que la condition est vraie

```python
i = 1
while i <= 10:
    print(i)
    i = i + 1
```

**Déroulé :** `i` vaut 1, la condition `1 <= 10` est vraie, on affiche 1, on passe `i` à 2, on remonte en haut. Et ainsi de suite jusqu'à ce que `i` vaille 11, où la condition devient fausse.

> **Le piège mortel de `while` :** si on oublie `i = i + 1`, la condition reste vraie pour toujours et le programme tourne à l'infini. **Ctrl+C pour l'arrêter.** Vérifie toujours que quelque chose, dans la boucle, fait progresser vers la sortie.

### La boucle `for` : pour chaque élément d'une collection

```python
websites = ["facebook.com", "google.com", "amazon.com"]

for site in websites:
    print(site)
```

**Déroulé :** `site` prend successivement chaque valeur de la liste. La boucle s'arrête d'elle-même à la fin, sans compteur à gérer. C'est pour ça qu'on préfère `for` quand on sait sur quoi on itère.

### `range()` : boucler sur une suite de nombres

| Écriture | Produit | Exemple |
|---|---|---|
| `range(5)` | 0, 1, 2, 3, 4 | `for i in range(5):` |
| `range(1, 6)` | 1, 2, 3, 4, 5 | `for i in range(1, 6):` |
| `range(0, 10, 2)` | 0, 2, 4, 6, 8 | pas de 2 |

```python
for i in range(5):
    print(i)
# affiche 0 1 2 3 4
```

> **La règle qui piège tout le monde :** `range(n)` commence à **0** et s'arrête **avant** `n`. Donc `range(5)` donne bien 5 valeurs, mais elles vont de 0 à 4.
> Pour afficher **de 0 à 50 inclus**, il faut donc `range(51)`.

```python
for i in range(51):
    print(i)
```

### Contrôler une boucle

```python
for i in range(10):
    if i == 5:
        break        # sort complètement de la boucle
    print(i)

for i in range(10):
    if i % 2 == 0:
        continue     # saute cette itération, passe à la suivante
    print(i)         # n'affiche que les impairs
```

### Les listes, en bref

```python
ports = [22, 80, 443]

print(ports[0])       # 22, le premier élément (on compte à partir de 0)
print(ports[-1])      # 443, le dernier
print(len(ports))     # 3, le nombre d'éléments

ports.append(3389)    # ajoute à la fin
print(ports)          # [22, 80, 443, 3389]
```

> **En cyber :** la boucle `for` sur une liste, c'est le cœur de tout script d'énumération. Une liste de ports, d'IP, de mots de passe, d'URL, et on traite chaque élément.

---

## 8. Les fonctions

**Ce que c'est :** un bloc de code nommé, qu'on écrit une fois et qu'on appelle autant de fois qu'on veut. Ça supprime la répétition.

### La structure

```python
def nom_de_la_fonction(parametre1, parametre2):
    # le code de la fonction, indenté
    return resultat
```

**Les 4 éléments :**
1. Le mot-clé `def`
2. Le nom que **tu** choisis
3. Les **parenthèses**, avec ou sans paramètres
4. **Les deux points `:`** puis l'indentation

### Exemple sans retour

```python
def sayHello(name):
    print("Hello " + name + "! Nice to meet you.")

sayHello("ben")
# affiche : Hello ben! Nice to meet you.
```

### Exemple avec retour

```python
def calcCost(item):
    if item == "sweets":
        return 3.99
    elif item == "oranges":
        return 1.99
    else:
        return 0.99

spent = 10
spent = spent + calcCost("sweets")
print(f"You have spent: {spent}")
# affiche : You have spent: 13.99
```

### `print()` ou `return` : la distinction qui compte

| | `print()` | `return` |
|---|---|---|
| Effet | **Affiche** à l'écran | **Renvoie** la valeur au programme |
| Réutilisable ? | Non, la valeur est perdue | Oui, on peut la stocker |
| Sortie de fonction ? | Non, la fonction continue | **Oui, elle s'arrête immédiatement** |

```python
def double(x):
    return x * 2

resultat = double(21)     # resultat vaut 42, on peut s'en servir
print(resultat * 10)      # 420
```

Si `double` faisait `print(x * 2)` au lieu de `return`, la valeur serait affichée mais **perdue**, impossible de la réutiliser.

> **La règle :** une fonction qui **calcule** doit `return`. On affiche à l'extérieur, au moment où on en a besoin. Ça rend la fonction réutilisable dans un script, un fichier, une requête réseau.

### Exemple type : la fonction Bitcoin du cours

```python
def bitcoinToUSD(bitcoin_amount, bitcoin_value_usd):
    usd_value = bitcoin_amount * bitcoin_value_usd
    return usd_value

bitcoin_owned = 1
bitcoin_to_usd = 24000

value = bitcoinToUSD(bitcoin_owned, bitcoin_to_usd)

if value < 30000:
    print(f"Alerte : ton investissement vaut {value} dollars, sous le seuil de 30000")
```

---

## 9. Les fichiers

**Ce que c'est :** lire et écrire sur le disque. Indispensable en cyber : lire une wordlist, écrire un rapport, parcourir un log.

### Les 3 modes d'ouverture

| Mode | Nom | Effet | Danger |
|---|---|---|---|
| `"r"` | read | Lire | Erreur si le fichier n'existe pas |
| `"w"` | write | Écrire | **ÉCRASE tout le contenu existant** |
| `"a"` | append | Ajouter | Écrit à la fin, ne détruit rien |

> **`"w"` détruit sans prévenir.** Si le fichier existe, son contenu est perdu à la seconde où tu l'ouvres. En cas de doute, utilise `"a"`.

### Lire un fichier

```python
f = open("flag.txt", "r")
print(f.read())
f.close()
```

| Méthode | Renvoie |
|---|---|
| `f.read()` | Tout le contenu en une seule chaîne |
| `f.readlines()` | Une **liste**, un élément par ligne |
| `f.readline()` | Une seule ligne |

**Lire ligne par ligne**, la forme la plus utile :

```python
f = open("sites.txt", "r")
for ligne in f:
    print(ligne.strip())    # strip() enlève le retour à la ligne
f.close()
```

> `.strip()` supprime les espaces et le saut de ligne en début et fin. **Sans lui, chaque ligne lue traîne un `\n` invisible** qui casse les comparaisons. C'est le bug numéro un du traitement de fichiers.

### Écrire dans un fichier

```python
f = open("demofile1.txt", "a")     # ajouter à un fichier existant
f.write("Du texte en plus..")
f.close()

f = open("demofile2.txt", "w")     # créer un nouveau fichier
f.write("Contenu du nouveau fichier")
f.close()
```

`close()` ferme le fichier. **Sans lui, ce que tu as écrit peut ne jamais être enregistré.**

### La forme moderne : `with`

**Hors du cours, mais c'est la bonne pratique et tu la verras partout.** Le `with` ferme le fichier automatiquement, même si le programme plante en cours de route.

```python
with open("flag.txt", "r") as f:
    contenu = f.read()
    print(contenu)
# le fichier est fermé automatiquement ici, pas besoin de close()
```

**Prends cette habitude tout de suite**, elle t'évitera des fichiers corrompus.

### Le script type à savoir écrire

C'est exactement l'objectif de fin septembre : lire un fichier et en extraire ce qu'on cherche.

```python
with open("access.log", "r") as f:
    for ligne in f:
        if "THM" in ligne:
            print(ligne.strip())
```

Quatre lignes, et ça fait le travail d'un `grep`.

---

## 10. Les imports et bibliothèques

**Ce que c'est :** réutiliser du code déjà écrit par d'autres, au lieu de tout refaire.

```python
import datetime

current_time = datetime.datetime.now()
print(current_time)
```

**Les deux façons d'importer :**

```python
import datetime                    # on écrit datetime.datetime.now()
from datetime import datetime      # on écrit datetime.now(), plus court
```

### Installer une bibliothèque externe

Les bibliothèques qui ne sont pas fournies avec Python s'installent avec **pip**, le gestionnaire de paquets.

```bash
pip install scapy
```

Puis dans le script :
```python
import scapy
```

### Les bibliothèques utiles en cyber

| Bibliothèque | À quoi ça sert | Installation |
|---|---|---|
| `requests` | Envoyer des requêtes HTTP (web, API) | `pip install requests` |
| `scapy` | Forger, envoyer et analyser des paquets réseau | `pip install scapy` |
| `pwntools` | Développement d'exploits, CTF | `pip install pwntools` |
| `os` | Interagir avec le système de fichiers | fournie |
| `sys` | Arguments de la ligne de commande | fournie |
| `socket` | Connexions réseau bas niveau | fournie |
| `hashlib` | Calculer des hashs (MD5, SHA256) | fournie |
| `argparse` | Créer de vraies options `-x` pour ton script | fournie |

> **`argparse` est ton objectif à moyen terme.** C'est ce qui transforme un script qu'on modifie à la main en un vrai outil qu'on lance avec des options, comme nmap ou tcpdump.

---

## 11. Erreurs du cours TryHackMe à corriger

> À garder en tête : le support d'apprentissage lui-même contient des erreurs. Vérifier ce qu'on lit fait partie du métier.

| Ce que le cours écrit | La réalité en Python 3 |
|---|---|
| `10 / 2 = 5` | `10 / 2` donne **`5.0`**, un décimal. Pour obtenir `5`, il faut `10 // 2` |
| `AND`, `OR`, `NOT` en majuscules | Python utilise **`and`, `or`, `not`** en minuscules. Les majuscules produisent une `SyntaxError` |
| `f = open(...)` puis `f.close()` | Fonctionne, mais la forme correcte aujourd'hui est `with open(...) as f:` qui ferme tout seul |
| Concaténation avec `+` et `str()` | Fonctionne, mais les **f-strings** (`f"texte {variable}"`) sont plus lisibles et sont le standard actuel |

---

## 12. Pièges et messages d'erreur

### Les pièges de syntaxe

| Piège | Symptôme | Correction |
|---|---|---|
| Deux points `:` oubliés | `SyntaxError` | Toujours `:` après `if`, `else`, `for`, `while`, `def` |
| Indentation incohérente | `IndentationError` | 4 espaces, jamais de tabulations mélangées |
| `=` au lieu de `==` | `SyntaxError` dans un `if` | Un égal je range, deux égals je demande |
| `true` au lieu de `True` | `NameError` | `True` et `False` avec une majuscule |
| `AND` au lieu de `and` | `SyntaxError` | Minuscules pour les opérateurs logiques |
| `^` au lieu de `**` | **Aucune erreur, résultat faux** | `**` pour la puissance |
| Guillemets oubliés | `NameError` | Le texte va entre `"` |

### Lire un message d'erreur Python

Python indique **le fichier, la ligne et le type d'erreur**. Lis-le du bas vers le haut, la dernière ligne est la plus informative.

| Erreur | Ce que ça veut dire | Où chercher |
|---|---|---|
| `SyntaxError` | La phrase est mal formée | Deux points, parenthèses, guillemets |
| `IndentationError` | Décalage incohérent | Espaces et tabulations mélangés |
| `NameError` | Nom inconnu | Faute de frappe, ou variable utilisée avant d'être créée |
| `TypeError` | Opération entre types incompatibles | Il manque un `str()` ou un `int()` |
| `ValueError` | Bon type, mauvaise valeur | `int("abc")` est impossible |
| `FileNotFoundError` | Fichier introuvable | Nom, ou mauvais dossier de travail |
| `IndexError` | Élément hors de la liste | On a demandé `liste[5]` sur 3 éléments |
| `ZeroDivisionError` | Division par zéro | Tester le diviseur avant |

> Même logique que les erreurs PowerShell notées dans GRIMOIRE.md : **savoir lire le type d'erreur, c'est savoir où chercher.** Une erreur de syntaxe ne se corrige pas comme une erreur de type.

---

## 13. Mémo express

```python
# AFFICHER
print("texte")
print(f"valeur : {variable}")

# VARIABLES
nom = "Abdoulaye"        # str
age = 30                 # int
prix = 19.99             # float
actif = True             # bool
ports = [22, 80, 443]    # list

# CONVERSION
str(30)  |  int("42")  |  float("3.14")

# CONDITION
if age >= 18 and actif:
    print("ok")
elif age < 13:
    print("enfant")
else:
    print("autre")

# BOUCLES
for i in range(51):          # 0 à 50
    print(i)

for port in ports:
    print(port)

i = 0
while i < 10:
    i += 1

# FONCTION
def additionner(a, b):
    return a + b

resultat = additionner(2, 3)

# FICHIER : lire
with open("fichier.txt", "r") as f:
    for ligne in f:
        print(ligne.strip())

# FICHIER : écrire
with open("sortie.txt", "w") as f:
    f.write("contenu\n")

# IMPORT
import datetime
print(datetime.datetime.now())
```

---

## 14. Projets réalisés

| Projet | Notions travaillées | Statut |
|---|---|---|
| Hello World | `print()`, guillemets, commentaires | fait |
| Calculatrice | opérateurs `+ - * / % **` | fait |
| Variable `height` | affectation, mise à jour | fait |
| **shipping.py** | `if/else`, calcul de frais de port selon le montant | fait |
| Boucle 0 à 50 | `for`, `range()` | fait |
| **bitcoin.py** | `def`, paramètres, `return`, `if` sur le résultat | fait |
| Lecture de `flag.txt` | `open()`, `read()` | fait |
| Import `datetime` | `import`, appel de méthode | fait |

---

## À faire ensuite (mis à jour à chaque session)

- [ ] Réécrire `shipping.py` et `bitcoin.py` **de mémoire**, sans regarder. Si je n'y arrive pas, je ne l'ai pas appris
- [ ] Écrire un script qui lit un fichier et n'affiche que les lignes contenant un mot donné
- [ ] Refaire le même script en écrivant le résultat dans un fichier de sortie
- [ ] Découvrir `argparse` pour passer le mot à chercher en option plutôt qu'en dur dans le code
