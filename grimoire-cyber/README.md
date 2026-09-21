# Grimoire Cyber — Cyber Security 101

> **Français ci-dessous · English below.**
> Un grimoire de cybersécurité bilingue, exhaustif, exploitable partout : définitions,
> commandes, code, exemples, analogies, pièges — et, à chaque page, la **posture d'agent**
> (comment on abuse du mécanisme) et le réflexe de **désobéissance** (violer la contrainte
> annoncée pour voir où elle ne tient pas).

---

## 🇫🇷 Français

Ce dépôt est le grimoire de terrain issu du parcours **Cyber Security 101** (TryHackMe),
entièrement réécrit, approfondi et réorganisé par thème. Il ne suit pas l'ordre du cours :
il est fait pour qu'on **cherche par sujet** en situation, pas pour réviser salle par salle.

### Comment l'utiliser

- **Les chapitres thématiques** (`fr/themes/`) sont le cœur : la connaissance réorganisée
  par domaine. C'est ce qu'on consulte quand on travaille.
- **Les fiches par salle** (`fr/salles/`) retracent chaque salle TryHackMe et renvoient
  vers les chapitres thématiques (aucune duplication).
- **Les annexes** (`fr/annexes/`) : aide-mémoires transversaux (ports, raccourcis, vecteurs
  CVSS, one-liners).

### Deux rubriques présentes partout

1. **Penser comme un agent** — devant chaque mécanisme : « qu'est-ce que ça me révèle ? »
   et « comment je le détourne ? ».
2. **Désobéir** — chaque contrainte annoncée (format imposé, bouton grisé, fichier
   « caché », permission refusée) est une hypothèse du concepteur : on la teste
   systématiquement.

### Structure

```
grimoire-cyber/
├── fr/                     # version française
│   ├── themes/             # chapitres par domaine (le cœur)
│   ├── salles/             # une fiche par salle TryHackMe
│   └── annexes/            # aide-mémoires transversaux
└── en/                     # version anglaise (miroir)
    ├── themes/
    ├── rooms/
    └── appendices/
```

### Conventions

- **Nommage** : `NN-slug.md` (numéro de chapitre + slug). Le numéro est **stable** entre
  FR et EN (le chapitre 03 est la même notion dans les deux langues).
- **Liens croisés** : `[[NN-slug]]` (style wiki, compatible Obsidian/Foam). Sans extension.
- **Front-matter YAML** en tête de chaque fiche (titre, thème, niveau, salles liées, tags).
- **Code** : toujours en blocs délimités, copiable. Ce que le cours avait en captures
  d'écran est ici restitué en **texte réutilisable**.
- **Rédigé en Markdown** : lisible partout, versionnable sous Git, convertible en
  PDF/HTML/Word à tout moment.

### Plan des chapitres

| # | Thème | Chapitre |
|---|---|---|
| **Systèmes** | | |
| 01 | Linux | Fondamentaux et ligne de commande |
| 02 | Linux | Utilisateurs, processus, services |
| 03 | Linux | Escalade de privilèges |
| 04 | Windows | Fondamentaux (architecture, comptes, registre) |
| 05 | Windows | Ligne de commande & PowerShell |
| **Réseau** | | |
| 06 | Réseau | Modèles, protocoles, ports |
| 07 | Réseau | Protocoles sécurisés (TLS, SSH, VPN) |
| 08 | Réseau | Analyse de trafic (Wireshark, tcpdump, tshark) |
| 09 | Réseau | Nmap — découverte et scan |
| **Accès** | | |
| 10 | Accès | Shells & reverse shells |
| 11 | Cloud | Fondamentaux de sécurité cloud |
| **Cryptographie** | | |
| 12 | Crypto | Bases (symétrique / asymétrique) |
| 13 | Crypto | Clé publique, PKI, certificats |
| 14 | Crypto | Hachage & intégrité |
| 15 | Crypto | Cassage de mots de passe (John, Hydra) |
| **Web & offensif** | | |
| 16 | Web | Fondamentaux (HTTP, requêtes, en-têtes) |
| 17 | Web | JavaScript côté client |
| 18 | Web | SQL & injection |
| 19 | Web | Burp Suite |
| 20 | Web | Énumération (Gobuster, SQLMap, ToolsRus) |
| 21 | Web | OWASP Top 10 |
| **Défense / Blue team** | | |
| 22 | Défense | Sécurité défensive & SOC |
| 23 | Défense | Forensique numérique |
| 24 | Défense | Réponse à incident |
| 25 | Défense | Logs & SIEM |
| 26 | Défense | Pare-feu & IDS (Snort) |
| 27 | Défense | Scanners de vulnérabilités |
| **Malware** | | |
| 28 | Malware | Analyse statique (CAPA, REMnux, FlareVM) |
| 29 | Malware | CyberChef & décodage |
| **Principes** | | |
| 30 | Principes | Principes de sécurité (CIA, AAA…) |
| 31 | Principes | Exploits notables (Moniker Link, EternalBlue) |

État d'avancement : voir [`fr/INDEX.md`](fr/INDEX.md).

---

## 🇬🇧 English

This repository is the field grimoire built from the **Cyber Security 101** path
(TryHackMe), fully rewritten, deepened and reorganised by theme. It does not follow the
course order: it is built so you **search by topic** in the field, not revise room by room.

### How to use it

- **Thematic chapters** (`en/themes/`) are the core: knowledge reorganised by domain. This
  is what you consult while working.
- **Room notes** (`en/rooms/`) trace each TryHackMe room and link back to the thematic
  chapters (no duplication).
- **Appendices** (`en/appendices/`): cross-cutting cheat sheets (ports, shortcuts, CVSS
  vectors, one-liners).

### Two rubrics on every page

1. **Think like an operator** — facing any mechanism: "what does this reveal to me?" and
   "how do I subvert it?".
2. **Disobey** — every stated constraint (enforced format, greyed-out button, "hidden"
   file, permission denied) is a designer's assumption: test it systematically.

### Conventions

- **Naming**: `NN-slug.md`. The number is **stable** across FR and EN (chapter 03 is the
  same notion in both languages).
- **Cross-links**: `[[NN-slug]]` (wiki style, Obsidian/Foam-compatible). No extension.
- **YAML front-matter** at the top of each note.
- **Code** always in fenced, copy-pasteable blocks. What the course had as screenshots is
  restored here as **reusable text**.

The chapter plan mirrors the French table above. Progress: see [`en/INDEX.md`](en/INDEX.md).

---

*Grimoire rédigé en Markdown. Auteur : Ablo. — Written in Markdown. Author: Ablo.*
