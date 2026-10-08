---
titre: "Salle — Shells Overview"
type: salle
module: "Web"
langue: fr
themes: [10-shells-et-reverse-shells]
maj: 2026-10-01
---

# Salle — Shells Overview

> **Parcours :** Cyber Security 101 · **Module :** Web

## Objectif

Comprendre les types de shells obtenus lors d'un acces, et comment on les ecoute et les stabilise.

## Notions clés

- **Reverse shell** (la cible se connecte a l'attaquant) vs **bind shell** (la cible ecoute)
- Pourquoi un reverse shell passe mieux un pare-feu (trafic sortant)
- Les ecouteurs (`nc`) et les charges utiles selon la cible
- Les *web shells* et la stabilisation d'un shell

## Outils et commandes rencontrés

- `nc -lvnp`, stabilisation TTY avec `python3 -c 'import pty; pty.spawn(...)'`

## Le réflexe à retenir

> Cote defense, une connexion sortante vers une IP inconnue depuis un serveur interne est un signe classique de reverse shell.

## Pour approfondir

- [[../themes/10-shells-et-reverse-shells]] — les shells en detail
