# Compléments d'explication pour les tables d'outils : rôle de l'outil et point de vue du défenseur.

EXPL = {
    # --- Panorama des outils ---
    ("tools", "Nmap"): "L'outil de référence pour cartographier un réseau : quelles machines répondent, quels ports sont ouverts, quels services tournent. Côté défense, on s'en sert pour vérifier sa propre exposition.",
    ("tools", "Wireshark"): "Il affiche chaque paquet couche par couche. Indispensable pour comprendre un protocole ou enquêter sur un incident réseau.",
    ("tools", "tcpdump"): "Léger et présent partout, y compris sur les serveurs sans interface graphique. On capture avec lui, on analyse ensuite dans Wireshark.",
    ("tools", "TShark"): "La version terminal de Wireshark : mêmes filtres, mais utilisable dans un script et sur de très grosses captures.",
    ("tools", "Burp Suite"): "Placé entre le navigateur et le site, il montre et permet de rejouer chaque requête : l'outil central du test d'applications web.",
    ("tools", "Gobuster"): "Il teste une liste de noms pour voir lesquels existent. Côté défense, il laisse une rafale de réponses 404 dans les journaux.",
    ("tools", "Nikto"): "Il vérifie des milliers de points connus (fichiers par défaut, versions obsolètes, en-têtes manquants). Très bruyant, donc facile à repérer.",
    ("tools", "SQLMap"): "Il automatise la recherche d'injections SQL sur une cible autorisée. La parade reste la requête préparée.",
    ("tools", "Hydra"): "Il enchaîne de vraies tentatives de connexion. Le verrouillage de compte, la limitation de débit et la MFA le neutralisent.",
    ("tools", "John the Ripper"): "Il travaille hors ligne sur des empreintes récupérées. Un mot de passe long, haché avec un algorithme lent et salé, lui résiste.",
    ("tools", "Hashcat"): "Même objectif que John, mais il exploite la puissance des cartes graphiques pour tester beaucoup plus de candidats par seconde.",
    ("tools", "Metasploit"): "Un cadre qui range les modules par type et gère les sessions. On l'utilise dans des tests autorisés et pour vérifier qu'un correctif est bien efficace.",
    ("tools", "msfvenom"): "L'outil de Metasploit qui produit une charge dans le format et pour l'architecture voulus.",
    ("tools", "Netcat (nc)"): "Le « couteau suisse » du réseau : tester un port, lire une bannière, transférer un fichier. Un outil d'administration avant tout.",
    ("tools", "Snort"): "Il compare le trafic à des règles et alerte. Placé en coupure, il peut aussi bloquer (mode IPS).",
    ("tools", "OpenVAS"): "Il teste une cible contre une base de vulnérabilités connues et produit un rapport classé par gravité.",
    ("tools", "Nessus"): "L'un des scanners les plus utilisés en entreprise ; open source à l'origine, propriétaire depuis 2005.",
    ("tools", "Splunk"): "On y envoie tous les journaux, puis on les interroge avec un langage de recherche et on bâtit alertes et tableaux de bord.",
    ("tools", "FTK Imager"): "Il copie un disque bit à bit et calcule son empreinte, pour travailler sur la copie sans toucher à l'original.",
    ("tools", "Autopsy"): "Il explore une image disque : fichiers supprimés, historique de navigation, chronologie des événements.",
    ("tools", "Volatility"): "Il lit une capture de RAM et en tire les processus, les connexions réseau et le code injecté.",
    ("tools", "exiftool"): "Les métadonnées d'une photo peuvent révéler le lieu, la date et l'appareil : utile en enquête, à nettoyer avant de publier.",
    ("tools", "CyberChef"): "Une page web où l'on empile des opérations pour décoder une donnée étape par étape, sans rien installer.",
    ("tools", "CAPA"): "Il traduit un exécutable opaque en liste de comportements (persistance, chiffrement, communication réseau).",
    ("tools", "REMnux"): "Une distribution livrée avec les outils d'analyse déjà installés, à faire tourner dans une machine virtuelle isolée.",
    ("tools", "FlareVM"): "Un jeu de scripts qui transforme une machine virtuelle Windows en poste d'analyse complet.",
    ("tools", "VirusTotal"): "Il confronte un fichier ou une empreinte à des dizaines d'antivirus. On y soumet de préférence l'empreinte, pas un fichier confidentiel.",
    ("tools", "CrackStation"): "Un site qui cherche une empreinte dans d'immenses tables précalculées. Il ne trouve rien si le mot de passe est long ou si l'empreinte est salée.",

    # --- John the Ripper ---
    ("john", "indiquer la liste de mots à essayer"): "John hache chaque mot de la liste et compare le résultat à l'empreinte. Un mot de passe absent de toutes les listes ne sera pas trouvé ainsi.",
    ("john", "préciser le format de l'empreinte"): "Plusieurs algorithmes produisent des empreintes de même longueur ; préciser le format évite que John parte sur une mauvaise piste.",
    ("john", "afficher les mots de passe déjà trouvés"): "John garde ses résultats dans un fichier ; cette option les réaffiche sans refaire le calcul.",
    ("john", "lister les formats reconnus"): "John (version Jumbo) connaît plusieurs centaines de formats d'empreintes.",
    ("john", "tester des variantes du nom d'utilisateur"): "Beaucoup de gens bâtissent leur mot de passe sur leur nom : c'est pourquoi une politique de mots de passe interdit de réutiliser l'identifiant.",
    ("john", "appliquer des règles de transformation aux mots"): "Majuscule au début, chiffre à la fin, « a » remplacé par « @ » : les transformations que les gens croient originales sont les premières testées.",
    ("john", "fusionner /etc/passwd et /etc/shadow"): "Les noms de comptes sont dans un fichier et les empreintes dans l'autre : l'outil les réunit dans le format attendu par John.",
    ("john", "extraire l'empreinte d'une archive ZIP protégée"): "L'outil ne casse rien : il extrait de l'archive l'empreinte à tester. Une archive protégée par un mot de passe faible n'est donc pas protégée.",
    ("john", "extraire l'empreinte d'une archive RAR protégée"): "Même principe que pour les ZIP : on convertit d'abord le fichier en une empreinte que John sait traiter.",
    ("john", "extraire l'empreinte d'une clé SSH protégée"): "Une clé privée protégée par une phrase de passe faible peut être retrouvée : il faut une phrase de passe longue.",

    # --- Metasploit : commandes de la console ---
    ("msf-cmd", "chercher un module"): "On cherche par nom de produit, par identifiant de vulnérabilité ou par type de module.",
    ("msf-cmd", "sélectionner un module"): "L'invite de la console change pour afficher le module chargé.",
    ("msf-cmd", "afficher la description d'un module"): "Auteur, description, cibles concernées, références : à lire avant toute utilisation pour savoir ce que fait réellement le module.",
    ("msf-cmd", "afficher les options à régler"): "La colonne « Required » indique celles qui sont obligatoires.",
    ("msf-cmd", "donner une valeur à une option"): "La valeur vaut pour le module en cours seulement.",
    ("msf-cmd", "donner une valeur à une option pour tous les modules"): "Le « g » veut dire global : pratique pour ne pas retaper la même cible à chaque changement de module.",
    ("msf-cmd", "quitter le module en cours"): "On revient à l'invite principale sans fermer la console.",
    ("msf-cmd", "lister les sessions ouvertes"): "Chaque session a un numéro, un type et l'adresse de la machine concernée.",
    ("msf-cmd", "reprendre une session"): "On indique le numéro de la session ; Ctrl+Z la remet en arrière-plan.",
    ("msf-cmd", "lister les charges utiles compatibles"): "Toutes les charges ne conviennent pas à tous les modules ni à toutes les architectures.",
    ("msf-cmd", "lancer Nmap et enregistrer les résultats dans la base"): "Les machines et services trouvés sont rangés dans la base du framework et consultables ensuite.",

    # --- Metasploit : vocabulaire ---
    ("msf-term", "un module « exploit »"): "Il vise une vulnérabilité précise ; il ne fonctionne donc plus une fois le correctif appliqué.",
    ("msf-term", "une charge utile (payload)"): "Le module ouvre la porte, la charge est ce qui s'exécute ensuite. Les deux se choisissent séparément.",
    ("msf-term", "un module « auxiliary »"): "Il n'exploite rien par lui-même : il sert à reconnaître, vérifier ou tester.",
    ("msf-term", "un module « post »"): "Il s'utilise après l'obtention d'un accès, pour collecter des informations sur la machine.",
    ("msf-term", "un encodeur"): "Il change la forme de la charge, pas son effet. Les protections modernes analysent le comportement, ce qui le rend peu efficace contre elles.",
    ("msf-term", "une charge « single » (inline)"): "Tout est dans un seul bloc : plus gros, mais sans dépendance à une seconde connexion.",
    ("msf-term", "l'option RHOSTS"): "R comme « remote » : la machine distante visée. Elle doit rester dans le périmètre autorisé.",
    ("msf-term", "l'option LHOST"): "L comme « local » : ta propre machine. Si son adresse change (nouvelle connexion VPN), il faut la mettre à jour.",
    ("msf-term", "l'option LPORT"): "Le port sur lequel ta machine attend la connexion en retour.",
}

EXPL_QCM = {
    "Pourquoi soumettre à VirusTotal un hash plutôt que le fichier lui-même ?": "L'empreinte suffit pour savoir si le fichier est déjà connu, sans rien divulguer de son contenu.",
}
