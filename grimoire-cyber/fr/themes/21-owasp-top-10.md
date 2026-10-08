---
titre: "Web — OWASP Top 10"
theme: "Web & offensif"
niveau: "Intermédiaire"
langue: fr
salles_liees:
  - "OWASP Top 10 2025: IAAA Failures"
  - "OWASP Top 10 2025: Application Design Flaws"
  - "OWASP Top 10 2025: Insecure Data Handling"
tags: [web, owasp, injection, ssrf, controle-acces, misconfiguration, iaaa]
maj: 2026-09-20
---

# Web — OWASP Top 10

> **En une phrase.** L'**OWASP Top 10** est la liste de référence des dix catégories de failles
> web les plus critiques, établie par la communauté à partir de données réelles. Ce n'est pas une
> liste d'exploits, mais une **carte des faiblesses** : là où l'agent cherche, et là où le
> défenseur doit se protéger en priorité. C'est le fil conducteur qui relie tout le thème web.

**Analogie directrice.** L'OWASP Top 10 est le **rapport annuel des dix causes de cambriolage les
plus fréquentes** : porte non verrouillée, fenêtre laissée ouverte, clé sous le paillasson… Il ne
dit pas comment cambrioler une maison précise, mais où regarder en premier — parce que ces dix
faiblesses reviennent partout. L'agent le connaît par cœur ; le défenseur en fait sa checklist.

---

## 1. Qu'est-ce que l'OWASP Top 10

L'**OWASP** (*Open Worldwide Application Security Project*) est une organisation à but non lucratif
qui publie, tous les quelques années, le **Top 10** des risques de sécurité des applications web.
Chaque catégorie regroupe une famille de failles, classée par prévalence et impact réels.

> **Pourquoi il structure tout le thème web.** Les chapitres 16 à 20 étaient les **outils et
> mécanismes** ; l'OWASP Top 10 est la **grille de lecture** qui les organise. L'injection SQL
> (chapitre 18), le XSS (chapitre 17), la SSRF vers les métadonnées cloud (chapitre 11) : chacun
> est une entrée du Top 10. Le connaître, c'est disposer d'une **méthode d'audit** systématique
> plutôt que de chercher au hasard.

---

## 2. Les dix catégories

Voici les grandes catégories (l'intitulé et l'ordre exacts évoluent d'une édition à l'autre ; les
idées, elles, restent stables).

> ⚠️ **Deux éditions coexistent.** Le tableau ci-dessous suit l'**édition 2021**, encore très citée.
> Le parcours Cyber Security 101 et ses questions utilisent l'**édition 2025** : voir la section
> **2 bis** juste après, avec la correspondance complète. Dans la suite du chapitre, les numéros
> (A03 Injection, A05 Mauvaise configuration, A10 SSRF…) sont ceux de 2021.

**Édition 2021 :**

| # | Catégorie | En une phrase | Vu au chapitre |
|---|---|---|---|
| **A01** | **Contrôle d'accès défaillant** | On accède à ce qui devrait être interdit | 16 (IDOR) |
| **A02** | **Défaillances cryptographiques** | Données sensibles mal (ou pas) chiffrées | 12-14 |
| **A03** | **Injection** | L'entrée est interprétée comme du code (SQLi, XSS, commandes) | 17, 18 |
| **A04** | **Conception non sécurisée** | La faille est dans la logique, pas le code | — |
| **A05** | **Mauvaise configuration** | Réglages par défaut, verbosité, services exposés | 04, 11 |
| **A06** | **Composants vulnérables / chaîne d'appro.** | Une bibliothèque tierce obsolète ou piégée | 09 (versions) |
| **A07** | **Défaillances d'authentification** | Mots de passe faibles, sessions mal gérées | 15, 16 |
| **A08** | **Défauts d'intégrité des données/logiciels** | Mises à jour ou données non vérifiées | 13 (signatures) |
| **A09** | **Défaillances de journalisation et d'alerte** | On n'enregistre rien, on ne détecte rien | 02, 25 |
| **A10** | **SSRF** | On force le serveur à requêter à notre place | 11 |

---

## 2 bis. L'édition 2025 — celle du cours (et des questions THM)

| # 2025 | Catégorie (FR) | Intitulé officiel | Était en 2021 |
|---|---|---|---|
| **A01** | Contrôle d'accès défaillant | *Broken Access Control* | A01 (+ absorbe la **SSRF**, ex-A10) |
| **A02** | Mauvaise configuration de sécurité | *Security Misconfiguration* | A05 ↑ |
| **A03** | Défaillances de la **chaîne d'approvisionnement logicielle** | *Software Supply Chain Failures* | élargit A06 (composants vulnérables) |
| **A04** | Défaillances cryptographiques | *Cryptographic Failures* | A02 ↓ |
| **A05** | Injection | *Injection* | A03 ↓ |
| **A06** | Conception non sécurisée | *Insecure Design* | A04 ↓ |
| **A07** | Défaillances d'authentification | *Authentication Failures* | A07 = |
| **A08** | Défauts d'intégrité des logiciels ou des données | *Software or Data Integrity Failures* | A08 = |
| **A09** | Défaillances de journalisation et d'**alerte** | *Logging & Alerting Failures* | A09 (le mot *alerting* remplace *monitoring*) |
| **A10** | Mauvaise gestion des conditions exceptionnelles | *Mishandling of Exceptional Conditions* | **nouvelle** catégorie |

**Ce qui change vraiment en 2025 :**

- **La chaîne d'approvisionnement (A03) monte très haut.** Ce n'est plus seulement « une bibliothèque
  obsolète » : c'est toute la chaîne qui produit le logiciel — dépendances, dépôts de paquets,
  outils de build, pipelines CI/CD, mises à jour. Un paquet compromis en amont contamine tous ceux qui
  l'utilisent en aval (Log4Shell, chapitre 31, en est l'illustration du côté « composant » ; les
  attaques par paquet piégé ou par mise à jour détournée en sont l'illustration du côté « chaîne »).
  Défenses : inventaire des dépendances (**SBOM**), épinglage des versions, vérification des
  signatures, revue des dépendances ajoutées.
- **La mauvaise configuration (A02) remonte** : identifiants par défaut, pages de debug, en-têtes
  de sécurité absents, stockage cloud public (chapitre 11).
- **La SSRF disparaît comme catégorie** et rejoint le contrôle d'accès (A01) : forcer le serveur à
  requêter pour soi, c'est accéder à ce qui devrait être interdit.
- **A10 est nouvelle** : une application qui gère mal ses erreurs (message d'erreur trop bavard,
  exception non rattrapée qui laisse un état incohérent, système qui « échoue ouvert ») offre une
  porte. C'est le *fail secure* du chapitre 30 et la « préparation aux erreurs » de l'ISO/IEC 19249.

**Les trois salles du cours regroupent les catégories ainsi :**

| Salle | Catégories 2025 couvertes |
|---|---|
| *IAAA Failures* | A01 contrôle d'accès, A07 authentification, A09 journalisation et alerte |
| *Application Design Flaws* | A02 configuration, A03 chaîne d'approvisionnement, A04 cryptographie, A06 conception |
| *Insecure Data Handling* | A04 cryptographie, A05 injection, A08 intégrité |

> **Piège de réponse THM.** Si on te demande « quelle catégorie OWASP » avec un numéro, vérifie
> l'édition : en 2021 l'injection est **A03**, en 2025 c'est **A05**. Le parcours utilise 2025.

---

## 3. A01 — Contrôle d'accès défaillant (le n°1)

La faille la plus répandue : **accéder à des ressources ou actions qui devraient être interdites**.

- **IDOR** (*Insecure Direct Object Reference*) : `?id=42` → `?id=43` donne accès à la facture d'un
  autre utilisateur. Le serveur ne vérifie pas que **cet** utilisateur a le droit de voir **cet**
  objet.
- **Élévation** : un simple utilisateur accède à `/admin` faute de contrôle côté serveur.
- **Forçage de méthode/champ** : `role=user` modifié en `role=admin` (chapitre 16).

> **Penser comme un agent.** Le contrôle d'accès est souvent implémenté **côté interface** (on
> n'affiche pas le bouton, on ne montre pas le lien) mais **pas côté serveur**. On accède alors
> directement à l'URL ou à l'API : le serveur, faute de re-vérifier, sert la ressource. C'est le
> « désobéir » du chapitre 16 érigé en faille n°1 mondiale.

---

## 4. A03 — Injection, et le principe unificateur

L'injection (SQL au chapitre 18, XSS au chapitre 17, injection de commandes, LDAP…) partage **une
seule cause** : une entrée utilisateur est **interprétée comme du code** au lieu de rester une
donnée.

> **Le principe transversal.** Que ce soit `' OR '1'='1` dans une requête SQL, `<script>` dans une
> page, ou `; rm -rf /` dans un champ passé à un shell, c'est **toujours** la même faille : le
> mélange du code et des données. La parade est aussi toujours la même famille : **séparer les deux**
> (requêtes préparées, échappement de sortie, listes blanches). Comprendre l'injection une fois,
> c'est la reconnaître partout.

---

## 5. A05 — Mauvaise configuration, A06 — Composants vulnérables

Deux catégories qui punissent la négligence plutôt qu'un défaut de code :

- **A05 — Mauvaise configuration** : identifiants par défaut (`admin/admin`), pages de debug
  exposées, messages d'erreur verbeux (qui révèlent la stack, les versions), buckets publics
  (chapitre 11), en-têtes de sécurité manquants (chapitre 16), répertoires listables.
- **A06 — Composants vulnérables** : une bibliothèque tierce obsolète (un vieux jQuery, un
  framework non patché) porte des CVE connues. C'est ce que révèle la détection de version
  (chapitre 09) : `whatweb`, la version dans les en-têtes.

> **Penser comme un agent.** Ces deux catégories sont le terrain de chasse le plus rentable : pas
> besoin d'exploit sophistiqué, juste de repérer la case laissée sur « défaut » ou la version
> laissée « obsolète ». **Log4Shell** (chapitre 31) est l'archétype d'A06 : une bibliothèque de
> journalisation ubiquitaire, une faille, des millions de systèmes touchés d'un coup.

---

## 6. A10 — SSRF, et le lien cloud

La **SSRF** (*Server-Side Request Forgery*) : on force le serveur à effectuer une requête **de son
côté**, vers une adresse qu'on choisit.

```
?url=http://interne/admin           → atteindre un service interne
?url=http://169.254.169.254/...     → voler les identifiants cloud (chapitre 11 !)
?url=file:///etc/passwd             → lire un fichier local
```

> **Penser comme un agent.** La SSRF illustre le principe « désobéir » du chapitre 11 : un serveur
> qui fait confiance à une URL fournie par l'utilisateur devient un **proxy** vers tout ce qu'il
> peut atteindre — le réseau interne, les fichiers locaux, et surtout le **service de métadonnées
> cloud** (`169.254.169.254`) qui livre les clés IAM. Une SSRF sur une appli cloud = prise de
> contrôle des ressources. C'est pourquoi elle a rejoint le Top 10.

---

## 7. IAAA — le cadre de l'identité (A01 + A07 + A09)

La salle « IAAA Failures » regroupe les défaillances autour de l'**IAAA**, le cadre de gestion de
l'accès :

| Lettre | Concept | Question |
|---|---|---|
| **Identification** | Qui prétends-tu être ? | Le nom d'utilisateur |
| **Authentication** | Le prouves-tu ? | Le mot de passe, le 2FA |
| **Authorization** | Qu'as-tu le droit de faire ? | Les permissions |
| **Accounting** | Qu'as-tu fait ? | Les journaux (chapitre 25) |

> **Penser comme un agent.** Chaque maillon de l'IAAA est une famille de failles : identification
> énumérable (deviner les noms d'utilisateurs), authentification faible (mots de passe cassables,
> chapitre 15 ; absence de 2FA), autorisation défaillante (A01, IDOR), et *accounting* absent (A09 :
> si rien n'est journalisé, l'intrusion est invisible — le rêve de l'attaquant, chapitre 02). Une
> chaîne de sécurité qui n'est jamais plus solide que son maillon le plus faible.

---

## 8. Désobéir

- **On te dit « tu n'as accès qu'à tes propres données ».** Change l'identifiant dans l'URL
  (`?id=42`→`43`). Si le serveur ne re-vérifie pas la propriété (IDOR, A01), il te sert les données
  d'autrui. La restriction n'existait qu'à l'affichage.
- **On te dit « cette configuration est celle par défaut, donc standard ».** « Par défaut » = connu
  de tous, donc attaquable : `admin/admin`, pages de debug, clés d'exemple. Le standard non modifié
  est une faille documentée (A05).
- **On te dit « cette URL est traitée en interne par le serveur ».** Fournis-lui `169.254.169.254`
  ou `file:///etc/passwd` (SSRF, A10) : le serveur requête *pour toi* ce que tu ne peux pas
  atteindre. Sa confiance dans l'URL est la faille.
- **On te dit « on utilise une bibliothèque connue et éprouvée ».** Éprouvée hier ≠ à jour
  aujourd'hui. Une version obsolète porte des CVE publiques (A06) ; Log4Shell était « connu et
  éprouvé ».

> **Principe.** L'OWASP Top 10 n'est pas une liste de trucs, c'est la **preuve statistique** que les
> mêmes erreurs se répètent partout : faire confiance à l'entrée (injection), à l'interface (contrôle
> d'accès), à la config par défaut (misconfiguration), à une URL fournie (SSRF), à une dépendance
> obsolète (composants). Chaque catégorie est une variation d'un unique thème : **une confiance
> accordée sans vérification**. L'agent parcourt le Top 10 comme une checklist de confiances mal
> placées ; c'est la carte du trésor du web offensif, et la to-do list du défenseur.

---

## À retenir

1. **L'OWASP Top 10** est la carte de référence des failles web — la grille d'audit systématique.
2. **A01 Contrôle d'accès** (le n°1) : IDOR, accès direct à l'URL/API que l'interface cachait.
3. **A03 Injection** : entrée interprétée comme code (SQLi, XSS, commandes) — une cause, une parade.
4. **A05/A06** : config par défaut et composants obsolètes — le terrain de chasse le plus rentable.
5. **A10 SSRF** : forcer le serveur à requêter (`169.254.169.254` → clés cloud).
6. **IAAA** : identification, authentification, autorisation, *accounting* — chaque maillon faillible.
7. Chaque catégorie = **une confiance accordée sans vérification**.

---

## Voir aussi

- [[16-web-fondamentaux]] — IDOR, forçage de paramètres, en-têtes de sécurité
- [[17-web-javascript]] et [[18-web-sql-injection]] — les injections (A03)
- [[11-cloud-fondamentaux]] — SSRF vers les métadonnées (A10)
- [[09-reseau-nmap]] — détecter les composants vulnérables (A06)
- [[31-exploits-notables]] — Log4Shell, cas d'école d'A06
- [[25-logs-et-siem]] — la journalisation (A09, le *accounting* de l'IAAA)
- Fiches salles : [[../salles/owasp-top-10-iaaa]], [[../salles/owasp-top-10-design-flaws]], [[../salles/owasp-top-10-data-handling]]
