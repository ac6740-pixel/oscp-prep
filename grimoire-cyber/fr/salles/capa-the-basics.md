---
titre: "Salle — CAPA: The Basics"
type: salle
module: "Malware"
langue: fr
themes: [28-malware-analyse-statique, ../annexes/mitre-attack]
maj: 2026-10-01
---

# Salle — CAPA: The Basics

> **Parcours :** Cyber Security 101 · **Module :** Malware

## Objectif

Comprendre comment CAPA deduit les capacites d'un binaire sans l'executer.

## Notions clés

- L'analyse statique (sans execution, sans risque)
- Les capacites deduites par motifs d'instructions
- Le lien avec **MITRE ATT&CK**, **MBC** et **MAEC**
- Lire un rapport CAPA (identite, capacites)

## Outils et commandes rencontrés

- `capa malware.bin`, `-v`, `-vv`

## Le réflexe à retenir

> CAPA voit ce que `strings` rate : les chaines construites en memoire et les motifs assembleur.

## Pour approfondir

- [[../themes/28-malware-analyse-statique]] — analyse statique
- [[../annexes/mitre-attack]] — ATT&CK, MBC, MAEC
