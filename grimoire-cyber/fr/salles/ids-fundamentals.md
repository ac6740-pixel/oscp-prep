---
titre: "Salle — IDS Fundamentals"
type: salle
module: "Solutions de securite / Defense"
langue: fr
themes: [26-defense-pare-feu-ids, ../annexes/snort-aide-memoire]
maj: 2026-10-01
---

# Salle — IDS Fundamentals

> **Parcours :** Cyber Security 101 · **Module :** Solutions de securite / Defense

## Objectif

Comprendre les systemes de detection d'intrusion et prendre en main Snort.

## Notions clés

- IDS (detecte et alerte) vs IPS (detecte et bloque)
- **HIDS** (sur un hote) vs **NIDS** (sur le reseau)
- Detection par **signature** vs par **anomalie** (et les zero-days)
- Les 3 modes de Snort : sniffer, journalisation, NIDS
- Le format d'une regle Snort

## Outils et commandes rencontrés

- `snort -c`, `-r`, `-A`, regles dans `local.rules`

## Le réflexe à retenir

> Seule la detection par anomalie attrape les zero-days ; la signature ne voit que le connu.

## Pour approfondir

- [[../themes/26-defense-pare-feu-ids]] — IDS et Snort
- [[../annexes/snort-aide-memoire]] — aide-memoire Snort
