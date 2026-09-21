---
titre: "Défense — Logs et SIEM"
theme: "Défense / Blue team"
niveau: "Intermédiaire"
langue: fr
salles_liees:
  - "Logs Fundamentals"
  - "Introduction to SIEM"
tags: [defense, logs, siem, correlation, detection, splunk, elk, alerte, journalisation]
maj: 2026-09-20
---

# Défense — Logs et SIEM

> **En une phrase.** Les **logs** sont la mémoire d'un système : chaque connexion, chaque commande,
> chaque erreur y laisse une ligne. Le **SIEM** les rassemble de partout, les corrèle et lève des
> alertes. Sans logs, une intrusion est invisible ; sans SIEM, les logs sont un océan illisible.
> C'est le capteur central de tout le chapitre 22.

**Analogie directrice.** Chaque machine tient son **journal de bord** (les logs), mais dispersés,
personne ne voit l'image d'ensemble : le garde du hall ignore ce qu'a vu celui du parking. Le SIEM
est la **salle de contrôle** qui rapatrie tous les journaux sur un même mur d'écrans, les met en
regard, et fait sonner l'alarme quand plusieurs signaux anodins, **corrélés**, dessinent une
attaque. Le tout vaut plus que la somme des parties.

---

## 1. Qu'est-ce qu'un log

Un **log** (journal) est un enregistrement horodaté d'un événement. Presque tout composant en
produit :

| Source de log | Ce qu'elle enregistre |
|---|---|
| **Système** (`syslog`, journalctl, Event Log) | Démarrages, services, erreurs |
| **Authentification** (`auth.log`) | Connexions, `sudo`, échecs — **capitale** |
| **Serveur web** (access.log) | Chaque requête HTTP (traces d'attaques web) |
| **Pare-feu / IDS** | Trafic bloqué, alertes réseau |
| **Applicatif** | Événements métier |
| **Endpoint / EDR** | Processus, connexions, comportements |

Une ligne de log typique porte : **quand** (horodatage), **qui** (utilisateur/IP), **quoi**
(l'action), **où** (le système), **résultat** (succès/échec).

> **Penser comme un agent — les logs, la mémoire que l'attaquant veut effacer.** Tout le chapitre 02
> l'a montré : l'`auth.log` enregistre les connexions SSH et les `sudo`, l'`access.log` garde les
> requêtes d'injection, l'historique retient les commandes. L'attaquant tente de les vider. **Mais**
> — et c'est tout l'enjeu du SIEM — si les logs sont **expédiés en temps réel** vers un serveur
> central, effacer la copie locale ne sert à **rien** : l'original est déjà hors d'atteinte. Le SIEM
> transforme une trace effaçable en preuve permanente.

---

## 2. Le SIEM — centraliser, corréler, alerter

Un **SIEM** (*Security Information and Event Management*) fait trois choses fondamentales :

1. **Collecter** — rapatrier les logs de **toutes** les sources en un point unique.
2. **Normaliser** — les mettre à un format commun (un « échec de connexion » se dit différemment
   sous Linux, Windows, un pare-feu — le SIEM les unifie).
3. **Corréler et alerter** — appliquer des règles qui relient des événements et lèvent une alerte.

Les plus connus : **Splunk**, la pile **ELK** (Elasticsearch, Logstash, Kibana), **Wazuh**,
Microsoft Sentinel.

> **La corrélation, la vraie valeur.** Un échec de connexion SSH est anodin. **Cent** échecs en une
> minute depuis une IP, **suivis d'un succès**, puis d'un `sudo`, puis d'une connexion sortante — ça,
> c'est une intrusion. Aucun log isolé ne le dit ; leur **corrélation** le hurle. Le SIEM est la
> machine qui voit le motif que l'œil humain, noyé dans des millions de lignes, ne verrait jamais.

---

## 3. Les cas d'usage (règles de détection)

Un **cas d'usage** (*use case*) est une règle de détection ciblant un comportement précis. Exemples
classiques :

| Cas d'usage | Ce qu'il détecte |
|---|---|
| Force brute | N échecs de connexion puis un succès depuis la même IP |
| Élévation suspecte | Un compte ordinaire qui obtient soudain des droits admin |
| Connexion impossible | Deux connexions du même compte depuis deux pays en 5 minutes |
| Exfiltration | Volume sortant anormal, ou vers une IP inconnue |
| Beaconing | Connexions régulières à intervalle fixe (C2, chapitre 22) |
| Living off the land | `winword.exe` qui lance `powershell.exe` (chapitre 05) |

> **Penser comme un agent — écrire la détection, c'est connaître l'attaque.** Chaque cas d'usage est
> le **négatif** d'une technique offensive du grimoire. Pour détecter la force brute (chapitre 15),
> il faut savoir à quoi elle ressemble dans les logs. Pour détecter le Pass-the-Hash (chapitre 04),
> il faut connaître sa signature. **L'ingénieur détection pense comme l'attaquant** — c'est pourquoi
> les meilleurs défenseurs ont une solide culture offensive. On ne détecte bien que ce qu'on sait
> faire.

---

## 4. Rechercher dans les logs

L'analyse repose sur le **requêtage**. Chaque SIEM a son langage (SPL pour Splunk, KQL pour
Sentinel, Lucene pour ELK), mais la logique rejoint le `grep | sort | uniq` du chapitre 01 :

```
# Splunk (SPL) — top des IP sources d'échecs de connexion
index=auth action=failure | stats count by src_ip | sort -count

# L'équivalent conceptuel en ligne de commande (chapitre 01)
grep "Failed password" /var/log/auth.log | awk '{print $11}' | sort | uniq -c | sort -rn
```

> **Le pont avec le chapitre 01.** Un SIEM industrialise ce que `grep`, `awk`, `sort` et `uniq -c`
> font à la main : compter, regrouper, classer, faire ressortir l'anomalie. Qui maîtrise le pipe Unix
> comprend instantanément la logique d'un SIEM — c'est le même raisonnement, à une autre échelle.

---

## 5. Désobéir (côté défense)

- **On te dit « l'attaquant a effacé les logs, on ne saura rien ».** Si un SIEM les collectait en
  temps réel, la copie locale effacée est sans importance : l'original est au central. Et un
  `auth.log` vidé **est** une alerte en soi (une règle détecte les logs manquants).
- **On te dit « aucune alerte, donc aucune intrusion ».** Peut-être qu'aucune **règle** ne couvre
  cette technique. L'absence d'alerte mesure la couverture de détection, pas la sécurité réelle. Le
  *threat hunting* (chapitre 22) cherche justement dans les logs ce qu'aucune règle n'a levé.
- **On te dit « ce log est trop volumineux à analyser ».** C'est exactement le rôle du SIEM : le
  requêtage cible la ligne qui compte parmi des millions. « Trop de données » n'est un problème que
  sans outil de corrélation.
- **On te dit « chaque événement est normal ».** Isolément, oui — c'est la **séquence corrélée** qui
  trahit l'attaque. Le SIEM voit le motif que les événements séparés cachent.

> **Principe.** Les logs incarnent une vérité têtue : un système compromis **se souvient** de ce
> qu'on lui a fait, à un endroit que l'attaquant ne contrôle pas entièrement. Le SIEM industrialise
> cette mémoire et la met hors de portée. La bataille du chapitre 02 — l'attaquant qui efface — est
> perdue d'avance face à un SIEM bien configuré : on ne peut pas effacer ce qui est déjà parti
> ailleurs. La journalisation centralisée est, pour un coût modeste, l'une des défenses les plus
> décisives qui soient.

---

## À retenir

1. **Les logs = la mémoire du système** ; l'`auth.log` (connexions, `sudo`) est la source capitale.
2. **Le SIEM** collecte, normalise, **corrèle** et alerte — de toutes les sources en un point.
3. **La corrélation** révèle l'attaque que nul log isolé ne montre (100 échecs + 1 succès + `sudo`).
4. **Les cas d'usage** sont le négatif des techniques offensives : détecter = connaître l'attaque.
5. **Le requêtage SIEM** est le `grep | sort | uniq -c` du chapitre 01, à l'échelle industrielle.
6. **La collecte temps réel** met les logs hors de portée de l'effacement local (bataille du
   chapitre 02 gagnée d'avance).
7. Pas d'alerte ≠ pas d'intrusion : ça mesure la **couverture**, d'où le *threat hunting*.

---

## Voir aussi

- [[22-defense-soc]] — le SIEM comme capteur central du SOC
- [[26-defense-pare-feu-ids]] — l'IDS, une source d'alertes du SIEM
- [[02-linux-utilisateurs-processus]] — les logs locaux et l'anti-forensique
- [[01-linux-ligne-de-commande]] — `grep`/`sort`/`uniq`, la logique du requêtage
- [[23-defense-forensique]] — la forensique de logs
- Fiches salles : [[../salles/logs-fundamentals]], [[../salles/introduction-to-siem]]
