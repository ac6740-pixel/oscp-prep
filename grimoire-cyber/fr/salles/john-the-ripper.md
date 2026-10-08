---
titre: "Salle — John the Ripper: The Basics"
type: salle
module: "Cryptographie"
langue: fr
themes: [15-crypto-cassage-mots-de-passe, 14-crypto-hachage]
maj: 2026-10-01
---

# Salle — John the Ripper: The Basics

> **Parcours :** Cyber Security 101 · **Module :** Cryptographie

## Objectif

Utiliser John the Ripper pour evaluer la robustesse de mots de passe haches, dans un cadre autorise.

## Notions clés

- Attaque par dictionnaire (ex. rockyou) et identification du format
- Hash Windows (NTLM) et hash Linux (`/etc/shadow`, prepare avec `unshadow`)
- Le mode single crack et les regles personnalisees
- Les utilitaires `*2john` pour archives et cles protegees (zip, rar, SSH)

## Outils et commandes rencontrés

- `john`, `unshadow`, `zip2john`, `rar2john`, `ssh2john`

## Le réflexe à retenir

> Si John retrouve un mot de passe en quelques secondes, c'est l'argument le plus concret pour imposer des mots de passe longs.

## Pour approfondir

- [[../themes/15-crypto-cassage-mots-de-passe]] — John en detail
- [[../themes/14-crypto-hachage]] — les formats de hash
