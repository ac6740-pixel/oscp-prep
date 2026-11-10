# Grimoire Quiz

Appli de révision en mode jeu (QCM, vrai/faux, cartes à retourner, révision des erreurs) sur tout le
parcours Cyber Security 101, puis la suite. Pensée pour le téléphone : on l'ouvre quand on a 5 minutes.

- **En ligne :** https://claude.ai/artifact/AmhJa4p2H3VE5FjzA2UFEo (privé)
- **Progression :** répétition espacée (boîtes 0 à 5 ; une question est « maîtrisée » à la boîte 3),
  enregistrée sur l'appareil et synchronisée entre téléphone et PC dans un espace privé.

## Ajouter des questions

1. Ouvrir le fichier du thème dans `banque/` (ou en créer un et l'ajouter à `MODULES_BANQUE` dans `build.py`).
2. Ajouter une ligne :
   - **QCM** : `("web", "La question ?", "La bonne réponse", ["Leurre 1", "Leurre 2", "Leurre 3"], "Explication ou None")`
   - **Vrai/faux** : `("web", "L'affirmation.", True, "Explication ou None")`
   - **Table** (dans `pools.py` ou `glossaire.py`) : une ligne `(clé, valeur, explication)` génère une question,
     et sa question inverse si le pool a un modèle `retour`. Les leurres viennent des autres lignes du pool.
3. Reconstruire : `python build.py` (le script refuse les doublons et les leurres invalides).
4. Republier `grimoire-quiz.html` sur le même lien (demander à Yanfil).

Codes de thème : `lin` Linux, `win` Windows & AD, `cli` Ligne de commande, `net` Réseau, `cld` Cloud,
`cry` Cryptographie, `exp` Exploitation, `web` Web, `owa` OWASP, `def` Défense & SOC,
`sol` Pare-feu/IDS/scans, `mal` Malware, `pri` Principes.

Le texte entre accents graves (`` `commande` ``) s'affiche comme du code.
