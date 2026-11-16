# Notions web du parcours Jr Penetration Tester : comprendre la faille et sa correction.
# Format : (module, question, bonne réponse, [3 leurres], explication[, exemple])

QCM = [
    # ---------------- Explorer une application ----------------
    ("web", "Que signifie « parcourir une application » (walking an application) lors d'un test web ?", "L'explorer à la main avec le navigateur et ses outils de développement, avant tout outil automatique", ["Lancer un scanner sur toutes les pages", "Lire le code source du serveur", "Redémarrer l'application"],
     "On note chaque page, chaque formulaire et chaque fonction : on ne peut tester correctement que ce qu'on a compris."),
    ("web", "Dans les outils de développement du navigateur, quel onglet montre toutes les requêtes envoyées par une page ?", "Réseau (Network)", ["Inspecteur (Elements)", "Console", "Débogueur (Sources)"],
     "L'onglet Réseau liste chaque requête avec sa méthode, son code de statut et sa réponse. L'Inspecteur montre le HTML, le Débogueur les fichiers JavaScript, la Console les messages et erreurs."),
    ("web", "À quoi sert l'onglet Inspecteur (Elements) des outils de développement ?", "Voir et modifier le HTML et le CSS tels que le navigateur les affiche", ["Voir le code du serveur", "Lire la base de données", "Changer le mot de passe du site"],
     "Les modifications ne touchent que ton navigateur. C'est justement la preuve qu'un élément masqué ou désactivé côté client ne protège rien."),
    ("web", "Pourquoi lit-on les commentaires du code source d'une page ?", "Les développeurs y laissent parfois des informations utiles : chemins, notes, noms de comptes", ["Ils contiennent toujours les mots de passe", "Ils accélèrent la page", "Ils sont obligatoires en HTML"],
     "Un commentaire HTML est envoyé à tous les visiteurs. Côté défense, on les retire avant la mise en production."),
    ("web", "Quel fichier indique aux moteurs de recherche la liste des pages d'un site à indexer ?", "sitemap.xml", ["robots.txt", "index.html", ".htaccess"],
     "sitemap.xml liste les pages que le site veut voir indexées ; robots.txt indique au contraire ce que les robots ne doivent pas parcourir. Les deux se lisent librement."),
    ("web", "Comment l'icône d'un site (favicon) peut-elle renseigner sur sa technologie ?", "Une icône laissée par défaut trahit le logiciel ou le framework utilisé", ["Elle contient le mot de passe administrateur", "Elle indique l'adresse IP du serveur", "Elle donne la date de création"],
     "Quand l'icône d'origine n'a pas été remplacée, son empreinte se compare à des listes connues. Côté défense, on remplace les éléments par défaut."),
    ("web", "Quelle est la différence entre découverte de contenu manuelle, automatisée et par sources ouvertes ?", "À la main dans le navigateur, avec un outil et une liste de mots, ou par des informations publiques sans toucher le site", ["Ce sont trois noms du même procédé", "La manuelle utilise une liste de mots", "Les sources ouvertes exigent un compte administrateur"],
     "Les sources ouvertes (archives du web, dépôts de code publics, moteurs de recherche) révèlent souvent d'anciennes pages oubliées."),
    ("web", "Qu'apporte une archive du web comme la Wayback Machine lors d'une reconnaissance ?", "D'anciennes versions du site, avec des pages parfois encore actives mais oubliées", ["Le code source du serveur", "Les mots de passe des utilisateurs", "Un accès administrateur"],
     "Une page retirée des menus peut toujours exister sur le serveur. Côté défense : supprimer réellement ce qui n'a plus à être en ligne."),

    # ---------------- Sous-domaines ----------------
    ("web", "Pourquoi cherche-t-on les sous-domaines d'une organisation ?", "Ils hébergent souvent des applications oubliées ou moins protégées", ["Ils sont toujours chiffrés", "Ils remplacent le pare-feu", "Ils accélèrent le site principal"],
     "Un sous-domaine de test ou une ancienne version élargissent la surface d'attaque. Un inventaire à jour est la première défense."),
    ("web", "Que sont les journaux de transparence des certificats ?", "Des registres publics de tous les certificats TLS émis, où apparaissent les noms de domaine", ["Les journaux d'erreurs d'un serveur web", "Des fichiers secrets des autorités de certification", "L'historique du navigateur"],
     "Chaque certificat émis y est inscrit publiquement : en cherchant un domaine, on découvre ses sous-domaines. On évite donc d'y faire figurer des noms internes sensibles."),
    ("web", "Qu'est-ce qu'un hôte virtuel (virtual host) ?", "Plusieurs sites servis par le même serveur et la même adresse IP, distingués par l'en-tête Host", ["Un serveur sans disque dur", "Un site sans nom de domaine", "Une machine virtuelle éteinte"],
     "Le serveur regarde l'en-tête Host de la requête pour savoir quel site répondre. Un site peut donc exister sans apparaître dans le DNS public."),

    # ---------------- Authentification ----------------
    ("web", "Qu'est-ce que l'énumération d'utilisateurs ?", "Découvrir quels noms de comptes existent grâce aux réponses différentes du site", ["Compter les visiteurs du site", "Lister les administrateurs dans un annuaire public", "Créer des comptes en masse"],
     "Un message « ce compte existe déjà » à l'inscription suffit. La correction : des réponses identiques que le compte existe ou non."),
    ("web", "Qu'est-ce qu'une faille de logique dans un processus d'authentification ?", "Une étape du processus peut être sautée ou détournée parce que le serveur ne vérifie pas l'enchaînement", ["Un mot de passe trop court", "Une erreur de frappe dans le code HTML", "Un certificat expiré"],
     "Exemple : accéder directement à l'étape finale d'une procédure sans passer par la vérification. Le serveur doit contrôler chaque étape, pas seulement la première."),
    ("web", "Pourquoi ne doit-on jamais stocker un rôle comme `admin=false` dans un cookie en clair ?", "L'utilisateur peut modifier son cookie et se déclarer administrateur", ["Le cookie devient trop long", "Le navigateur refuse les cookies en clair", "Le serveur ne sait pas lire les cookies"],
     "Tout ce qui est stocké côté client peut être modifié. Les droits se vérifient côté serveur, à partir d'une session que l'utilisateur ne contrôle pas."),
    ("web", "Un cookie contient une valeur encodée en Base64. Est-il protégé ?", "Non : le Base64 se décode et se réencode librement", ["Oui, le Base64 est un chiffrement", "Oui, si le site est en HTTPS", "Oui, s'il fait plus de 32 caractères"],
     "Encoder n'est pas chiffrer. Pour empêcher la modification, il faut une signature vérifiée par le serveur."),
    ("web", "Quelle mesure limite le plus efficacement la force brute sur une page de connexion ?", "Limiter le nombre de tentatives et ajouter une authentification multifacteur", ["Masquer le champ mot de passe", "Changer la couleur du bouton", "Renommer la page de connexion"],
     "Verrouillage temporaire, délai croissant, CAPTCHA après plusieurs échecs, et surtout MFA : même le bon mot de passe ne suffit plus."),

    # ---------------- Inclusion de fichiers ----------------
    ("web", "Qu'est-ce qu'une traversée de répertoires (path traversal) ?", "Sortir du dossier prévu par l'application pour lire d'autres fichiers du serveur", ["Parcourir les menus du site", "Changer de page avec le bouton retour", "Télécharger un fichier public"],
     "Elle apparaît quand un nom de fichier fourni par l'utilisateur est utilisé tel quel. La correction : ne jamais bâtir un chemin à partir d'une saisie, et n'accepter que des valeurs prévues."),
    ("web", "Quelle est la différence entre inclusion de fichier locale (LFI) et distante (RFI) ?", "La locale lit un fichier déjà présent sur le serveur, la distante fait charger un fichier venu d'ailleurs", ["La locale est sans danger", "La distante ne concerne que les images", "Ce sont deux noms de la même faille"],
     "L'inclusion distante est la plus grave, car elle peut conduire à l'exécution de code. La plupart des configurations modernes la désactivent par défaut."),
    ("web", "Quelle est la meilleure défense contre l'inclusion de fichiers ?", "Une liste blanche de fichiers autorisés, sans utiliser directement la saisie dans un chemin", ["Cacher le paramètre dans l'URL", "Passer le site en HTTPS", "Ajouter un commentaire dans le code"],
     "Filtrer quelques caractères ne suffit pas : il existe trop de façons de les écrire. On associe plutôt un identifiant à un fichier connu du serveur."),

    # ---------------- SSRF ----------------
    ("web", "Qu'est-ce qu'une SSRF « aveugle » ?", "Le serveur envoie bien la requête, mais sa réponse n'est pas montrée à l'attaquant", ["Une SSRF qui ne fonctionne jamais", "Une SSRF sur une page sans image", "Une SSRF qui exige un mot de passe"],
     "On la détecte par des effets indirects, comme une connexion reçue ailleurs. Elle reste dangereuse : le serveur peut toucher des services internes."),
    ("web", "Pourquoi une liste noire d'adresses est-elle une défense fragile contre la SSRF ?", "Il existe de nombreuses façons d'écrire ou d'atteindre une même adresse", ["Les listes noires sont interdites", "Elle ralentit trop le serveur", "Elle bloque tous les utilisateurs"],
     "Une liste blanche de destinations autorisées est bien plus solide : tout ce qui n'est pas prévu est refusé."),

    # ---------------- XSS ----------------
    ("web", "Dans quel cas un XSS réfléchi se produit-il ?", "Le site renvoie dans la page, sans la neutraliser, une donnée venue de la requête", ["Le site enregistre la donnée dans sa base", "Le navigateur est trop ancien", "Le serveur n'a plus de mémoire"],
     "La victime doit ouvrir un lien préparé. La correction est la même que pour les autres XSS : encoder les données au moment de les afficher."),
    ("web", "Qu'est-ce qu'un XSS « aveugle » ?", "Un script enregistré qui s'exécute plus tard, dans une interface que l'attaquant ne voit pas", ["Un XSS qui n'affiche aucune couleur", "Un XSS sans JavaScript", "Un XSS sur une page vide"],
     "Exemple : un message de contact lu par un employé dans son outil interne. D'où l'importance d'encoder aussi dans les outils d'administration."),
    ("web", "Pourquoi le XSS est-il dangereux même sans vol de mot de passe ?", "Le script agit dans le site au nom de la victime : il peut lire la page et envoyer des requêtes", ["Il efface le disque dur", "Il coupe la connexion Internet", "Il change l'heure de l'ordinateur"],
     "Tout ce que l'utilisateur peut faire sur le site, le script peut le faire. C'est pourquoi un XSS contourne aussi les protections anti-CSRF."),
    ("web", "Quelle propriété JavaScript faut-il éviter pour afficher une donnée venue de l'utilisateur ?", "`innerHTML`", ["`textContent`", "`length`", "`id`"],
     "`innerHTML` interprète la donnée comme du HTML ; `textContent` l'affiche comme du simple texte.",
     "// À éviter\nzone.innerHTML = commentaire;\n// Correct\nzone.textContent = commentaire;"),

    # ---------------- Conditions de concurrence ----------------
    ("web", "Qu'est-ce qu'une condition de concurrence (race condition) ?", "Deux requêtes traitées presque en même temps passent une vérification avant que l'état soit mis à jour", ["Deux utilisateurs qui ont le même nom", "Un serveur plus rapide qu'un autre", "Une course entre deux navigateurs"],
     "Exemple : utiliser deux fois le même bon de réduction en envoyant deux requêtes simultanées. Le contrôle et la mise à jour doivent être une seule opération indivisible."),
    ("web", "Comment corrige-t-on une condition de concurrence sur un solde ou un stock ?", "En rendant la vérification et la mise à jour atomiques (transaction, verrou)", ["En ralentissant le site", "En cachant le bouton d'achat", "En demandant à l'utilisateur de patienter"],
     "Une transaction de base de données ou un verrou garantissent qu'une seule requête à la fois lit puis modifie la valeur."),

    # ---------------- Injection de commandes ----------------
    ("web", "Qu'est-ce qu'une injection de commandes ?", "Une saisie de l'utilisateur est transmise à une commande du système d'exploitation", ["Une saisie transmise à la base de données", "Une saisie affichée dans la page", "Une saisie enregistrée dans un cookie"],
     "Elle apparaît quand une application construit une ligne de commande avec une saisie. C'est la même faute que l'injection SQL : la donnée devient du code."),
    ("web", "Quelle est la meilleure défense contre l'injection de commandes ?", "Ne pas appeler de commande système avec des données de l'utilisateur ; utiliser les fonctions du langage", ["Mettre la commande en majuscules", "Ajouter un délai avant la commande", "Afficher un message d'avertissement"],
     "Presque tout ce qu'on fait avec une commande système existe en fonction native du langage. Si l'appel est inévitable, on passe les arguments séparément, sans interpréteur de commandes.",
     "# À éviter (Python)\nos.system(\"ping -c 1 \" + adresse)\n# Mieux : arguments séparés, sans shell\nsubprocess.run([\"ping\", \"-c\", \"1\", adresse])"),
    ("web", "Quelle est la différence entre une injection de commandes « visible » et « aveugle » ?", "Dans la visible, le résultat de la commande s'affiche ; dans l'aveugle, on ne le voit pas directement", ["La visible est sans gravité", "L'aveugle ne s'exécute pas", "La visible exige un compte administrateur"],
     "Les deux sont aussi graves : c'est l'exécution qui compte, pas l'affichage."),

    # ---------------- Injection SQL, compléments ----------------
    ("web", "Pourquoi une requête préparée résiste-t-elle à l'injection SQL ?", "La structure de la requête est fixée avant que la donnée n'arrive", ["Elle chiffre la base de données", "Elle bloque les caractères spéciaux", "Elle masque les erreurs"],
     "La base compile d'abord la requête avec des emplacements vides, puis reçoit les valeurs : une valeur ne peut plus changer la structure.",
     "cur.execute(\"SELECT * FROM livres WHERE titre = ?\", (titre,))"),
    ("web", "Filtrer les apostrophes dans une saisie suffit-il contre l'injection SQL ?", "Non : il existe d'autres façons d'injecter, et le filtrage casse les saisies légitimes", ["Oui, c'est la méthode recommandée", "Oui, si le site est en HTTPS", "Oui, pour les bases MySQL seulement"],
     "Un nom comme « N'Diaye » contient une apostrophe légitime. La vraie correction est de séparer la donnée du code avec une requête préparée."),
    ("web", "Dans quel ordre mène-t-on une reconnaissance de base de données lors d'un test autorisé ?", "Nom de la base, puis tables, puis colonnes, puis données", ["Données, colonnes, tables, base", "Tables, base, données, colonnes", "L'ordre n'a aucune importance"],
     "On va du plus général au plus précis : on ne peut pas lire une table dont on ignore le nom."),
    ("web", "Quelle base de données stocke ses informations dans un simple fichier, sans serveur ?", "SQLite", ["MySQL", "PostgreSQL", "Microsoft SQL Server"],
     "SQLite est embarqué dans d'innombrables applications mobiles et petits sites. Les autres fonctionnent avec un serveur qui écoute sur un port."),
    ("web", "Quelle est la différence entre une base relationnelle et une base non relationnelle (NoSQL) ?", "La relationnelle range les données en tables liées entre elles, la NoSQL utilise des formats souples comme des documents", ["La NoSQL n'enregistre rien", "La relationnelle n'a pas de colonnes", "Ce sont deux noms du même système"],
     "MySQL, PostgreSQL et SQLite sont relationnelles ; MongoDB est une base NoSQL orientée documents."),

    # ---------------- Burp Suite, compléments ----------------
    ("web", "Dans Burp, que fait le bouton « Forward » quand l'interception est activée ?", "Il transmet la requête retenue vers le serveur", ["Il supprime la requête", "Il enregistre la requête dans un fichier", "Il ferme le navigateur"],
     "« Drop » abandonne la requête ; « Forward » la laisse partir, après modification éventuelle."),
    ("web", "À quoi sert l'extension FoxyProxy dans un navigateur ?", "Basculer en un clic le trafic du navigateur vers un proxy comme Burp", ["Bloquer les publicités", "Chiffrer les mots de passe", "Accélérer les téléchargements"],
     "On évite ainsi de modifier les réglages réseau du navigateur à chaque test."),
    ("web", "Sur quelle adresse et quel port le proxy de Burp écoute-t-il par défaut ?", "127.0.0.1, port 8080", ["0.0.0.0, port 80", "192.168.1.1, port 443", "127.0.0.1, port 3306"],
     "Il n'écoute que sur la machine locale : seul ton propre navigateur peut passer par lui."),
    ("web", "Quelle édition de Burp Suite est gratuite ?", "Community", ["Professional", "Enterprise", "Ultimate"],
     "L'édition Community suffit pour apprendre : Proxy, Repeater, Decoder et un Intruder ralenti. Le scanner automatique est réservé aux éditions payantes."),
]
