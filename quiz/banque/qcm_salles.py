# Questions ciblées pour compléter la couverture salle par salle.
# Format : (module, question, bonne réponse, [3 leurres], explication[, exemple])

QCM = [
    # ---------------- TShark Challenge I ----------------
    ("net", "Avec TShark, comment afficher seulement les noms de domaine demandés dans les requêtes DNS ?", "`tshark -r capture.pcap -Y dns -T fields -e dns.qry.name`", ["`tshark -r capture.pcap --dns-names`", "`tshark -dns capture.pcap`", "`tshark -r capture.pcap -e dns`"],
     "`-Y` filtre (filtre d'affichage, comme dans Wireshark), `-T fields` passe en mode colonnes et chaque `-e` ajoute un champ.",
     "$ tshark -r teamwork.pcap -Y dns -T fields -e dns.qry.name | sort -u"),
    ("net", "Avec TShark, comment lister les hôtes HTTP contactés ?", "Afficher le champ `http.host` des requêtes HTTP", ["Afficher le champ `ip.ttl`", "Utiliser l'option `-w`", "Lire `/etc/hosts`"], None,
     "$ tshark -r capture.pcap -Y http.request -T fields -e http.host | sort | uniq -c"),
    ("net", "Quelle option de TShark affiche des statistiques de conversations ?", "`-z conv,tcp`", ["`-Y conv`", "`-T stats`", "`-c conv`"], "`-z` regroupe les statistiques : conversations, hiérarchie des protocoles (`-z io,phs`), etc.",
     "$ tshark -r capture.pcap -q -z conv,tcp"),
    ("net", "Dans le challenge Teamwork, une fois un domaine suspect trouvé dans la capture, que fait-on ?", "On vérifie sa réputation auprès d'une source comme VirusTotal", ["On le visite pour voir ce qu'il contient", "On l'ajoute au fichier hosts", "On l'ignore s'il ressemble à un vrai site"], "Un domaine qui imite un vrai service (faute de frappe, mot ajouté) est un signe classique d'hameçonnage.", None),

    # ---------------- Moniker Link ----------------
    ("exp", "Moniker Link (CVE-2024-21413) peut faire fuiter quelle information de la victime ?", "Son empreinte d'authentification Windows (NTLM)", ["Son numéro de carte bancaire", "Le contenu de son disque dur", "Son adresse IP publique seulement"], "Une empreinte NTLM capturée peut ensuite être cassée hors ligne si le mot de passe est faible.", None),
    ("exp", "Quel est l'ordre de gravité de Moniker Link (CVE-2024-21413) ?", "Critique (CVSS 9.8)", ["Faible (CVSS 2.1)", "Moyenne (CVSS 5.3)", "Aucune, ce n'est pas une vraie faille"], None, None),
    ("exp", "Quelle mesure réseau réduit l'impact de Moniker Link ?", "Bloquer le trafic SMB (port 445) sortant vers Internet", ["Ouvrir le port 3389", "Désactiver le DNS", "Passer le Wi-Fi en WPA"], "Sans SMB sortant, l'empreinte NTLM ne peut pas partir vers un serveur extérieur.", None),
    ("exp", "Comment un SOC peut-il repérer des mails exploitant Moniker Link ?", "Avec une règle de détection (par exemple YARA) sur le contenu des mails entrants", ["En comptant les pièces jointes", "En regardant l'heure d'envoi", "Ce n'est pas détectable"], None, None),
    ("exp", "Quelle est la remédiation principale de Moniker Link ?", "Installer la mise à jour de sécurité de Microsoft pour Outlook", ["Changer de fond d'écran", "Désinstaller l'antivirus", "Supprimer les comptes inactifs"], None, None),

    # ---------------- Hydra ----------------
    ("web", "Hydra mène-t-il une attaque en ligne ou hors ligne ?", "En ligne : il envoie de vraies tentatives de connexion au service", ["Hors ligne : il travaille sur des empreintes", "Ni l'un ni l'autre", "Hors ligne : il lit les fichiers du serveur"], "John et Hashcat travaillent hors ligne sur des empreintes ; Hydra tente de vraies connexions, donc il est visible et ralenti par le réseau.", None),
    ("web", "Quelle défense rend une attaque Hydra presque inutile ?", "L'authentification multifacteur combinée à un verrouillage après plusieurs échecs", ["Changer le port du serveur web", "Utiliser HTTP au lieu de HTTPS", "Allonger le nom d'utilisateur"], None, None),
    ("def", "Dans les journaux d'un serveur Linux, quel signe trahit une attaque par force brute SSH ?", "Une rafale de « Failed password » venant de la même adresse IP", ["Une seule connexion réussie le matin", "Un redémarrage planifié", "Une mise à jour apt"], None,
     "$ grep \"Failed password\" /var/log/auth.log | awk '{print $(NF-3)}' | sort | uniq -c | sort -rn"),
    ("def", "Pourquoi une attaque Hydra laisse-t-elle beaucoup de traces ?", "Chaque tentative est une vraie connexion, enregistrée dans les journaux du service visé", ["Hydra efface les journaux", "Hydra passe par un réseau invisible", "Hydra ne laisse aucune trace"], "Sur Windows, ces tentatives apparaissent comme une série d'Event ID 4625.", None),
    ("web", "Quel outil bloque automatiquement les adresses qui multiplient les échecs de connexion ?", "fail2ban", ["Gobuster", "Wireshark", "CyberChef"], "fail2ban lit les journaux et ajoute une règle de pare-feu contre l'adresse fautive.", None),

    # ---------------- Gobuster ----------------
    ("web", "Sur quoi repose l'efficacité de Gobuster ?", "La qualité de la liste de mots utilisée", ["La vitesse de la carte graphique", "La version du navigateur", "Le système de fichiers de la cible"], "Gobuster ne trouve que ce qui figure dans sa liste : un dossier au nom introuvable reste caché.", None),
    ("web", "Quelle est la différence entre les modes `dir`, `dns` et `vhost` de Gobuster ?", "`dir` cherche des dossiers et fichiers, `dns` des sous-domaines, `vhost` des hôtes virtuels sur le même serveur", ["Ce sont trois noms du même mode", "`dns` cherche des fichiers", "`vhost` scanne les ports"], None, None),
    ("def", "Côté défense, quel signe trahit une énumération de répertoires sur un site ?", "Des centaines de réponses 404 pour une même adresse IP en peu de temps", ["Une seule réponse 200", "Un certificat expiré", "Une augmentation des ventes"], None,
     "$ awk '$9 == 404 {print $1}' access.log | sort | uniq -c | sort -rn | head"),
    ("web", "Pourquoi un 403 trouvé par Gobuster est-il intéressant ?", "Il prouve que le dossier existe, même si l'accès est refusé", ["Il donne le mot de passe", "Il signifie que le serveur est éteint", "Il ne veut rien dire"], None, None),

    # ---------------- ToolsRus ----------------
    ("web", "Qu'est-ce que Nikto ?", "Un scanner de serveur web qui cherche fichiers dangereux, versions obsolètes et mauvaises configurations", ["Un outil de cassage de mots de passe", "Un pare-feu applicatif", "Un éditeur de code"], "Nikto est très bruyant : il se repère facilement dans les journaux.", None),
    ("web", "Qu'est-ce que le Manager de Tomcat ?", "L'interface web d'administration qui permet de déployer des applications sur le serveur", ["Un antivirus", "Un gestionnaire de mots de passe", "Un module de Wireshark"], "Avec des identifiants par défaut ou faibles, il donne le contrôle du serveur : c'est une mauvaise configuration grave.", None),
    ("web", "Comment protéger le Manager de Tomcat ?", "Changer les identifiants par défaut et limiter son accès au réseau d'administration", ["Le laisser accessible pour faciliter le support", "Changer seulement le logo", "Désactiver HTTPS"], None, None),
    ("web", "Dans ToolsRus, quelle démarche mène à la solution ?", "Énumérer le site, identifier le service et sa version, puis tester l'accès authentifié", ["Lancer tous les outils au hasard", "Deviner le drapeau", "Attaquer directement la base de données"], "Une méthode ordonnée (énumérer, identifier, tester) bat toujours le lancement d'outils au hasard.", None),

    # ---------------- CyberChef ----------------
    ("mal", "Dans CyberChef, quelle opération décode du Base64 ?", "From Base64", ["To Base64", "From Hex", "ROT13"], None, "Input  : Ym9uam91cg==\nRecipe : From Base64\nOutput : bonjour"),
    ("mal", "Dans CyberChef, quelle opération extrait toutes les URL d'un texte ?", "Extract URLs", ["Defang URL", "URL Decode", "Find / Replace"], "Il existe aussi Extract IP addresses et Extract email addresses pour sortir les IOC d'un journal.", None),
    ("mal", "Dans CyberChef, quelle opération teste les 256 clés possibles d'un XOR sur un octet ?", "XOR Brute Force", ["XOR", "Magic", "Rotate left"], None, None),
    ("mal", "Comment s'appellent les trois zones de CyberChef ?", "Input, Recipe, Output", ["Source, Filtre, Résultat", "Code, Clé, Message", "Entrée, Chiffre, Sortie"], "On glisse des opérations dans la Recipe : elles s'appliquent de haut en bas, comme un pipe Unix.", None),
    ("mal", "Une charge est en Base64, puis compressée en gzip. Quelle recette CyberChef l'ouvre ?", "From Base64 puis Gunzip", ["Gunzip puis From Base64", "To Base64 puis Gzip", "ROT13 puis XOR"], "On défait les couches dans l'ordre inverse de leur application.", None),
    ("mal", "Quelle opération CyberChef transforme `http://evil.com` en `hxxp://evil[.]com` ?", "Defang URL", ["URL Encode", "Extract URLs", "To Hex"], None, None),

    # ---------------- Compléments divers ----------------
    ("pri", "Comment juge-t-on la fiabilité d'une source d'information ?", "Par son auteur, ses preuves, sa cohérence avec d'autres sources et sa fraîcheur", ["Par le nombre de couleurs de la page", "Par sa première place dans le moteur de recherche", "Par le nombre de publicités"], None, None),
    ("pri", "Quel opérateur de recherche limite les résultats à un site précis ?", "`site:`", ["`filetype:`", "`inurl:`", "`-`"], None, "site:docs.python.org argparse"),
    ("pri", "Où trouve-t-on la fiche détaillée d'une CVE avec son score CVSS ?", "Dans la NVD (base nationale américaine des vulnérabilités)", ["Dans le fichier hosts", "Dans le Gestionnaire des tâches", "Dans Wireshark"], None, None),
    ("pri", "Pourquoi soumettre à VirusTotal un hash plutôt que le fichier lui-même ?", "Un fichier envoyé devient consultable par d'autres : un document interne pourrait fuiter", ["Le hash est plus précis que le fichier", "VirusTotal refuse les fichiers", "C'est plus rapide à taper"], None, "$ sha256sum facture.pdf"),
    ("pri", "Quel est l'intérêt principal d'une simulation d'hameçonnage en entreprise ?", "Mesurer et améliorer les réflexes des employés face aux mails piégés", ["Piéger les employés pour les sanctionner", "Tester la vitesse du réseau", "Remplacer l'antivirus"], "La formation et la sensibilisation réduisent le facteur humain, première cause d'incident.", None),
    ("pri", "Comment justifier le budget d'une formation en cybersécurité auprès de la direction ?", "Comparer son coût au coût évité des incidents (retour sur investissement)", ["Dire que tout le monde le fait", "Ne rien chiffrer", "Promettre l'absence totale d'incident"], None, None),
    ("pri", "Lors du choix d'un prestataire de formation, quel critère est essentiel ?", "Que le contenu corresponde aux risques réels et aux métiers de l'organisation", ["Le prix le plus bas possible", "Le nombre d'heures sans tenir compte du contenu", "La couleur du logo"], None, None),
    ("win", "Que fait Microsoft Defender SmartScreen ?", "Il avertit avant d'ouvrir un site ou un fichier téléchargé réputé dangereux", ["Il chiffre le disque", "Il sauvegarde les fichiers", "Il met à jour les pilotes"], "Il se règle dans Sécurité Windows, rubrique « Contrôle des applications et du navigateur ».", None),
    ("win", "Pourquoi Windows Update est-il un réflexe de sécurité essentiel ?", "Il applique les correctifs qui ferment les vulnérabilités connues", ["Il accélère seulement l'ordinateur", "Il supprime les virus déjà présents", "Il change le mot de passe"], "WannaCry a frappé des machines qui n'avaient pas appliqué un correctif disponible depuis deux mois.", None),
    ("win", "Dans Sécurité Windows, que contrôle la rubrique « Sécurité de l'appareil » ?", "Les protections matérielles comme l'isolation du noyau et la puce TPM", ["Le pare-feu réseau", "Les comptes utilisateurs", "Les mises à jour des applications"], None, None),
    ("cli", "Dans un script Bash, que contient `$1` ?", "Le premier argument passé au script", ["Le nom du script", "Le résultat de la commande précédente", "Le PID du script"], "`$0` est le nom du script, `$#` le nombre d'arguments, `$?` le code de retour de la dernière commande.",
     "#!/bin/bash\necho \"Bonjour $1\"\n\n$ ./salut.sh Abdoulaye\nBonjour Abdoulaye"),
    ("cli", "Dans un script Bash, comment lire une saisie de l'utilisateur dans une variable ?", "`read nom`", ["`input nom`", "`get nom`", "`scan nom`"], None,
     "#!/bin/bash\nread -p \"Ton prénom : \" nom\necho \"Salut $nom\""),
    ("cli", "Quelle syntaxe Bash teste si un fichier existe ?", "`if [ -f fichier ]; then ... fi`", ["`if exists fichier then`", "`if (file fichier) {}`", "`test fichier --exists`"], "`-d` teste un dossier, `-r` la lecture, `-z` une chaîne vide.",
     "if [ -f /etc/passwd ]; then\n  echo \"présent\"\nfi"),
]
