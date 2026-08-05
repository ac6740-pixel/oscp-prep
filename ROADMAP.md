# Roadmap Cybersécurité - Abdoulaye

> Plan d'apprentissage vers la **sécurité des systèmes d'IA**. Document stable : c'est la destination.
> Le suivi au jour le jour est dans SUIVI.md.
> **Dernière révision majeure : 26 juillet 2026.** Voir "Historique des décisions" en bas pour comprendre ce qui a changé et pourquoi.

---

## Le cap

- **Objectif final :** la **sécurité applicative (AppSec)** des applications web, des API et des **intégrations d'IA** (LLM, agents). C'est le profil que le marché appelle AppSec Cloud/IA : sécuriser les applications modernes, avec une spécialité sur celles qui embarquent de l'IA
- **Culture transverse :** garder une base **défensive et cloud** (comprendre comment une entreprise se protège vraiment), en plus de l'axe offensif/AppSec. Gratuit, déjà amorcé via Cyber Security 101 et le module cloud
- **Passerelle possible :** sécurité fintech et mobile money, marché UEMOA. Décision au mois 18, pas avant
- **Démarrage :** fin juin 2026 / **Niveau de départ :** quelques notions, rien de solide
- **Première certification payante :** CPTS (HackTheBox), visée décembre 2027 à février 2028
- **OSCP :** reporté, à faire financer par un employeur. Ce n'est pas un abandon, c'est un report
- **Rythme :** 11 à 12h / semaine
- **Budget total sur 24 mois :** environ 450 000 FCFA, dont 0 la première année au-delà de l'abonnement TryHackMe

---

## Le principe directeur : rendre les 18 premiers mois non perdables

C'est la règle qui gouverne tout ce document.

Les fondations (Linux, réseau, Windows, Active Directory, web, API, Python) sont **identiques quel que soit le métier final** : sécurité IA, fintech, cloud, défense, audit. Elles ne se périment pas. Tant que je construis ce socle, je ne fais aucun pari et je ne peux rien perdre.

Ce qui se périme et ce qui coûte cher, c'est la spécialisation et les certifications. Donc :

1. **Je repousse les paris le plus tard possible** (décision de spécialité au mois 18)
2. **Je repousse les dépenses le plus tard possible** (premier achat significatif au mois 14)
3. **Je teste le marché tôt** (production publique dès le mois 9, pas au mois 20)
4. **J'ai défini à l'avance ce qui me dira d'ajuster** (voir "Points de contrôle")

---

## L'engagement de rythme

Semaine type, à adapter mais le volume tient :

- 4 soirs de semaine x ~1h15 = ~5h (théorie, petites rooms, lecture)
- Samedi ~4h + Dimanche ~3h = ~7h (machines, gros morceaux, pratique longue)
- **Total : ~12h**

Règle d'or : **la régularité bat l'intensité.** Une semaine ratée se rattrape, un mois raté casse le plan.

### Les semaines de repos sont obligatoires

**Une semaine à zéro heure toutes les 8 semaines, planifiée à l'avance.** Pas une semaine de rattrapage, une semaine d'arrêt complet.

Ce n'est pas du confort. Le risque numéro un de ce plan n'est ni l'IA, ni le mauvais choix de spécialité, ni le prix des certifications. C'est l'épuisement, parce que ce rythme s'ajoute au travail et au trading. Ceux qui tiennent trois ans planifient leurs arrêts. Ceux qui tiennent huit mois ne le font pas.

Semaines de repos prévues : mi-septembre 2026, mi-novembre 2026, mi-janvier 2027, mi-mars 2027, puis toutes les 8 semaines.

---

## Les 5 étapes

### Étape 1 : Terminer les fondations
**Mois 1 à 3 | juillet à septembre 2026 | ~120h | Coût : abonnement TryHackMe**

- Finir le path **Cyber Security 101** (TryHackMe) : Networking, Cryptography, Web, Solutions de sécurité
- Passer l'examen **SEC1**
- **Démarrer Python : 1h par semaine, prise sur les 12h.** Non négociable, c'est le plus gros trou du profil et c'est gratuit. Objectif fin d'étape : écrire un script de 30 lignes qui lit un fichier et en extrait ce qu'on cherche
- Continuer à nourrir GRIMOIRE.md à chaque commande et concept nouveau

**Sortie d'étape :** SEC1 obtenu, Python démarré.

---

### Étape 2 : Offensif débutant
**Mois 4 à 6 | octobre à décembre 2026 | ~150h | Coût : abonnement TryHackMe**

- Path **Jr Penetration Tester** (TryHackMe) : méthodologie complète, énumération, exploitation, post-exploitation
- Python continue, 1h par semaine, sans exception
- Mettre en place un système de prise de notes propre (Obsidian). Le rapport de pentest se prépare des mois à l'avance

**Sortie d'étape :** méthodologie offensive acquise, premières machines résolues seul.
**→ POINT DE CONTRÔLE 1 (décembre 2026)**

---

### Étape 3 : Web, API et sortie du silence
**Mois 7 à 12 | janvier à juin 2027 | ~310h | Coût : abonnement TryHackMe**

C'est l'étape charnière. Le web et les API, c'est là que vivent les applications d'IA et les applications financières. Les deux destinations passent par là.

- **PortSwigger Web Security Academy** (gratuit, référence mondiale). Objectif : les labos d'injection, d'authentification, d'API
- **Burp Suite** version Community
- **OWASP Top 10** maîtrisé
- **Production publique, à partir du mois 9 :** un écrit toutes les deux semaines, en anglais, sur GitHub. Machines retirées ou concepts uniquement. **Jamais de contenu actif TryHackMe ou HackTheBox, c'est interdit par les plateformes et ça fait bannir des comptes**
- **Ouvrir un compte bug bounty** (YesWeHack ou Intigriti, plus accessibles pour débuter). Objectif : un premier rapport soumis, même refusé. Pas l'argent, la preuve
- Parler à au moins une personne du métier (LinkedIn, Discord, communauté locale)

**Sortie d'étape :** profil public existant, premier contact avec la réalité du marché.
**→ POINT DE CONTRÔLE 2 (juin 2027)**

---

### Étape 4 : Spécialisation IA et préparation CPTS
**Mois 13 à 18 | juillet à décembre 2027 | ~310h | Coût : ~295 000 FCFA (achat CPTS)**

- **Achat HackTheBox Academy + voucher CPTS** (~490 $, soit ~295 000 FCFA, 1 an d'accès + 2 tentatives d'examen). C'est la première dépense significative du parcours
- Travail du path CPTS en parallèle du reste
- **Sécurité de l'IA, tout est gratuit :**
  - **OWASP LLM Top 10** (les 10 risques majeurs des applications à base de LLM)
  - **MITRE ATLAS** (la matrice des attaques contre les systèmes d'IA)
  - Labos pratiques d'injection de prompt et de jailbreak
  - Comprendre concrètement : injection de prompt, empoisonnement de données, extraction de modèle, abus d'agents connectés à des outils
- **Cloud :** AWS ou Azure Security Fundamentals. Toutes les plateformes d'IA et toutes les fintechs sont dans le cloud
- Les écrits publics continuent, orientés IA à partir d'ici

**Sortie d'étape :** compétence IA démontrable et publique, prêt pour l'examen CPTS.
**→ POINT DE CONTRÔLE 3 (décembre 2027) = DÉCISION DE SPÉCIALITÉ**

---

### Étape 5 : Certification et entrée sur le marché
**Mois 19 à 24 | janvier à juin 2028 | ~310h**

- **Passer le CPTS**
- Candidatures actives : marché local UEMOA et remote international en parallèle
- Premières missions payées, même petites, même mal payées. L'expérience facturable prime sur le montant
- Autorisation écrite systématique avant tout test sur un système qui n'est pas à moi. Sans exception, jamais
- Le bug bounty continue en arrière-plan

**Sortie d'étape :** CPTS obtenu, premier revenu lié à la sécurité.

---

## Points de contrôle

Définis à froid, aujourd'hui, pour ne pas avoir à juger dans l'émotion plus tard. À relire à chaque date.

### Contrôle 1 : décembre 2026 (mois 6)

**Signaux attendus**
- Cyber Security 101 terminé et SEC1 obtenu
- Je sais écrire un script Python de 30 lignes sans aide
- Rythme moyen tenu au-dessus de 9h/semaine sur les 6 mois

**Si absents :** le problème est le rythme ou la méthode, pas le marché. Je corrige le rythme, je ne change pas de cap. Aucune conclusion sur la viabilité du projet à ce stade.

### Contrôle 2 : juin 2027 (mois 12)

**Signaux attendus**
- Au moins 10 écrits publics en anglais
- Au moins 1 rapport bug bounty soumis, accepté ou refusé peu importe
- Au moins 1 conversation réelle avec quelqu'un du métier
- Web et API maîtrisés au niveau PortSwigger

**Si absents :** je ne suis pas visible. J'arrête d'apprendre pendant 2 mois et je ne fais que produire. C'est un problème d'exposition, pas de compétence.

### Contrôle 3 : décembre 2027 (mois 18) - LE CONTRÔLE DÉCISIF

**Signaux attendus**
- Au moins une réponse positive à une candidature, ou une mission payée même à 50 000 FCFA
- Compétence IA démontrable publiquement

**Décision à prendre ici :** sécurité IA en remote, ou sécurité fintech sur le marché local, ou les deux combinées.

**Critère d'arrêt, écrit à l'avance :** si après **20 candidatures sérieuses** je n'ai obtenu **aucune réponse, aucun entretien, aucune mission**, c'est le signal qu'il faut changer de stratégie. Pas d'abandon aveugle, mais réorientation vers la sécurité défensive, le cloud ou l'administration système, où les fondations acquises se réutilisent intégralement.

**Dans ce cas j'aurai perdu 18 mois, pas 3 ans, et le socle reste valable.** C'est exactement pour ça que ce critère est écrit aujourd'hui.

---

## Le budget, en clair

| Quand | Quoi | Coût |
|---|---|---|
| Mois 1 à 13 | Abonnement TryHackMe (~8 400 FCFA/mois) | ~110 000 FCFA |
| Mois 14 | HackTheBox Academy + voucher CPTS | ~295 000 FCFA |
| Continu | PortSwigger, OWASP, MITRE ATLAS, Python, bug bounty | **0 FCFA** |
| Reporté | OSCP (~1 050 000 FCFA) | **0 FCFA**, à faire financer par un employeur |
| | **Total 24 mois** | **~450 000 FCFA** |

Prix vérifiés le 26 juillet 2026, à revérifier avant tout achat. Taux retenu : environ 600 FCFA pour 1 dollar.

### Financer ce budget

Par ordre de réalisme, et sans illusion :

1. **Prestation informatique locale** (sites web, dépannage, serveurs). Compétences déjà présentes via le VPS Contabo et Windows Server. Ce n'est pas de la sécurité, mais ça paie le CPTS en quelques mois
2. **Petits audits de sécurité locaux** à partir du mois 18, avec autorisation écrite systématique
3. **Contenu cyber en français**, où il existe un vrai manque. Lent à rapporter, mais construit la visibilité en même temps

**Le bug bounty n'est pas un plan de revenu.** Mois 1 : zéro. Mois 2 et 3 : entre zéro et 150 dollars. Ceux qui promettent mieux à un débutant vendent des formations. On le fait pour la preuve de compétence, pas pour l'argent.

---

## Ce que je ne fais PAS, et pourquoi

Écrit ici pour ne pas y revenir tous les trois mois.

| Écarté | Raison |
|---|---|
| **OSCP maintenant** | ~1 050 000 FCFA. Ce n'est pas la porte d'entrée de la sécurité IA, et un employeur le finance très souvent. Reporté, pas annulé |
| **eJPT** | ~150 000 FCFA pour un niveau que le path Jr Penetration Tester couvre gratuitement. Étape intermédiaire peu rentable |
| **PNPT** | Bon produit, mais le CPTS donne 1 an de formation HackTheBox incluse pour un prix équivalent. Meilleur rapport |
| **Viser un poste de recherche chez Anthropic ou OpenAI à 3 ans** | Équipes très réduites, recrutement quasi exclusivement senior. Ça reste une direction, pas un objectif daté |
| **Viser "pentester junior générique"** | C'est la case qui rétrécit sous l'effet de l'automatisation. La spécialisation est la protection |
| **Publier des writeups de contenu actif THM ou HTB** | Interdit par les plateformes, risque de bannissement de compte |

---

## Principes de travail (non négociables)

1. **Heures de pratique, clavier en main.** Les vidéos passives ne comptent pas comme du vrai travail
2. **Ne pas copier les write-ups à l'aveugle.** Bloquer, chercher, et seulement ensuite regarder la solution
3. **Refaire les machines** sans aide quelques semaines plus tard. Si je ne sais pas la refaire, je ne l'ai pas apprise
4. **Ratio théorie/pratique :** environ 50/50 en Étapes 1-2, puis 80% de pratique minimum dès l'Étape 3
5. **L'IA est un outil de travail, pas seulement un prof.** Après avoir résolu un exercice seul, demander "quelle autre approche existait ?". Et toujours vérifier ce que l'IA répond : la compétence qui vaut cher, c'est de détecter quand elle se trompe
6. **Légalité absolue.** Aucun test sur un système sans autorisation écrite. Ce métier se perd en une seule faute

---

## Historique des décisions

### 5 août 2026 : clarification du positionnement (AppSec) et confirmation du cap

**Contexte :** confronté à une analyse externe "cash" du marché (pentest junior saturé, SOC = réservoir d'emplois, GRC lucratif, AppSec Cloud/IA comme "sweet spot"). Moment de doute et de peur de me tromper de voie.

**Conclusion : aucun changement de cap.** L'analyse externe recommandait exactement le positionnement déjà acté le 26 juillet : ne pas viser le pentest généraliste, se spécialiser en sécurité applicative (Web/API/IA), s'appuyer sur des fondamentaux défensifs et cloud. Deux analyses indépendantes qui convergent, c'est une **confirmation, pas une alarme**.

**Vérités crues actées, pour ne plus douter :**
- Le vrai obstacle n'est pas la branche choisie, c'est le **profil de départ** : autodidacte, débutant, au Mali, visant du remote international, sans réseau ni diplôme, par-dessus la pharmacie et le trading. Aucune branche ne fait disparaître ça.
- GRC et SOC ne sont **pas plus accessibles** pour ce profil : le GRC exige expérience, certifs chères et réseau ; le SOC L1 remote international est compétitif et menacé par l'automatisation (déjà écarté le 26 juillet).
- L'AppSec IA est un profil quasi **senior** : c'est la destination à 2-3 ans, atteinte en passant par les fondamentaux (Web, API, Python) déjà au programme, pas un point de départ.

**Ce qui décide vraiment, plus que la branche :** la régularité, la production publique (portfolio GitHub, écrits, bug bounty), la preuve de compétence, le réseau. Tout est déjà dans cette roadmap.

**Précisions actées :**
- Positionnement nommé explicitement : **AppSec (sécurité applicative) Web/API, spécialisée IA.**
- Ordre non négociable : **Web/API d'abord, IA ensuite.** Une application d'IA est une application web/API avec un LLM derrière ; les failles d'IA s'empilent sur les failles web classiques.
- Ajout transverse : une **culture défensive et cloud**.

**Règle de conduite :** arrêter le "shopping d'avis". Un avis franc n'est pas forcément plus juste. Le plan est solide et plus lucide que celui de la plupart des débutants. Le travail n'est pas de le réinventer à chaque doute, mais de le **TENIR**.

### 26 juillet 2026 : révision majeure du cap

**Ce qui change :** l'objectif final passe de "OSCP en 12 mois, spécialité red team générique" à "sécurité des applications d'IA, avec passerelle fintech, décision au mois 18". La durée passe de 12 à 24 mois. La première certification payante passe de l'OSCP au CPTS.

**Pourquoi :**

1. **L'objectif final réel a été formulé clairement :** la sécurité de l'IA. L'OSCP est une certification de pentest réseau et Active Directory, elle n'est pas la porte d'entrée de ce domaine
2. **Le coût était intenable :** OSCP à ~1 050 000 FCFA, et ~1 650 000 FCFA avec la formule à deux tentatives. Le CPTS offre un niveau technique comparable pour ~295 000 FCFA, formation incluse
3. **Presque tout ce qui compte pour la sécurité IA est gratuit :** Python, PortSwigger, OWASP LLM Top 10, MITRE ATLAS, labos d'injection de prompt. La seule ligne à un million était celle qui ne servait pas directement l'objectif
4. **Le plan précédent n'avait aucun retour du marché avant le mois 20.** C'était le vrai risque, plus que le choix de spécialité. D'où les trois points de contrôle et la production publique dès le mois 9
5. **Le poste d'entrée classique en sécurité se referme** sous l'effet de l'automatisation (analyste SOC niveau 1, scan de vulnérabilités, tri d'alertes). La protection n'est pas de travailler plus, c'est de ne pas être interchangeable

**Ce qui ne change pas :** les fondations. Cyber Security 101, Jr Penetration Tester, TryHackMe, le grimoire, le rythme de 11-12h. Rien de ce qui a été fait depuis fin juin n'est perdu, et rien de ce qui vient dans les 12 prochains mois n'est spécifique à un métier plutôt qu'un autre.

### fin juin 2026 : engagement initial
OSCP en 12 mois, rythme 11-12h/semaine, roadmap en 4 phases, système de synchronisation GitHub privé sur 2 machines.

---

## Cohérence avec mon contexte

Objectif CONTEXT.md "avancer sérieusement la formation cybersécurité" : ce plan le transforme en engagement daté sur 24 mois, avec une destination précise (sécurité des applications d'IA), un budget maîtrisé (~450 000 FCFA), et trois points de contrôle écrits à l'avance qui disent quand ajuster plutôt que quand abandonner.
