---
titre: "Défense — Scanners de vulnérabilités"
theme: "Défense / Blue team"
niveau: "Intermédiaire"
langue: fr
salles_liees:
  - "Vulnerability Scanner Overview"
tags: [defense, vulnerabilite, nessus, openvas, cve, cvss, scan, authentifie, remediation]
maj: 2026-09-20
---

# Défense — Scanners de vulnérabilités

> **En une phrase.** Un **scanner de vulnérabilités** compare automatiquement un système à une base
> de faiblesses connues (les CVE) et en dresse la liste, priorisée par gravité (le score CVSS). C'est
> l'outil qui industrialise ce que Nmap `-sV` esquissait (chapitre 09) : passer d'« un service en
> version X » à « voici ses failles connues et leur criticité ».

**Analogie directrice.** Le scanner de vulnérabilités est le **contrôle technique** d'une flotte de
véhicules : il passe chaque voiture au banc, coche une liste de défauts connus (freins usés, pneus
lisses…), et rend un rapport hiérarchisé. Il ne répare rien et ne prouve pas l'exploitabilité — il
**signale** ce qui devrait être vérifié et corrigé en priorité. Utile côté défense pour se durcir,
côté offensif pour repérer vite les cibles fragiles.

---

## 1. À quoi sert un scanner

Le scanner automatise trois étapes : **découvrir** les hôtes et services (comme Nmap, chapitre 09),
**identifier** leurs versions, puis **comparer** ces versions à une base de vulnérabilités connues.
Il produit un rapport de failles classées par gravité.

| Scanner | Nature |
|---|---|
| **Nessus** (Tenable) | Le standard commercial, très répandu |
| **OpenVAS / Greenbone** | L'alternative libre de référence |
| **Qualys**, **Nexpose** (Rapid7) | Solutions d'entreprise (souvent cloud) |

> **La différence avec l'exploitation.** Un scanner **détecte** une vulnérabilité potentielle ; il ne
> l'**exploite** pas (contrairement à Metasploit) et ne prouve pas qu'elle est réellement
> attaquable. Il peut se tromper (faux positifs). C'est un outil de **cartographie du risque**, pas de
> preuve. La validation manuelle reste nécessaire — un scanner qui crie « critique » peut viser une
> faille non exploitable dans le contexte réel.

---

## 2. Les types de scan

Deux axes structurent tout scan :

**Authentifié vs non authentifié :**

| | Non authentifié | Authentifié |
|---|---|---|
| Point de vue | Celui d'un **attaquant externe** sans compte | Celui d'un utilisateur **connecté** |
| Voit | Ce qui est exposé de l'extérieur | L'intérieur : correctifs manquants, configs, logiciels installés |
| Précision | Limitée, plus de faux positifs | Bien plus complète et fiable |

**Interne vs externe :**

| | Externe | Interne |
|---|---|---|
| Position | Depuis Internet | Depuis le réseau interne |
| Simule | Un attaquant distant | Un attaquant déjà entré, ou un initié |

> **Penser comme un agent — les deux regards.** Le scan **externe non authentifié** montre la surface
> qu'un attaquant voit en premier (chapitre 09). Le scan **interne authentifié** révèle ce qu'il
> trouverait **après** un accès — les correctifs manquants exploitables pour l'escalade (chapitres
> 03-04). Les deux comptent : le premier ferme la porte d'entrée, le second limite les dégâts une fois
> dedans (défense en profondeur, chapitre 30). Un défenseur qui ne fait que de l'externe ignore tout
> son intérieur mou.

---

## 3. CVE — l'identité d'une vulnérabilité

Une **CVE** (*Common Vulnerabilities and Exposures*) est l'identifiant unique et universel d'une
vulnérabilité connue, au format `CVE-ANNÉE-NUMÉRO` :

```
CVE-2021-44228   → Log4Shell (chapitre 31)
CVE-2017-0144    → EternalBlue / MS17-010 (chapitre 31)
```

> **Le langage commun.** La CVE est à la vulnérabilité ce que le SHA-256 est au fichier (chapitre 14)
> : un identifiant que tout le monde partage. Le scanner rapporte des CVE ; on les recherche ensuite
> dans **Exploit-DB** (`searchsploit`) ou la base **NVD** pour savoir s'il existe un exploit public.
> C'est le pont entre « ce logiciel est vulnérable » et « voici comment on l'attaque » (chapitre 20).

---

## 4. CVSS — mesurer la gravité

Le **CVSS** (*Common Vulnerability Scoring System*) attribue à chaque vulnérabilité un score de **0 à
10**, pour prioriser les corrections.

| Score CVSS (v3) | Gravité |
|---|---|
| 0.0 | Aucune |
| 0.1 – 3.9 | Faible |
| 4.0 – 6.9 | Moyenne |
| 7.0 – 8.9 | Élevée |
| 9.0 – 10.0 | **Critique** |

Le score se calcule à partir d'un **vecteur** décrivant la faille. Les critères clés :

- **Vecteur d'attaque** : réseau (à distance) > local > physique — une faille exploitable à distance
  est bien plus grave.
- **Complexité** : faible (facile) > élevée.
- **Privilèges requis** : aucun > utilisateur > admin.
- **Interaction utilisateur** : aucune (l'attaque est automatique) > requise.
- **Impact** : sur la confidentialité, l'intégrité, la disponibilité (le fameux **CIA**, chapitre 30).

> **Penser comme un agent — lire un CVSS avec discernement.** Un `9.8 critique` exploitable **à
> distance, sans authentification, sans interaction** (comme Log4Shell) est une urgence absolue :
> n'importe qui, depuis Internet, sans rien, peut frapper. À l'inverse, un `7.0` qui exige un accès
> local **et** des privilèges admin est bien moins pressant en pratique. Le score brut ne suffit pas :
> l'agent lit le **vecteur** et le **contexte** (la faille est-elle exposée ? y a-t-il un exploit
> public ?). Prioriser par CVSS **et** exploitabilité réelle, pas par le seul chiffre.

---

## 5. Du scan à la remédiation

Le scan n'est qu'une étape. Le cycle défensif complet :

```
1. SCANNER      → liste des vulnérabilités (CVE + CVSS)
2. PRIORISER    → par gravité ET exposition ET exploit disponible
3. REMÉDIER     → corriger : patcher, reconfigurer, isoler
4. VÉRIFIER     → re-scanner pour confirmer la correction
5. RECOMMENCER  → la gestion des vulnérabilités est continue, pas ponctuelle
```

> **La gestion des vulnérabilités est un cycle.** De nouvelles CVE paraissent chaque jour ; un système
> « sain » aujourd'hui ne l'est plus demain. Le scan est donc **récurrent**, pas ponctuel. C'est
> l'antidote direct à la catégorie « composants vulnérables » de l'OWASP (chapitre 21) et à l'escalade
> par CVE noyau (chapitre 03) : maintenir à jour, c'est fermer en continu les portes que l'attaquant
> énumère.

---

## 6. Désobéir (les deux côtés)

- **On te dit « le scanner n'a rien trouvé, le système est sûr ».** Un scan **non authentifié** ne
  voit que la surface ; l'intérieur peut être criblé de correctifs manquants. « Rien trouvé » dépend
  d'où l'on regarde et avec quels droits. Refaire le scan **authentifié**.
- **On te dit « cette faille est critique (9.8), corrigeons-la d'abord ».** Vérifie le **vecteur** :
  est-elle réellement exposée ? exploitable dans **ce** contexte ? Un 9.8 non atteignable passe après
  un 7.0 exposé sur Internet. Le chiffre seul ne priorise pas.
- **On te dit (côté offensif) « le scanner a listé les CVE, l'exploitation est faite ».** Non : le
  scanner **détecte**, il n'exploite pas et se trompe (faux positifs). Il faut **valider** chaque
  piste à la main (chapitre 20). Le rapport est une liste de leads, pas de trophées.
- **On te dit « on a scanné le mois dernier, c'est bon ».** De nouvelles CVE sont sorties depuis. Sans
  scan **récurrent**, la photo d'hier ne dit rien du système d'aujourd'hui.

> **Principe.** Le scanner de vulnérabilités matérialise une vérité des deux camps : la sécurité n'est
> pas un état mais un **flux**. Chaque jour, de nouvelles failles paraissent et de nouveaux logiciels
> vieillissent. Le défenseur scanne, priorise et corrige **en continu** ; l'attaquant scanne les mêmes
> systèmes en quête de la CVE que le défenseur n'a pas encore corrigée. La fenêtre entre la publication
> d'une CVE et son correctif est exactement le terrain de jeu de l'agent — et la course que le
> défenseur doit gagner. Personne ne « finit » de sécuriser un système.

---

## À retenir

1. **Le scanner détecte** (CVE + CVSS), il n'exploite pas et se trompe (faux positifs) — valider à la
   main.
2. **Authentifié > non authentifié** : le premier voit l'intérieur (correctifs manquants), bien plus
   complet.
3. **Interne vs externe** : la surface externe (porte d'entrée) et l'intérieur mou (post-accès) —
   les deux comptent.
4. **CVE** = identifiant universel d'une faille ; on la relie à un exploit via `searchsploit`/Exploit-DB.
5. **CVSS 0–10** : lire le **vecteur** (à distance ? sans auth ? sans interaction ?), pas le seul
   chiffre.
6. **Cycle** : scanner → prioriser → remédier → vérifier → recommencer (gestion **continue**).
7. La sécurité est un **flux**, pas un état : la fenêtre CVE-publiée / correctif est le champ de
   bataille.

---

## Voir aussi

- [[09-reseau-nmap]] — la découverte et détection de version que le scanner industrialise
- [[21-owasp-top-10]] — « composants vulnérables » (A06), directement adressé par le scan
- [[03-linux-escalade-privileges]] — les CVE de correctifs manquants exploitées en escalade
- [[31-exploits-notables]] — Log4Shell, EternalBlue : CVE, CVSS, exploitation
- [[30-principes-securite]] — défense en profondeur, gestion du risque
- Fiche salle : [[../salles/vulnerability-scanner-overview]]
