---
titre: "Salle — Digital Forensics Fundamentals"
type: salle
module: "Solutions de securite / Defense"
langue: fr
themes: [23-defense-forensique, 28-malware-analyse-statique]
maj: 2026-10-01
---

# Salle — Digital Forensics Fundamentals

> **Parcours :** Cyber Security 101 · **Module :** Solutions de securite / Defense

## Objectif

Decouvrir l'investigation numerique : methode, preuves et outils.

## Notions clés

- La methodologie **NIST** : Collection, Examination, Analysis, Reporting
- La **chaine de possession** (recevabilite de la preuve)
- L'**ordre de volatilite** (capturer la RAM avant le disque)
- Les **bloqueurs d'ecriture** (*write blockers*)
- L'extraction de metadonnees (`pdfinfo`, `exiftool`)

## Outils et commandes rencontrés

- `pdfinfo`, `exiftool`, FTK Imager, Autopsy, Volatility

## Le réflexe à retenir

> Si la chaine de possession est rompue, la preuve n'est plus recevable : on documente chaque manipulation.

## Pour approfondir

- [[../themes/23-defense-forensique]] — la forensique en detail
- [[../themes/28-malware-analyse-statique]] — l'analyse memoire
