---
titre: "Défense — Réponse à incident"
theme: "Défense / Blue team"
niveau: "Intermédiaire"
langue: fr
salles_liees:
  - "Incident Response Fundamentals"
tags: [defense, dfir, incident, picerl, nist, containment, eradication, playbook]
maj: 2026-09-20
---

# Défense — Réponse à incident

> **En une phrase.** La forensique enquête ; la **réponse à incident** (IR) **agit**. C'est le
> processus organisé qui va de « une alerte est confirmée » à « la menace est éradiquée et le
> système rétabli », en limitant les dégâts et en apprenant de l'événement. Face à une intrusion,
> la panique coûte cher ; un processus rôdé sauve l'organisation.

**Analogie directrice.** La réponse à incident, c'est le **protocole des pompiers**. On ne se
précipite pas dans les flammes : on évalue (où brûle-t-il ?), on **circonscrit** (couper la
propagation avant d'éteindre), on éteint, on vérifie qu'aucune braise ne couve, puis on répare et
on tire les leçons. Éteindre trop vite sans circonscrire, c'est laisser le feu repartir ailleurs —
l'erreur classique du défenseur pressé.

---

## 1. Le cycle de vie — PICERL

Le cadre le plus enseigné (proche du modèle NIST) découpe la réponse en **six phases** :

| Phase | Nom | En une phrase |
|---|---|---|
| **P** | **Préparation** | Se doter d'outils, de plans et de personnel **avant** l'incident |
| **I** | **Identification** | Confirmer qu'un incident réel a lieu (vs faux positif) |
| **C** | **Containment** (Confinement) | **Stopper la propagation** sans tout casser |
| **E** | **Eradication** | Éliminer la cause racine (malware, accès, compte) |
| **R** | **Recovery** (Rétablissement) | Remettre en service proprement, surveiller |
| **L** | **Lessons learned** (Leçons) | Analyser, documenter, améliorer |

> **Le piège de l'ordre.** La tentation du débutant est d'**éradiquer** avant de **confiner** :
> voir le malware et le supprimer aussitôt. Erreur. Sans confinement préalable, l'attaquant, encore
> connecté, redéploie ailleurs, efface ses traces, ou déclenche une charge destructrice en
> représailles. On **circonscrit d'abord** (isoler la machine du réseau), on comprend l'ampleur,
> **puis** on éradique. Le bon ordre est la moitié du métier.

---

## 2. Les phases en détail

**Préparation** — la seule phase qui se joue **avant**. Sans elle, tout le reste improvise :
équipe désignée, procédures écrites (*playbooks*), outils prêts, sauvegardes testées,
journalisation en place (chapitre 25). *« On ne monte pas la caserne pendant l'incendie. »*

**Identification** — trier le vrai du faux (le triage du SOC, chapitre 22). Quelle est l'étendue ?
Quels systèmes, quelles données, quel vecteur d'entrée ? On qualifie la gravité.

**Containment** — deux temps : confinement **court terme** (isoler la machine du réseau
immédiatement) puis **long terme** (correctifs temporaires pour maintenir l'activité). Objectif :
**empêcher la propagation** sans détruire les preuves (chapitre 23).

**Eradication** — supprimer la cause racine : le malware, **tous** les accès de l'attaquant (clés
SSH ajoutées, comptes créés, services de persistance — chapitres 02-04), la vulnérabilité
exploitée. Rater **un seul** point de persistance = l'attaquant revient.

**Recovery** — restaurer depuis des sauvegardes **saines**, remettre en production progressivement,
et **surveiller étroitement** le retour de l'attaquant.

**Lessons learned** — la réunion post-mortem : qu'est-ce qui a marché, qu'est-ce qui a manqué,
comment détecter plus tôt la prochaine fois. C'est ce qui alimente la **Préparation** du prochain
cycle — la boucle se referme.

---

## 3. Penser comme un agent — le confinement contre la persistance

Tout le grimoire offensif a construit la **persistance** (chapitres 02-04) : clés SSH, services,
tâches planifiées, comptes cachés, Golden Ticket. La réponse à incident est la bataille pour la
**déloger entièrement**.

> **Le duel éradication vs persistance.** L'attaquant a semé **plusieurs** portes dérobées
> précisément pour survivre à une éradication partielle : si le défenseur supprime le malware
> évident mais oublie la clé SSH dans `authorized_keys` ou le service systemd « update.service »,
> l'attaquant **revient dès le lendemain**. C'est pourquoi l'éradication exige l'énumération
> exhaustive de tous les mécanismes de persistance possibles — la même liste que celle qui a servi
> à les poser. Le défenseur qui a lu les chapitres 02-04 sait **où** chercher les backdoors.
> Souvent, la seule éradication vraiment sûre est la **reconstruction complète** à partir d'une
> image saine.

---

## 4. Playbooks et automatisation (SOAR)

Un **playbook** est une procédure écrite d'avance pour un type d'incident (rançongiciel, phishing,
compromission de compte) : qui fait quoi, dans quel ordre. Le **SOAR** (*Security Orchestration,
Automation and Response*) automatise ces réponses (isoler un poste, bloquer une IP, désactiver un
compte) pour gagner les minutes qui comptent.

> **Pourquoi la vitesse est tout.** Entre l'accès initial et l'exfiltration ou le chiffrement, il
> peut ne s'écouler que des **minutes** (les rançongiciels modernes). Un playbook rôdé et un SOAR
> qui isole automatiquement une machine à la première alerte confirmée transforment une catastrophe
> en incident contenu. La préparation, encore et toujours.

---

## 5. Désobéir (côté défense)

- **On te dit « on voit le malware, supprimons-le tout de suite ».** Non : on **confine d'abord**.
  Éradiquer avant de confiner alerte l'attaquant connecté et détruit les preuves. L'instinct
  d'effacer vite est l'erreur.
- **On te dit « le malware est supprimé, l'incident est clos ».** As-tu retiré **toutes** les
  persistances ? La clé SSH, le service, le compte caché, la tâche cron ? Une seule oubliée et
  l'attaquant revient. « Nettoyé » n'est pas « éradiqué ».
- **On te dit « on a restauré, tout est réglé ».** Restauré depuis quelle sauvegarde ? Si elle est
  postérieure à la compromission, elle contient la backdoor. Il faut une image **antérieure et
  vérifiée**, et surveiller le retour.
- **On te dit « inutile de débrancher, on va juste éteindre la machine ».** Éteindre détruit la RAM
  (chapitre 23) — preuves et malware *fileless* perdus. On **isole du réseau** (débranche) sans
  éteindre, pour préserver l'état volatil.

> **Principe.** La réponse à incident est un affrontement direct avec tout ce que le grimoire
> offensif a bâti : la furtivité, la persistance multiple, la vitesse d'exfiltration. Le défenseur
> gagne par le **processus** — l'ordre juste (confiner avant d'éradiquer), l'exhaustivité (traquer
> **toutes** les backdoors), la préparation (playbooks, sauvegardes saines) — pas par la précipitation.
> Face à un attaquant méthodique, seule une défense méthodique tient. La panique est l'alliée de
> l'attaquant.

---

## À retenir

1. **PICERL** : Préparation, Identification, Containment, Eradication, Recovery, Lessons learned.
2. **Confiner AVANT d'éradiquer** : sinon l'attaquant redéploie et efface ses traces.
3. **Préparation** = la seule phase d'avant : playbooks, sauvegardes testées, journalisation.
4. **Éradication exhaustive** : retirer **toutes** les persistances (chapitres 02-04), pas juste le
   malware visible.
5. **Recovery** depuis une sauvegarde **antérieure et saine**, puis surveillance rapprochée.
6. **Playbooks + SOAR** : la vitesse est décisive (les rançongiciels frappent en minutes).
7. **Isoler du réseau sans éteindre** : préserver la RAM (preuves, *fileless*).

---

## Voir aussi

- [[22-defense-soc]] — l'identification (triage) qui déclenche l'IR
- [[23-defense-forensique]] — l'enquête qui accompagne la réponse
- [[02-linux-utilisateurs-processus]], [[04-windows-fondamentaux]] — les persistances à éradiquer
- [[25-logs-et-siem]] — la journalisation qui rend l'IR possible
- [[30-principes-securite]] — la préparation, la résilience
- Fiche salle : [[../salles/incident-response-fundamentals]]
