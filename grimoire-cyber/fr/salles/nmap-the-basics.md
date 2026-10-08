---
titre: "Salle — Nmap: The Basics"
type: salle
module: "Réseau"
langue: fr
themes: [09-reseau-nmap]
maj: 2026-10-01
---

# Salle — Nmap: The Basics

> **Parcours :** Cyber Security 101 · **Module :** Réseau

## Objectif

Découvrir les hôtes actifs et les services d'un réseau avec Nmap.

## Notions clés

- La découverte d'hôtes (*host discovery*)
- Les types de scans de ports et l'état des ports (ouvert, fermé, filtré)
- La détection de version et d'OS
- Le timing (`-T0` à `-T5`) et la discrétion
- Les formats de sortie (`-oN`, `-oX`, `-oG`, `-oA`)

## Outils et commandes rencontrés

- `nmap -sn`, `-sS`, `-sU`, `-sV`, `-O`, `-p-`, `-T4`, `-oA`

## Le réflexe à retenir

> On ne scanne que ce qu'on est autorisé à scanner. Et un port filtré ne veut pas dire fermé.

## Pour approfondir

- [[../themes/09-reseau-nmap]] — Nmap en détail
