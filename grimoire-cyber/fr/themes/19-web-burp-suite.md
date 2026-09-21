---
titre: "Web — Burp Suite"
theme: "Web & offensif"
niveau: "Intermédiaire"
langue: fr
salles_liees:
  - "Burp Suite: The Basics"
tags: [web, burp, proxy, intercept, repeater, intruder, decoder, scope]
maj: 2026-09-20
---

# Web — Burp Suite

> **En une phrase.** Burp Suite est l'**établi** du hacker web : un proxy qui se place entre ton
> navigateur et le serveur, te laissant **voir, arrêter, modifier et rejouer** chaque requête.
> C'est l'outil qui matérialise tout le chapitre 16 : puisque la sécurité côté client est une
> illusion, Burp te donne le pouvoir de parler au serveur **directement**, en forgeant la
> requête que tu veux.

**Analogie directrice.** Sans Burp, ton navigateur envoie les requêtes trop vite pour que tu les
touches. Burp est un **poste de contrôle sur la route** entre le navigateur et le serveur :
chaque véhicule (requête) s'arrête, tu l'inspectes, tu changes son chargement, tu le laisses
repartir — ou tu en renvoies dix copies modifiées. Tu passes de spectateur à **maître du
trafic**.

---

## 1. Le principe : un proxy d'interception

Burp se configure comme **proxy** : le navigateur envoie tout son trafic à Burp (par défaut
`127.0.0.1:8080`), qui le transmet au serveur — après t'avoir laissé l'examiner. Pour le HTTPS,
Burp installe son propre **certificat** (chapitre 07) afin de déchiffrer et rechiffrer le trafic
au passage (un MITM que **tu** contrôles sur ton propre trafic).

> **Le déclic.** Une fois Burp en place, il n'y a plus de « champ qui n'accepte que des chiffres »,
> plus de « bouton désactivé », plus de « validation ». Tout cela vivait dans le navigateur ; Burp
> intercepte la requête **après** le navigateur et **avant** le serveur. Tu envoies ce que tu
> veux. C'est la traduction pratique du principe : le serveur ne reçoit jamais « le formulaire »,
> il reçoit **des octets que tu contrôles**.

---

## 2. Les modules essentiels

| Module | Rôle | Usage typique |
|---|---|---|
| **Proxy** | Intercepter et modifier les requêtes à la volée | Voir/altérer ce que le navigateur envoie |
| **Repeater** | Rejouer et modifier **une** requête, encore et encore | Tester une injection manuellement |
| **Intruder** | **Automatiser** l'envoi de nombreuses requêtes variées | Force brute, fuzzing de paramètres |
| **Decoder** | Encoder/décoder (Base64, URL, hexa…) | Traiter les données encodées |
| **Comparer** | Comparer deux réponses octet par octet | Injection aveugle (repérer la différence) |
| **Target / Site map** | Cartographier l'application | Vue d'ensemble, définir le périmètre (scope) |

---

## 3. Le Proxy — intercepter

Le module **Proxy** est le cœur. Avec « Intercept » activé, chaque requête **s'arrête** avant
d'atteindre le serveur : tu la lis, tu la modifies, tu la transmets (*Forward*) ou tu la jettes
(*Drop*).

```
Navigateur → [Burp Proxy : STOP, tu modifies] → Serveur
```

> **Penser comme un agent — le moment de la modification.** C'est ici qu'on contourne la
> validation client (chapitre 17). Le formulaire n'accepte que des chiffres ? On tape « 123 »,
> Burp intercepte, on remplace par `' OR '1'='1' -- `, on transmet. La validation JavaScript a
> déjà eu lieu **avant** Burp ; elle ne protège rien. On envoie au serveur ce que le formulaire
> lui interdisait.

---

## 4. Repeater — l'atelier de l'injection manuelle

**Repeater** est là où l'on affine une attaque. On y envoie une requête (clic droit → *Send to
Repeater*), puis on la **modifie et renvoie à volonté**, en observant chaque réponse.

> **Penser comme un agent — le cycle de l'exploitation.** Repeater est l'établi de l'injection
> SQL (chapitre 18) et de toute manipulation : envoie `?id=1`, observe ; envoie `?id=1'`, observe
> l'erreur ; envoie `?id=1 UNION SELECT ...`, lis les données. Chaque itération affine la charge
> sans toucher au navigateur. C'est le laboratoire où l'on transforme une intuition (« ce
> paramètre est peut-être injectable ») en exploitation confirmée.

---

## 5. Intruder — l'automatisation

**Intruder** envoie **de nombreuses** requêtes en faisant varier une ou plusieurs positions —
pour la force brute, le fuzzing, l'énumération. On marque les positions à faire varier (`§`), on
charge une liste (*payloads*), Burp envoie tout et tabule les réponses.

Types d'attaque : **Sniper** (une position, une liste), **Cluster bomb** (plusieurs positions,
toutes les combinaisons), etc.

> **Penser comme un agent — repérer le succès dans le bruit.** En force brute d'un formulaire de
> connexion, toutes les réponses se ressemblent, sauf **une** : celle du bon mot de passe (taille
> différente, code 302 au lieu de 200, message distinct). Intruder tabule **la longueur et le code
> de statut** de chaque réponse ; on trie sur cette colonne et l'anomalie saute aux yeux. C'est le
> même principe que le `sort | uniq -c` du chapitre 01 : faire ressortir ce qui diffère.
> (La version Community de Burp bride la vitesse d'Intruder — pour du volume, `ffuf`/`wfuzz`,
> chapitre 20.)

---

## 6. Scope, Decoder, Comparer

- **Scope (périmètre).** On définit **ce qu'on a le droit de tester** (le domaine cible) pour ne
  pas envoyer de requêtes hors mandat — enjeu **légal et éthique** autant que pratique. Burp peut
  se limiter au périmètre défini.
- **Decoder.** Encode/décode à la volée : Base64, URL-encoding, hexa (chapitre 12). Indispensable
  pour préparer une charge ou lire une donnée encodée.
- **Comparer.** Met deux réponses côte à côte et surligne les différences — l'arme de l'injection
  aveugle (chapitre 18) : repérer la micro-variation entre une réponse « vrai » et « faux ».

---

## 7. Désobéir

- **On te dit « ce formulaire valide les données ».** Il les valide **avant** Burp. Tu tapes du
  valide, Burp intercepte, tu remplaces par ta charge. Le serveur reçoit l'invalide.
- **On te dit « cette requête n'est envoyée qu'une fois ».** Repeater la rejoue mille fois, chaque
  fois différente. Rien ne t'oblige à suivre le scénario prévu par l'interface.
- **On te dit « ce paramètre est caché/en lecture seule ».** Dans la requête interceptée, tout est
  éditable : les champs `hidden`, les cookies, les en-têtes, la méthode. Le « caché » n'existe que
  dans le rendu du navigateur, pas dans les octets.
- **On te dit « le HTTPS empêche de voir la requête ».** Le certificat de Burp déchiffre **ton
  propre** trafic (chapitre 07). Le chiffrement protège contre un tiers, pas contre toi sur ta
  machine.

> **Principe.** Burp Suite est l'incarnation logicielle de tout le web offensif : il supprime
> l'illusion que l'interface impose des règles. Entre le navigateur (que le développeur a décoré)
> et le serveur (qui prend les décisions), Burp installe **ta** volonté. Toute défense qui reposait
> sur « l'utilisateur passera par notre formulaire » s'effondre le jour où l'agent branche un
> proxy. La vraie question n'est jamais « qu'autorise l'interface ? » mais « qu'accepte le
> serveur ? » — et Burp est l'outil pour le lui demander directement.

---

## À retenir

1. **Burp est un proxy** entre navigateur et serveur : voir, arrêter, modifier, rejouer.
2. **Proxy/Intercept** : contourner toute validation côté client (elle a lieu avant Burp).
3. **Repeater** : l'atelier de l'injection manuelle (affiner une charge, itérer).
4. **Intruder** : automatiser (force brute, fuzzing) ; repérer le succès par taille/code de statut.
5. **Decoder** (Base64/URL/hexa) et **Comparer** (injection aveugle) complètent la panoplie.
6. **Scope** : rester dans le périmètre autorisé (légal et éthique).
7. Le HTTPS ne te cache pas ta propre requête (certificat Burp).

---

## Voir aussi

- [[16-web-fondamentaux]] — requêtes, en-têtes, cookies (ce que Burp manipule)
- [[17-web-javascript]] — la validation client que Burp contourne
- [[18-web-sql-injection]] — l'injection qu'on affine dans Repeater
- [[20-web-enumeration]] — ffuf/Gobuster pour le fuzzing à haut volume
- [[07-reseau-protocoles-securises]] — le certificat TLS que Burp utilise
- Fiche salle : [[../salles/burp-suite-the-basics]]
