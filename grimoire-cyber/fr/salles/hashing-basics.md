---
titre: "Salle — Hashing Basics"
type: salle
module: "Cryptographie"
langue: fr
themes: [14-crypto-hachage, 15-crypto-cassage-mots-de-passe]
maj: 2026-10-01
---

# Salle — Hashing Basics

> **Parcours :** Cyber Security 101 · **Module :** Cryptographie

## Objectif

Comprendre les fonctions de hachage, leur role dans le stockage des mots de passe et la verification d'integrite.

## Notions clés

- Proprietes d'un hash : taille fixe, a sens unique, effet avalanche
- Les **collisions** et les algorithmes devenus faibles (MD5, SHA-1)
- Pourquoi on ne stocke jamais un mot de passe en clair
- Le **sel** (*salt*) contre les tables precalculees
- Reconnaitre un format de hash
- Hachage n'est ni encodage ni chiffrement

## Outils et commandes rencontrés

- `sha256sum`, `md5sum`

## Le réflexe à retenir

> Un hash ne se dechiffre pas : on le compare. Un hash casse rapidement revele surtout un mot de passe devinable.

## Pour approfondir

- [[../themes/14-crypto-hachage]] — hachage et integrite
- [[../themes/15-crypto-cassage-mots-de-passe]] — le cassage de mots de passe
