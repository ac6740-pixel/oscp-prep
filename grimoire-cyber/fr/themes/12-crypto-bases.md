---
titre: "Cryptographie — Les bases"
theme: "Cryptographie"
niveau: "Fondamental → Intermédiaire"
langue: fr
salles_liees:
  - "Cryptography Basics"
tags: [crypto, chiffrement, symetrique, asymetrique, xor, cesar, cle, modulo]
maj: 2026-09-20
---

# Cryptographie — Les bases

> **En une phrase.** La cryptographie rend un message illisible pour tous, sauf pour qui
> détient la clé. C'est le socle de HTTPS, de SSH, des VPN, des mots de passe stockés — bref,
> de toute la sécurité moderne. Un agent n'a pas besoin d'être mathématicien, mais il doit
> savoir **ce que chaque outil protège, et où l'implémentation trahit la théorie**.

**Analogie directrice.** Le chiffrement est un coffre-fort. L'**algorithme** est la marque du
coffre (connue de tous, éprouvée par des experts) ; la **clé** est la combinaison (secrète).
La sécurité ne repose **jamais** sur le secret de la marque — un bon coffre reste sûr même si
tout le monde connaît son modèle. Elle repose uniquement sur le secret de la combinaison.
C'est le principe de Kerckhoffs, et l'inverse — le « chiffrement maison secret » — est le
premier réflexe de l'amateur et la première erreur.

---

## 1. Le vocabulaire fondateur

| Terme | Définition |
|---|---|
| **Texte clair** (*plaintext*) | Le message lisible d'origine |
| **Texte chiffré** (*ciphertext*) | Le message rendu illisible |
| **Chiffrement** | Clair → chiffré |
| **Déchiffrement** | Chiffré → clair (avec la clé) |
| **Clé** | Le secret qui commande le chiffrement/déchiffrement |
| **Algorithme** (*cipher*) | La méthode mathématique employée (AES, RSA…) |

> **Le principe de Kerckhoffs, à graver.** *Un système doit rester sûr même si tout, sauf la
> clé, est public.* La force vient de la **clé**, pas du secret de l'algorithme. Les
> algorithmes sérieux (AES, RSA) sont **publics**, audités par le monde entier depuis des
> décennies. Un algorithme « secret et maison » n'a pas été testé — donc il est faible. C'est
> pourquoi l'agent se méfie de toute « crypto propriétaire ».

---

## 2. Chiffrements historiques — pour comprendre l'idée

Faibles aujourd'hui, mais ils enseignent les mécanismes.

**César** — décaler chaque lettre d'un rang fixe (la clé) :

```
Clair :  HELLO      décalage de 3 →
Chiffré: KHOOR
```

Cassé en quelques secondes : seulement 25 clés possibles (force brute), ou analyse de
fréquence des lettres. **ROT13** est un César de 13.

> **Penser comme un agent — reconnaître et casser.** Face à un texte chiffré simple : si les
> longueurs de mots sont préservées et qu'il n'y a qu'un décalage, c'est un chiffre par
> substitution (César, Vigenère). **CyberChef** (voir [[29-malware-cyberchef]]) et son
> « Magic » détectent et cassent automatiquement ces classiques. Beaucoup de CTF et de
> malwares amateurs s'appuient encore dessus.

---

## 3. XOR — l'opération reine

Le **OU exclusif** (XOR, noté ⊕) est l'opération de chiffrement la plus simple et la plus
répandue en pratique — briquant de nombreux algorithmes modernes et de très nombreux
malwares.

```
0 ⊕ 0 = 0     1 ⊕ 0 = 1
0 ⊕ 1 = 1     1 ⊕ 1 = 0
```

Sa **propriété magique** : appliquer XOR deux fois avec la même clé **redonne l'original**.

```
"HELLO" ⊕ clé = chiffré
chiffré  ⊕ clé = "HELLO"
```

Un **seul** algorithme chiffre *et* déchiffre. Trois lignes de code, très rapide.

> **Penser comme un agent — XOR en malware.** Sa simplicité en fait le favori des auteurs de
> malware pour **masquer** des chaînes (URL de C2, commandes) et tromper les antivirus à
> signatures. Un XOR à clé d'un octet se casse par force brute (256 clés) :
>
> ```bash
> python3 -c "d=open('f.bin','rb').read(); [print(k, bytes(b^k for b in d[:20])) for k in range(256)]"
> ```
>
> Si la clé se répète (XOR répétitif), l'analyse statistique la retrouve. C'est un pilier de
> l'analyse de malware ([[28-malware-analyse-statique]]).

---

## 4. Symétrique contre asymétrique — LA distinction

Toute la cryptographie moderne se répartit en deux familles :

| | Symétrique | Asymétrique |
|---|---|---|
| Clés | **Une seule** clé partagée | **Une paire** : publique + privée |
| Chiffre avec | La clé secrète | La clé **publique** |
| Déchiffre avec | La **même** clé secrète | La clé **privée** |
| Vitesse | **Rapide** | **Lent** |
| Exemples | AES, ChaCha20, DES | RSA, ECC, Diffie-Hellman |
| Problème | Comment **partager** la clé sans qu'elle fuite ? | Résout ce problème |

**Le problème de la distribution de clé.** Le symétrique est rapide mais suppose que les deux
parties **partagent déjà** la clé secrète — comment la transmettre sans qu'un espion
l'intercepte ? L'asymétrique résout élégamment ce paradoxe : on chiffre avec la clé
**publique** de quelqu'un (qu'il peut diffuser au monde entier), et lui seul déchiffre avec sa
clé **privée**.

**Analogie du cadenas.** La clé publique est un **cadenas ouvert** que je distribue à tous.
N'importe qui peut fermer une boîte avec (chiffrer), mais moi seul possède la **clé** qui
l'ouvre (déchiffrer). Diffuser des cadenas ouverts ne compromet rien.

> **Le meilleur des deux mondes (c'est TLS et SSH).** L'asymétrique est trop lent pour de gros
> volumes. Solution universelle : utiliser l'**asymétrique** juste pour échanger en secret
> une **clé de session symétrique**, puis chiffrer tout le trafic en **symétrique** (rapide).
> C'est exactement la poignée de main TLS ([[07-reseau-protocoles-securises]]) et le
> fonctionnement de SSH. Comprendre ce mariage, c'est comprendre le chiffrement d'Internet.

---

## 5. Un peu de mathématiques : le modulo

L'asymétrique repose sur l'**arithmétique modulaire** — l'« arithmétique de l'horloge ». `17
mod 12 = 5` (17 heures = 5 h sur un cadran). Sa vertu cryptographique : c'est une opération
**facile dans un sens, très difficile à inverser**. Multiplier deux grands nombres premiers
est trivial ; retrouver ces deux facteurs à partir du produit est quasi impossible (pour de
grands nombres). Cette asymétrie « facile/difficile » est le fondement de RSA
([[13-crypto-cle-publique]]).

---

## 6. Désobéir

- **On te dit « j'ai inventé mon propre chiffrement, il est incassable ».** C'est l'aveu
  d'une faiblesse : non audité = non fiable. On casse presque toujours la crypto maison. La
  robustesse vient de l'exposition publique, pas du secret de la méthode.
- **On te dit « c'est chiffré, donc illisible ».** Peut-être en transit — mais la clé traîne
  peut-être dans le code, la configuration, la mémoire ; l'algorithme est peut-être obsolète
  (DES, RC4) ; le XOR a peut-être une clé d'un octet. On n'attaque pas les maths, on attaque
  leur **mise en œuvre** ([[07-reseau-protocoles-securises]]).
- **On te dit « ce texte est encodé, c'est protégé ».** **Encoder n'est pas chiffrer** :
  Base64, hexa, URL-encoding sont réversibles **sans clé** (voir §7). Confondre les deux est
  une faille en soi — beaucoup de « protections » ne sont que de l'encodage déguisé.

> **Principe.** La cryptographie bien conçue est solide ; c'est presque toujours son
> **environnement** qui cède : une clé mal rangée, un algorithme périmé, un encodage pris
> pour un chiffrement, une crypto maison jamais testée. L'agent ne combat pas AES — il
> cherche la clé sous le paillasson.

---

## 7. Piège à ne jamais confondre : encoder ≠ chiffrer ≠ hacher

| Opération | But | Réversible ? | Clé ? |
|---|---|---|---|
| **Encoder** (Base64, hexa) | Représenter des données dans un autre format | **Oui, trivialement** | Non |
| **Chiffrer** (AES, RSA) | Rendre secret | Oui, **avec la clé** | Oui |
| **Hacher** (SHA-256) | Empreinte à sens unique | **Non** | Non |

> Le **Base64** (`SGVsbG8=`) ressemble à du chiffré aux yeux d'un débutant, mais se décode
> sans aucune clé : `echo "SGVsbG8=" | base64 -d`. Voir ces trois notions comme distinctes est
> un réflexe fondamental — développé côté hachage dans [[14-crypto-hachage]].

---

## À retenir

1. **Kerckhoffs** : la sécurité vient de la **clé**, jamais du secret de l'algorithme.
2. **XOR** : chiffre et déchiffre avec la même clé ; favori des malwares ; cassable si clé
   courte.
3. **Symétrique** (une clé, rapide, AES) vs **asymétrique** (paire de clés, lent, RSA).
4. **Le problème de distribution de clé** : l'asymétrique le résout (cadenas ouvert).
5. **TLS/SSH** = asymétrique pour échanger la clé, symétrique pour le trafic.
6. **Encoder ≠ chiffrer ≠ hacher** : Base64 se décode sans clé.
7. On attaque la **mise en œuvre**, pas les mathématiques.

---

## Voir aussi

- [[13-crypto-cle-publique]] — RSA, Diffie-Hellman, certificats, PGP
- [[14-crypto-hachage]] — le sens unique, le stockage des mots de passe
- [[07-reseau-protocoles-securises]] — TLS/SSH : la crypto en action
- [[29-malware-cyberchef]] — décoder et casser les chiffres classiques
- Fiche salle : [[../salles/cryptography-basics]]
