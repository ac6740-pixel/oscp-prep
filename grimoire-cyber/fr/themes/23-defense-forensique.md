---
titre: "Défense — Forensique numérique"
theme: "Défense / Blue team"
niveau: "Intermédiaire"
langue: fr
salles_liees:
  - "Digital Forensics Fundamentals"
tags: [defense, forensique, dfir, volatilite, preuve, chaine-de-custody, timeline, memoire]
maj: 2026-09-20
---

# Défense — Forensique numérique

> **En une phrase.** La forensique numérique, c'est l'**enquête après coup** : reconstituer ce qui
> s'est passé sur un système à partir des traces laissées, tout en préservant les preuves pour
> qu'elles tiennent devant un tribunal. C'est le miroir exact de l'anti-forensique offensive
> (chapitre 02) : là où l'attaquant efface, l'analyste reconstitue.

**Analogie directrice.** L'analyste forensique est le **médecin légiste** de la scène de crime
numérique. Il ne poursuit pas le coupable en direct (c'est la réponse à incident, chapitre 24) :
il arrive après, photographie tout **avant d'y toucher**, prélève les indices dans le bon ordre —
du plus fragile au plus stable — et reconstitue le déroulé. Une preuve mal prélevée est une preuve
perdue, en cybersécurité comme au pénal.

---

## 1. Les principes intangibles

Toute la forensique repose sur deux règles absolues :

1. **Préserver l'original.** On ne travaille **jamais** sur les données d'origine, mais sur une
   **copie bit à bit** (*image*). Toute analyse se fait sur la copie ; l'original est scellé.
2. **Prouver l'intégrité.** On calcule le **hachage** (chapitre 14) de la preuve à la saisie, et on
   le revérifie ensuite : si le hachage est identique, la preuve n'a pas été altérée. C'est
   l'application forensique directe du chapitre 14.

**La chaîne de possession (*chain of custody*)** documente **qui** a touché la preuve, **quand** et
**pourquoi**, sans interruption. Une rupture dans cette chaîne rend la preuve irrecevable — le
détail juridique qui invalide une enquête entière.

---

## 2. L'ordre de volatilité — le prélèvement dans le bon ordre

Les données disparaissent à des vitesses différentes. On prélève **du plus volatil au plus
durable**, sinon on perd l'éphémère en s'occupant du permanent :

| Ordre | Source | Durée de vie | Contient |
|---|---|---|---|
| 1 | **Registres, cache CPU** | Nanosecondes | Insaisissable en pratique |
| 2 | **Mémoire vive (RAM)** | Jusqu'à l'extinction | **Processus, clés, mots de passe, malware en mémoire** |
| 3 | **État réseau** | Secondes-minutes | Connexions actives, tables ARP |
| 4 | **Processus en cours** | Variable | Ce qui s'exécute |
| 5 | **Disque** | Durable | Fichiers, logs, artefacts |
| 6 | **Sauvegardes, archives** | Très durable | L'historique |

> **Penser comme un agent — la RAM d'abord, le trésor éphémère.** La mémoire vive contient ce que le
> disque ne verra jamais : un **malware qui ne s'exécute qu'en mémoire** (chapitre 05, 10), les
> **clés de chiffrement** en clair, les mots de passe déchiffrés, les connexions C2 actives.
> Éteindre la machine détruit tout cela. D'où la règle : **capturer la RAM avant de débrancher**
> (*memory dump*), avec des outils comme **Volatility**. C'est précisément pourquoi l'attaquant
> privilégie l'exécution en mémoire — pour que sa trace meure avec l'extinction, si l'analyste n'a
> pas été assez rapide.

---

## 3. Les grands domaines

| Domaine | Objet | Outils |
|---|---|---|
| **Forensique disque** | Fichiers, systèmes de fichiers, effacés | Autopsy, Sleuth Kit, FTK |
| **Forensique mémoire** | La RAM capturée | **Volatility** (chapitre 28) |
| **Forensique réseau** | Le trafic capturé | Wireshark, tcpdump (chapitre 08) |
| **Forensique de logs** | Les journaux | SIEM, grep (chapitres 02, 25) |

> **La forensique mémoire, reine de l'analyse de malware.** Volatility exhume de la RAM capturée les
> processus cachés (`pstree`, `psscan`), les connexions réseau (`netscan`), le code injecté
> (`malfind`), les commandes tapées. Un malware qui se cache parfaitement sur le disque (*fileless*)
> est **nu** dans la mémoire, car il doit bien s'exécuter quelque part. C'est le pont direct vers le
> chapitre [[28-malware-analyse-statique]].

---

## 4. Les artefacts — où les traces se cachent

Un **artefact** est une trace laissée par une activité, souvent à l'insu de l'utilisateur. Le
défenseur sait où les chercher — et l'attaquant, où les effacer :

| Système | Artefacts révélateurs |
|---|---|
| **Linux** | `~/.bash_history`, `/var/log/auth.log`, fichiers récents, cron, `/tmp` |
| **Windows** | Registre (clés `Run`), journaux d'événements, *Prefetch*, *ShellBags*, `NTUSER.DAT` |
| **Navigateur** | Historique, cache, cookies, téléchargements |
| **Métadonnées de fichiers** | Dates MAC (Modified, Accessed, Created), auteur, GPS d'une photo |

> **Penser comme un agent — les horodatages MAC et le *timestomping*.** Chaque fichier porte des
> **dates** : modifié, accédé, créé (*MAC times*). Elles permettent à l'analyste de bâtir une
> **timeline** — la chronologie de l'intrusion. L'attaquant tente de les falsifier (`touch -r`,
> chapitre 02 : le *timestomping*). Mais la parade forensique est subtile : la date `ctime` (change
> de métadonnées) est plus dure à falsifier que la `mtime`, et le **journal du système de fichiers**
> (MFT sous NTFS) garde souvent une trace de la manipulation. Le mensonge sur une date en crée une
> autre ailleurs.

---

## 5. La timeline — reconstituer le déroulé

Le livrable central : une **chronologie** ordonnée de tous les événements (création de fichiers,
connexions, exécutions, logs), corrélant les artefacts de toutes les sources en un récit cohérent.

```
10:02  Connexion SSH depuis 45.155.x.x (auth.log)
10:03  Création de /tmp/linpeas.sh (MAC times)
10:05  Ajout d'une clé dans authorized_keys (mtime)   ← persistance !
10:07  Nouveau service systemd "update.service"       ← persistance !
10:12  Connexion sortante vers 45.155.x.x:443         ← C2 (netflow)
```

> **La timeline démasque l'attaquant.** Reliés, les artefacts racontent l'histoire que chaque trace
> isolée cachait : l'entrée, l'escalade, la persistance (chapitres 02-03), l'exfiltration. C'est
> l'exact négatif de la chaîne d'attaque du grimoire — le défenseur remonte le fil que l'attaquant a
> déroulé.

---

## 6. Désobéir (côté défense)

- **On te dit « le fichier a été supprimé, la preuve est perdue ».** Sous Linux comme sous Windows,
  `rm`/`del` ne supprime souvent que la **référence** ; les données restent sur le disque jusqu'à
  réécriture (*data carving*, récupération). « Supprimé » ne veut pas dire « effacé ».
- **On te dit « l'attaquant a vidé les logs ».** Le vide **est** une preuve : un `auth.log` soudain
  vide crie « manipulation ». Et les logs sont souvent déjà répliqués vers un **SIEM** (chapitre 25)
  hors de portée de l'attaquant. Effacer la copie locale ne détruit pas l'original.
- **On te dit « ces dates prouvent que le fichier est ancien ».** Vérifie la `ctime` et la MFT, pas
  seulement la `mtime` affichée : le *timestomping* laisse des incohérences. Une preuve qui semble
  trop propre est suspecte.
- **On te dit « la machine est éteinte, on ne peut plus rien tirer ».** Le disque garde énormément
  (artefacts, fichiers effacés, registre). On a perdu la RAM, pas l'enquête. Et un instantané VSS
  (chapitre 04) contient parfois un état antérieur intact.

> **Principe.** La forensique est la revanche de la **persistance des traces** sur l'illusion de
> l'effacement. L'attaquant croit disparaître ; mais chaque action laisse une empreinte à un niveau
> qu'il ne contrôle pas — la RAM qu'il n'a pas nettoyée, la `ctime` qu'il n'a pas su falsifier, le
> log déjà parti vers le SIEM, le fichier « supprimé » encore sur le disque. L'analyste méthodique
> reconstitue toujours plus que l'attaquant ne croit avoir laissé. Effacer parfaitement est presque
> impossible — c'est l'espoir du défenseur.

---

## À retenir

1. **Deux règles absolues** : ne jamais toucher l'original (copie bit à bit) ; prouver l'intégrité
   par le **hachage** (chapitre 14).
2. **Chaîne de possession** : qui, quand, pourquoi — une rupture invalide la preuve.
3. **Ordre de volatilité** : capturer la **RAM avant d'éteindre** (processus, clés, malware
   *fileless*).
4. **Volatility** exhume de la mémoire ce que le disque ne montre pas — le pont vers l'analyse de
   malware.
5. **Artefacts** : `bash_history`, registre, Prefetch, MAC times, historique navigateur.
6. **Timeline** : corréler les traces en une chronologie qui démasque la chaîne d'attaque.
7. Le *timestomping* et l'effacement laissent des **incohérences** ; effacer parfaitement est
   presque impossible.

---

## Voir aussi

- [[24-defense-reponse-incident]] — ce qu'on fait de l'enquête (contenir, éradiquer)
- [[28-malware-analyse-statique]] — Volatility, l'analyse du malware trouvé
- [[08-reseau-analyse-trafic]] — la forensique réseau (captures)
- [[02-linux-utilisateurs-processus]] — l'anti-forensique offensive (l'autre côté)
- [[14-crypto-hachage]] — le hachage qui prouve l'intégrité des preuves
- Fiche salle : [[../salles/digital-forensics-fundamentals]]
