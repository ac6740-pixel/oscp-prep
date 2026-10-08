---
titre: "Salle — Snort Challenge - The Basics"
type: salle
module: "Solutions de securite / Defense"
langue: fr
themes: [26-defense-pare-feu-ids, ../annexes/snort-aide-memoire]
maj: 2026-10-01
---

# Salle — Snort Challenge - The Basics

> **Parcours :** Cyber Security 101 · **Module :** Solutions de securite / Defense

## Objectif

Ecrire et depanner des regles Snort pour detecter differents trafics, et lire les paquets.

## Notions clés

- Ecrire une regle de detection (TCP par port, FTP, fichiers par signature)
- Les regles a contenu (`content:`) pour un texte ou une signature de fichier
- Compter les paquets detectes (ligne `Alerts:` du resume)
- Lire un paquet precis du pcap (`snort -r fichier -n N -v`)
- Depanner les erreurs de syntaxe et de version (Snort 2 vs 3)

## Outils et commandes rencontrés

- `snort -c local.rules -r X.pcap -A full`, `content:"..."`, operateurs `->` et `<>`

## Le réflexe à retenir

> Toute ligne non-regle commence par `#`, on vide le journal avant chaque run, et `-q` masque le compte recherche.

## Pour approfondir

- [[../themes/26-defense-pare-feu-ids]] — IDS et Snort
- [[../annexes/snort-aide-memoire]] — aide-memoire Snort complet
