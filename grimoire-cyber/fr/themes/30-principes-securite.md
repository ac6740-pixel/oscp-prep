---
titre: "Principes de sécurité (CIA, AAA, défense en profondeur)"
theme: "Principes"
niveau: "Fondamental"
langue: fr
salles_liees:
  - "Security Principles"
  - "Careers in Cyber"
tags: [principes, cia, aaa, defense-en-profondeur, moindre-privilege, zero-trust, risque]
maj: 2026-09-20
---

# Principes de sécurité (CIA, AAA, défense en profondeur)

> **En une phrase.** Sous les outils et les techniques des vingt-neuf chapitres précédents vivent
> quelques **principes fondateurs** qui ne changent jamais : ce qu'on protège (la triade CIA),
> comment on contrôle l'accès (AAA), et comment on organise la défense (en profondeur, moindre
> privilège). Les outils datent ; les principes restent. Les maîtriser, c'est comprendre le
> *pourquoi* derrière tout le grimoire.

**Analogie directrice.** Les outils sont les armes ; les principes sont la **stratégie militaire**.
On peut connaître chaque arme sans savoir gagner une bataille. Les principes disent *ce qui compte*
(protéger la bonne chose), *où placer ses forces* (superposer les défenses), et *à qui donner les
clés* (le strict nécessaire). Un agent sans principes n'est qu'un technicien ; avec eux, il pense la
sécurité.

---

## 1. La triade CIA — ce qu'on protège

Toute la sécurité vise à préserver **trois propriétés** de l'information. C'est le socle absolu :

| Propriété | Définition | Attaque qui la viole | Défense |
|---|---|---|---|
| **Confidentialité** | Seuls les autorisés lisent | Vol de données, écoute (chapitre 06) | Chiffrement, contrôle d'accès |
| **Intégrité** | La donnée n'est pas altérée à l'insu de tous | Falsification, injection (chapitre 18) | Hachage, signatures (chapitres 13-14) |
| **Disponibilité** | La donnée est accessible quand il faut | Déni de service, rançongiciel | Redondance, sauvegardes |

> **Le déclic — chaque attaque vise une propriété.** Reprends tout le grimoire avec cette grille :
> l'écoute réseau (chapitre 08) attaque la **confidentialité** ; l'injection SQL (chapitre 18) qui
> modifie des données attaque l'**intégrité** ; un rançongiciel qui chiffre tout attaque la
> **disponibilité**. Le score CVSS (chapitre 27) mesure d'ailleurs l'impact sur ces trois axes.
> Savoir *quelle* propriété une menace vise, c'est savoir quelle défense opposer.

---

## 2. AAA / IAAA — contrôler l'accès

Le cadre de gestion de l'accès (déjà croisé au chapitre 21) :

| Lettre | Concept | Question | Chapitre |
|---|---|---|---|
| **Identification** | Qui prétends-tu être ? | Le nom d'utilisateur | 02, 16 |
| **Authentication** | Le prouves-tu ? | Mot de passe, 2FA, clé | 13, 15 |
| **Authorization** | Qu'as-tu le droit de faire ? | Les permissions | 01, 03 |
| **Accounting** | Qu'as-tu fait ? | Les journaux | 25 |

> **La chaîne de l'accès, aussi solide que son maillon faible.** Chaque lettre est une famille de
> failles : identification énumérable (deviner les comptes), authentification faible (chapitre 15),
> autorisation défaillante (l'IDOR du chapitre 16), *accounting* absent (pas de logs = intrusion
> invisible, chapitre 02). Une authentification en béton ne sert à rien si l'autorisation laisse
> passer, ni si rien n'est journalisé. La sécurité de l'accès est celle de son maillon le plus
> faible — le thème récurrent de tout le grimoire.

---

## 3. La défense en profondeur — superposer les couches

**Principe :** ne jamais dépendre d'**une seule** ligne de défense. On empile des contrôles
indépendants, de sorte que la défaillance de l'un ne compromette pas l'ensemble.

**Analogie du château fort.** On ne défend pas un château avec un seul mur : douves, pont-levis,
remparts, herse, donjon, garde. Franchir l'un ne donne pas la place. En cybersécurité : pare-feu
**et** IDS **et** EDR **et** authentification forte **et** segmentation **et** sauvegardes.

> **Penser comme un agent — pourquoi l'attaquant adore la couche unique.** Tout le grimoire offensif
> exploite les défenses **uniques** : le pare-feu périmétrique qu'on contourne par un reverse shell
> sortant (chapitre 10), l'antivirus à signatures qu'on évite par obfuscation (chapitre 28), le mot
> de passe fort qu'on contourne par Pass-the-Hash (chapitre 04). Chaque fois, **une** défense
> supposée suffisante tombe. La défense en profondeur admet que **chaque** couche peut céder — et
> fait en sorte que ça ne suffise pas. C'est l'antidote structurel à tout le grimoire.

---

## 4. Le moindre privilège — n'accorder que le nécessaire

**Principe :** chaque utilisateur, processus ou service ne reçoit que les droits **strictement
nécessaires** à sa fonction — ni plus.

> **Penser comme un agent — le moindre privilège brise les chaînes d'attaque.** Presque toute
> l'escalade du grimoire vient de sa **violation** : le service web qui tourne en root (chapitre 03),
> le collègue ajouté au groupe `docker` (chapitre 03), la politique cloud en `Action: *` (chapitre
> 11), le `sudo` trop permissif. Chaque privilège excédentaire est un barreau que l'attaquant escalade.
> Appliquer le moindre privilège, c'est retirer ces barreaux : même compromis, un compte limité ne
> mène nulle part. C'est la contre-mesure la plus rentable qui soit.

---

## 5. Les autres principes structurants

| Principe | En une phrase |
|---|---|
| **Zero Trust** | « Ne jamais faire confiance, toujours vérifier » — même à l'intérieur du réseau |
| **Security by Design** | Intégrer la sécurité dès la conception, pas en rustine finale |
| **Fail secure** | En cas de panne, se verrouiller (refuser) plutôt que s'ouvrir |
| **Séparation des tâches** | Aucune personne seule ne contrôle un processus critique de bout en bout |
| **Surface d'attaque minimale** | Moins de services exposés = moins de portes (désactiver l'inutile) |
| **KISS / simplicité** | La complexité est l'ennemie de la sécurité (plus de code = plus de failles) |

> **Zero Trust contre le « cœur mou ».** Le modèle classique — périmètre dur, intérieur de confiance
> — s'effondre dès qu'un attaquant entre (chapitre 10) : il se déplace librement à l'intérieur (le
> mouvement latéral du chapitre 04). Le Zero Trust supprime la notion d'« intérieur de confiance » :
> chaque requête est authentifiée et autorisée, où qu'elle vienne. C'est la réponse structurelle au
> mouvement latéral.

---

## 6. Le risque — la sécurité est un arbitrage

La sécurité **absolue n'existe pas** ; on gère un **risque**. La formule qui structure tout :

```
Risque = Menace × Vulnérabilité × Impact
```

On ne corrige pas tout (impossible, trop cher) : on **priorise** selon le risque. Une faille critique
(CVSS 9.8, chapitre 27) sur un serveur exposé passe avant une faille moyenne sur un système interne
isolé. Quatre stratégies face à un risque : le **réduire** (corriger), le **transférer** (assurance),
l'**accepter** (si faible), ou l'**éviter** (supprimer le service).

> **Penser comme un agent — la sécurité coûte, l'attaque aussi.** Le défenseur arbitre : chaque
> contrôle a un coût (argent, friction, performance). L'attaquant arbitre aussi : il cherche le
> **meilleur rapport effort/gain**, donc le maillon faible. La sécurité n'est pas de tout blinder
> (impossible), mais de rendre l'attaque **plus coûteuse que le gain espéré**. On ne vise pas
> l'invulnérabilité — on vise à ne pas être la cible la plus facile.

---

## 7. Modèles de sécurité, triade DAD et ISO/IEC 19249

### La triade DAD — le miroir de la CIA

La CIA décrit ce qu'on **protège** ; la triade **DAD** décrit ce que l'attaquant **cherche à produire**.
Chaque lettre est l'exact opposé d'une propriété CIA :

| DAD (l'attaque) | Ce que ça veut dire | Propriété CIA violée | Exemple |
|---|---|---|---|
| **D**isclosure (divulgation) | L'information sort vers qui ne devait pas la voir | Confidentialité | Fuite d'une base clients |
| **A**lteration (altération) | L'information est modifiée sans autorisation | Intégrité | Montant d'un virement changé |
| **D**estruction / Denial (destruction / déni) | L'information ou le service devient inaccessible | Disponibilité | Rançongiciel, DDoS |

> **Le réflexe.** Face à un incident, demande-toi « quelle lettre DAD ? » : la réponse te donne la
> propriété CIA touchée, donc la famille de défense à mobiliser (chiffrement, hachage/signatures,
> redondance/sauvegardes).

### Les modèles de sécurité formels

Un **modèle de sécurité** est un ensemble de règles mathématiquement définies qui disent qui peut
lire ou écrire quoi. Trois classiques, à connaître par leur **objectif** et leur **devise** :

| Modèle | Protège | Devise | L'idée |
|---|---|---|---|
| **Bell-LaPadula** | La **confidentialité** | *No read up, no write down* | Un sujet ne lit pas au-dessus de son niveau d'habilitation, et n'écrit pas en dessous (sinon il ferait fuir un secret vers un niveau inférieur). Modèle militaire. |
| **Biba** | L'**intégrité** | *No read down, no write up* | L'inverse de Bell-LaPadula : on ne se fie pas à une source moins fiable que soi, et on ne pollue pas une donnée plus fiable. |
| **Clark-Wilson** | L'**intégrité** (monde commercial) | Accès uniquement via des procédures certifiées | Les données contrôlées (**CDI**) ne se modifient que par des **procédures de transformation (TP)** certifiées ; une **procédure de vérification (IVP)** contrôle leur cohérence ; les données non contrôlées s'appellent **UDI**. Repose sur la séparation des tâches. |

> **Moyen mnémotechnique.** Bell-LaPadula = le **secret** (on empêche l'information de *descendre*).
> Biba = la **fiabilité** (on empêche la saleté de *monter*). Chaque modèle sacrifie l'autre propriété :
> c'est pourquoi aucun ne suffit seul.

### ISO/IEC 19249 — principes d'architecture et de conception

Cette norme regroupe **cinq principes d'architecture** et **cinq principes de conception** :

| Principes d'architecture | Principes de conception |
|---|---|
| **Séparation des domaines** (*domain separation*) : regrouper les composants de même niveau de confiance | **Moindre privilège** (*least privilege*) |
| **Superposition en couches** (*layering*) : chaque couche a ses propres contrôles | **Réduction de la surface d'attaque** (*attack surface minimisation*) |
| **Encapsulation** : on n'agit sur un objet que via ses méthodes, jamais directement sur ses données | **Validation centralisée des paramètres** (*centralized parameter validation*) |
| **Redondance** (*redundancy*) : pas de point unique de défaillance | **Services de sécurité centralisés** (*centralized general security services*) |
| **Virtualisation** : isoler et cloisonner les environnements | **Préparation aux erreurs et exceptions** (*preparing for error and exception handling*) |

> **Le lien avec tout le grimoire.** La validation centralisée des paramètres est l'antidote direct
> de l'injection (chapitre 18) ; la préparation aux erreurs est le *fail secure* du tableau précédent ;
> la redondance défend la disponibilité. La norme ne fait que formaliser ce que les autres chapitres
> montrent par l'attaque.

### Zero Trust vs « Trust but Verify »

| Approche | Principe | Limite |
|---|---|---|
| **Trust but Verify** | On accorde la confiance par défaut, puis on **contrôle après coup** (journaux, audits, alertes) | Le mal est fait avant la vérification |
| **Zero Trust** | **Aucune confiance implicite** : chaque accès est authentifié et autorisé, à chaque fois (microsegmentation, MFA, vérification continue) | Plus coûteux et plus contraignant à déployer |

### Vulnérabilité, menace, risque — le vocabulaire exact

- **Vulnérabilité** : une **faiblesse** exploitable (un service non corrigé, un mot de passe faible).
- **Menace** (*threat*) : un **danger potentiel** capable d'exploiter une vulnérabilité (un attaquant,
  un malware, une erreur humaine).
- **Risque** : la **probabilité** qu'une menace exploite une vulnérabilité, combinée à l'**impact** si
  elle y parvient.

> **Analogie.** Une fenêtre cassée est une *vulnérabilité*. Des cambrioleurs dans le quartier sont une
> *menace*. Le *risque*, c'est la chance qu'ils passent par cette fenêtre multipliée par ce que tu
> perdrais. Sans menace, une vulnérabilité reste théorique ; sans vulnérabilité, une menace n'a pas de
> porte d'entrée.

---

## 8. Désobéir (le principe des principes)

Tout le grimoire s'est construit sur une seule idée, que ce chapitre nomme enfin :

- **On te dit « c'est sécurisé ».** Sécurisé *contre quoi*, *pour quelle propriété* (C, I ou D),
  *jusqu'à quel maillon* ? « Sécurisé » sans préciser la menace est un mot vide. L'agent demande
  toujours : quelle hypothèse de sécurité, et où cède-t-elle ?
- **On te dit « personne ne ferait ça ».** La sécurité ne repose jamais sur ce qu'un utilisateur
  *ferait normalement*, mais sur ce qu'un attaquant *pourrait* faire. Le « normal » est l'angle mort
  du concepteur — et le terrain de jeu de l'agent.
- **On te dit « cette couche nous protège ».** Une seule couche cède toujours (défense en profondeur).
  La bonne question n'est pas « cette défense tient-elle ? » mais « qu'est-ce qui tient **quand elle
  cède** ? ».
- **On te dit « ce compte n'a que des droits limités ».** Vérifie-le (moindre privilège violé partout,
  chapitre 03). Le privilège réel dépasse presque toujours le privilège annoncé.

> **Principe des principes.** La sécurité est l'art d'identifier les **hypothèses** — « ce compte est
> inoffensif », « cette validation suffit », « personne n'entrera » — et de les **tester** une par
> une. Chaque chapitre de ce grimoire n'était qu'une variation de ce geste : trouver l'hypothèse mal
> posée et la retourner. Les outils changeront, les CVE se démoderont, mais ce réflexe — **ne jamais
> accepter une confiance sans la vérifier** — est le seul principe qui ne périme pas. C'est ce que
> signifie penser comme un agent de sécurité.

---

## À retenir

1. **CIA** : Confidentialité, Intégrité, Disponibilité — les trois propriétés que toute attaque vise.
2. **AAA/IAAA** : Identification, Authentification, Autorisation, *Accounting* — la chaîne de l'accès.
3. **Défense en profondeur** : superposer les couches ; chaque défense unique finit par céder.
4. **Moindre privilège** : n'accorder que le nécessaire — brise les chaînes d'escalade.
5. **Zero Trust** : ne jamais faire confiance à l'intérieur — la réponse au mouvement latéral.
6. **Risque = Menace × Vulnérabilité × Impact** : on priorise, on n'élimine pas tout.
7. **DAD** (Disclosure, Alteration, Destruction) = le miroir offensif de la CIA ; **Bell-LaPadula**
   protège le secret, **Biba** et **Clark-Wilson** l'intégrité ; **ISO/IEC 19249** = 5 principes
   d'architecture + 5 de conception.
8. Le principe unificateur : **identifier les hypothèses de confiance et les tester** — le réflexe qui
   ne périme jamais.

---

## Voir aussi

- [[21-owasp-top-10]] — les failles comme confiances mal placées
- [[22-defense-soc]] — la défense en profondeur en pratique
- [[03-linux-escalade-privileges]] — le moindre privilège violé
- [[27-defense-scanners-vulnerabilites]] — la gestion du risque et le CVSS
- [[31-exploits-notables]] — quand un seul maillon cède (EternalBlue, Log4Shell)
- Fiches salles : [[../salles/security-principles]], [[../salles/careers-in-cyber]]
