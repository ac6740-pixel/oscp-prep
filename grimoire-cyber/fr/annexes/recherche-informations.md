---
titre: "Annexe — Recherche d'informations (Search Skills)"
theme: "Annexe / Méthode"
langue: fr
salles: [search-skills]
tags: [annexe, recherche, methode, documentation, cve, nvd, virustotal]
maj: 2026-10-01
---

# Annexe — Recherche d'informations (Search Skills)

Savoir **trouver vite une information fiable** est la compétence la plus transversale du métier : un
analyste SOC vérifie la réputation d'un fichier, un administrateur cherche le correctif d'une faille,
tout le monde lit de la documentation. Cette annexe rassemble la méthode et les sources de référence.

---

## 1. Évaluer une source avant de la croire

| Critère | Question à se poser |
|---|---|
| **Source** | Qui publie ? Éditeur officiel, chercheur reconnu, ou forum anonyme ? |
| **Preuves** | L'affirmation est-elle étayée (référence, démonstration, documentation) ? |
| **Cohérence** | D'autres sources indépendantes disent-elles la même chose ? |
| **Fraîcheur** | La date est-elle récente ? Une version ou une vulnérabilité évolue vite. |

> **Le réflexe.** Une seule source ne suffit pas pour décider. On recoupe toujours.

---

## 2. Affiner une recherche web

| Opérateur | Effet | Exemple |
|---|---|---|
| `"..."` | Expression exacte | `"connection refused" ssh` |
| `site:` | Limite à un domaine | `site:docs.python.org argparse` |
| `filetype:` | Limite à un type de fichier | `filetype:pdf guide durcissement` |
| `-mot` | Exclut un mot | `python -serpent` |
| `OR` | L'un ou l'autre | `nmap OR tcpdump tutoriel` |

---

## 3. Les sources de référence

| Source | À quoi elle sert |
|---|---|
| **CVE** (MITRE) | L'identifiant unique d'une vulnérabilité publique (`CVE-ANNÉE-NUMÉRO`), voir chapitre 27 |
| **NVD** (NIST) | La fiche détaillée d'une CVE : description, score **CVSS**, versions touchées, correctifs |
| **VirusTotal** | Vérifier la **réputation** d'un hash, d'un fichier ou d'une URL auprès de nombreux antivirus (chapitre 28) |
| **Documentation officielle** | La référence exacte d'un outil ou d'un langage (Microsoft Learn, docs Python, etc.) |
| **GitHub** | Le code source, la documentation et les *issues* des outils open source |

> **Attention VirusTotal.** On y soumet un **hash** plutôt que le fichier lui-même quand le fichier
> peut contenir des données confidentielles : un fichier envoyé devient consultable par d'autres.

---

## 4. La documentation en ligne de commande

```
man nmap            # le manuel complet d'une commande (q pour quitter, /mot pour chercher)
nmap --help         # l'aide courte intégrée à l'outil
apropos réseau      # chercher quelle commande parle d'un sujet
Get-Help Get-Process -Examples   # l'équivalent PowerShell, avec exemples
```

> **Le réflexe.** Avant de chercher sur Internet, `man` ou `--help` : la réponse exacte pour **ta**
> version de l'outil est souvent déjà sur la machine.

---

## À retenir

1. On juge une source sur **qui, preuves, cohérence, fraîcheur**, et on recoupe.
2. Les opérateurs (`""`, `site:`, `filetype:`, `-`, `OR`) rendent une recherche précise.
3. **CVE** identifie, **NVD** détaille et note (CVSS), **VirusTotal** donne la réputation d'un hash.
4. `man`, `--help`, `Get-Help` : la documentation est déjà sur la machine.

---

## Voir aussi

- [[../themes/27-defense-scanners-vulnerabilites]] — CVE, CVSS et gestion des correctifs
- [[../themes/28-malware-analyse-statique]] — le hash comme premier réflexe d'analyse
- [[../themes/14-crypto-hachage]] — calculer un hash (`sha256sum`)
- Fiche salle : [[../salles/search-skills]]
