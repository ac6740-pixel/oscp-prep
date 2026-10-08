---
titre: "Salle — Logs Fundamentals"
type: salle
module: "Solutions de securite / Defense"
langue: fr
themes: [25-logs-et-siem]
maj: 2026-10-01
---

# Salle — Logs Fundamentals

> **Parcours :** Cyber Security 101 · **Module :** Solutions de securite / Defense

## Objectif

Apprendre a lire et analyser les journaux, matiere premiere de la detection.

## Notions clés

- Les types de journaux (systeme, securite, reseau, web)
- Les **Event IDs Windows** cles (4624/4625 connexion, 4720 creation de compte, 104 effacement, 4688 processus)
- L'analyse des journaux Apache
- Les commandes d'analyse (`cat`, `grep`, `less`)

## Outils et commandes rencontrés

- Observateur d'evenements Windows, `grep "IP" access.log`, `less`

## Le réflexe à retenir

> Sans journaux, une intrusion est invisible : la journalisation est la condition de toute detection.

## Pour approfondir

- [[../themes/25-logs-et-siem]] — journaux et SIEM
