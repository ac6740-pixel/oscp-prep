---
titre: "Défense — Sécurité défensive et SOC"
theme: "Défense / Blue team"
niveau: "Fondamental → Intermédiaire"
langue: fr
salles_liees:
  - "Defensive Security Intro"
  - "SOC Fundamentals"
tags: [defense, blue-team, soc, siem, edr, detection, triage, alerte, mitre]
maj: 2026-09-20
---

# Défense — Sécurité défensive et SOC

> **En une phrase.** Jusqu'ici, le grimoire attaquait ; ce thème **défend**. La sécurité
> défensive (*blue team*) consiste à **détecter, analyser et répondre** aux intrusions que les
> vingt et un chapitres précédents savaient mener. Comprendre l'attaque est la meilleure école de
> défense — et inversement : chaque technique offensive laisse une trace que le défenseur apprend
> à voir.

**Analogie directrice.** Si l'attaquant est le cambrioleur (tout le grimoire jusqu'ici), le SOC
est le **centre de surveillance de l'immeuble** : des caméras (capteurs) partout, des écrans
(SIEM) où remontent les alertes, des agents (analystes) qui trient les signaux, distinguent le
chat du quartier du vrai intrus, et déclenchent l'intervention. La défense n'est pas un mur —
c'est une **vigilance organisée**.

---

## 1. Offensif vs défensif — les deux moitiés du métier

| | Red team (offensif) | Blue team (défensif) |
|---|---|---|
| Objectif | Trouver et exploiter les failles | Détecter, prévenir, répondre |
| Posture | Il suffit d'**une** faille | Il faut couvrir **toutes** les portes |
| Outils | Nmap, Burp, Metasploit… | SIEM, IDS, EDR, forensique |
| Mental | « Comment j'entre ? » | « Comment je le vois entrer ? » |

> **L'asymétrie fondatrice.** L'attaquant n'a besoin que d'**un** point faible ; le défenseur doit
> les tenir **tous**. C'est ce déséquilibre qui rend la détection si cruciale : on ne peut pas
> tout empêcher, alors on mise sur **voir vite** ce qui est passé. Le défenseur qui a lu les
> chapitres offensifs sait *où* regarder — c'est pourquoi les deux moitiés sont indissociables.

---

## 2. Le SOC — centre des opérations de sécurité

Un **SOC** (*Security Operations Center*) est l'équipe (et la plateforme) qui **surveille en
continu** le système d'information pour détecter et traiter les incidents. Il fonctionne souvent
24/7, en niveaux :

| Niveau | Rôle |
|---|---|
| **Tier 1 — Triage** | Trier les alertes : lesquelles sont réelles ? Écarter les faux positifs |
| **Tier 2 — Investigation** | Analyser en profondeur les alertes confirmées |
| **Tier 3 — Chasse (*threat hunting*)** | Chercher proactivement les menaces non détectées |
| **Ingénierie de détection** | Écrire et affiner les règles de détection |

> **Penser comme un agent — le triage est le champ de bataille.** Un SOC croule sous les alertes,
> dont l'immense majorité sont des **faux positifs**. Le vrai travail du Tier 1 est de distinguer
> le bruit du signal — et c'est précisément la faille que l'attaquant exploite : **noyer** l'action
> malveillante dans le bruit normal. Un scan lent (`-T2`, chapitre 09), un shell sur le port 443
> (chapitre 10), du LOLBAS (chapitre 05) : tout vise à **ressembler au bruit de fond**. La défense
> mature investit donc dans la réduction du bruit autant que dans la détection.

---

## 3. Les capteurs — d'où viennent les alertes

Le SOC voit à travers des **capteurs** disséminés dans le SI :

| Capteur | Ce qu'il voit | Chapitre lié |
|---|---|---|
| **SIEM** | Agrège et corrèle **tous les logs** | 25 |
| **IDS/IPS** | Le **trafic réseau** suspect (signatures) | 26 |
| **EDR** (*Endpoint Detection & Response*) | Le comportement des **postes** (processus, mémoire) | 04, 05 |
| **Antivirus / Defender** | Les fichiers malveillants connus | 04 |
| **Journaux d'authentification** | Les connexions, `sudo`, échecs | 02 |

> **EDR, le cauchemar de l'attaquant moderne.** L'EDR ne cherche pas des signatures de fichiers
> (contournables, chapitre 28) mais des **comportements** : un `winword.exe` qui lance
> `powershell.exe` qui ouvre une connexion réseau = chaîne suspecte, même si chaque maillon est
> « légitime ». C'est pourquoi l'offensif moderne mise sur le *living off the land* (chapitres 02,
> 05) et l'exécution en mémoire — pour que la **chaîne** paraisse normale.

---

## 4. La détection — signatures, anomalies, comportements

Trois grandes approches, complémentaires :

| Approche | Principe | Force / faiblesse |
|---|---|---|
| **Par signatures** | Reconnaître un motif malveillant **connu** | Précis, mais aveugle au nouveau (0-day) |
| **Par anomalie** | Repérer ce qui s'écarte de la **normale** | Détecte l'inconnu, mais bruyant (faux positifs) |
| **Par comportement** | Reconnaître un **enchaînement** d'actions suspect | Le cœur de l'EDR moderne |

> **Penser comme un agent — le *beaconing*.** Un malware qui contacte son C2 (chapitre 28) le fait
> souvent à **intervalle régulier** (toutes les 60 s). Cette régularité trop parfaite est une
> anomalie : aucun humain ne navigue avec une telle métronomie. Le défenseur la traque dans les
> logs réseau (chapitre 08). L'attaquant riposte en **randomisant** l'intervalle (*jitter*). Course
> permanente entre la régularité qui trahit et le hasard qui camoufle.

---

## 5. MITRE ATT&CK — le langage commun de la menace

**MITRE ATT&CK** est la matrice de référence qui catalogue les **tactiques** (le *pourquoi* :
accès initial, persistance, exfiltration…) et les **techniques** (le *comment*) des attaquants,
observées dans le monde réel.

```
TACTIQUE (l'objectif)     ex. Persistence
   └── TECHNIQUE (la méthode)   ex. T1053 Scheduled Task/Job
          └── SOUS-TECHNIQUE    ex. T1053.005 (schtasks)
```

> **Penser comme un agent — ATT&CK relie l'attaque et la défense.** Chaque geste offensif du
> grimoire a un identifiant ATT&CK : la clé SSH ajoutée (chapitre 02) = Persistence, le
> Pass-the-Hash (chapitre 04) = Lateral Movement, le reverse shell (chapitre 10) = Command &
> Control. Le SOC utilise ATT&CK pour **cartographier ce qu'il sait détecter** et repérer ses
> angles morts. Pour l'attaquant, c'est la carte de ce que le défenseur cherche — donc de ce qu'il
> faut camoufler. Détaillé dans l'annexe [[../annexes/mitre-attack]].

---

## 6. Désobéir (côté défense — retourner le raisonnement)

La rubrique s'inverse : ici, « désobéir » signifie **ne pas croire les hypothèses rassurantes du
défenseur naïf**, et penser comme l'attaquant pour mieux le contrer.

- **On te dit « l'antivirus protège le poste ».** Il attrape le connu. Un attaquant obfusque,
  exécute en mémoire, vit sur les binaires légitimes (chapitre 05). Le défenseur mature ajoute
  l'**EDR comportemental** — car la signature seule est un mur avec une porte connue.
- **On te dit « aucune alerte, donc tout va bien ».** L'absence d'alerte peut signifier l'absence
  de **capteur**, pas l'absence d'intrusion. « On ne voit rien » n'est rassurant que si l'on
  regarde au bon endroit. Le *threat hunting* part précisément de l'hypothèse inverse : **supposer**
  la compromission et la chercher.
- **On te dit « ce trafic est normal ».** Le malveillant se cache dans le normal (beaconing dans du
  HTTPS, exfiltration dans du DNS). Le défenseur suspecte la régularité trop parfaite et le volume
  anormal, pas seulement les signatures.
- **On te dit « le pare-feu bloque les intrusions ».** Il bloque l'**entrée**. Mais l'attaquant
  entre par un reverse shell **sortant** (chapitre 10) et se déplace en **interne**. La défense
  périmétrique seule est une coquille dure autour d'un cœur mou — d'où la **défense en profondeur**
  (chapitre 30).

> **Principe.** La sécurité défensive n'est pas l'art d'empêcher — c'est l'art de **voir**. On ne
> peut pas fermer toutes les portes (l'attaquant n'en a besoin que d'une), alors on instrumente
> tout, on réduit le bruit, et on entraîne l'œil à distinguer le signal. Le meilleur défenseur est
> celui qui **pense comme l'attaquant** : il sait quelle trace laisse chaque technique, donc où
> poser ses capteurs. C'est pourquoi ce grimoire enseigne l'attaque **et** la défense : ce sont
> deux lectures du même terrain.

---

## À retenir

1. **Blue team = détecter, analyser, répondre** ; l'asymétrie : l'attaquant a besoin d'une faille,
   le défenseur doit toutes les tenir.
2. **Le SOC** trie (Tier 1), investigue (Tier 2), chasse (Tier 3) ; le **triage** est le vrai
   champ de bataille (bruit vs signal).
3. **Capteurs** : SIEM (logs), IDS (réseau), EDR (comportement des postes), AV (fichiers connus).
4. **EDR comportemental** > signatures : il voit les **enchaînements** suspects (d'où le LOTL
   offensif).
5. **Détection** : signatures (connu), anomalie (inconnu, bruyant), comportement (enchaînements).
6. **MITRE ATT&CK** : le langage commun qui relie chaque technique offensive à sa détection.
7. La défense, c'est **voir**, pas seulement empêcher — d'où l'instrumentation et le *threat
   hunting*.

---

## Voir aussi

- [[23-defense-forensique]] — enquêter après l'incident
- [[24-defense-reponse-incident]] — le cycle de réponse
- [[25-logs-et-siem]] — le capteur central du SOC
- [[26-defense-pare-feu-ids]] — le capteur réseau (Snort)
- [[30-principes-securite]] — défense en profondeur, moindre privilège
- [[../annexes/mitre-attack]] — la matrice ATT&CK en détail
- Fiches salles : [[../salles/defensive-security-intro]], [[../salles/soc-fundamentals]]
