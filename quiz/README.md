# Grimoire Quiz

Appli de révision en mode jeu (QCM, vrai/faux, cartes à retourner, révision des erreurs) sur tout le
parcours Cyber Security 101, puis la suite. Pensée pour le téléphone : on l'ouvre quand on a 5 minutes.

- **En ligne :** https://claude.ai/artifact/AmhJa4p2H3VE5FjzA2UFEo (privé)
- **Progression :** répétition espacée (boîtes 0 à 5 ; une question est « maîtrisée » à la boîte 3),
  enregistrée sur l'appareil et synchronisée entre téléphone et PC dans un espace privé.

## Ajouter des questions

1. Ouvrir le fichier du thème dans `banque/` (ou en créer un et l'ajouter à `MODULES_BANQUE` dans `build.py`).
2. Ajouter une ligne (l'exemple, facultatif, s'affiche en bloc de code sous la réponse ; `\n` pour aller à la ligne) :
   - **QCM** : `("web", "La question ?", "La bonne réponse", ["Leurre 1", "Leurre 2", "Leurre 3"], "Explication ou None", "exemple de commande")`
   - **Vrai/faux** : `("web", "L'affirmation.", True, "Explication ou None", "exemple")`
   - **Table** (`pools_*.py`, `glossaire.py`) : une ligne `(clé, valeur, explication, exemple)` génère une question,
     et sa question inverse si le pool a un modèle `retour`. Les leurres viennent des autres lignes du pool.
   - Compléments ciblés par salle : `qcm_salles.py`.
3. Reconstruire : `python build.py`. Le script refuse les doublons, les leurres invalides, **toute question
   sans explication**, et toute salle du parcours qui tomberait sous 6 questions (liste `COUVERTURE`).
   Une ligne de table peut recevoir son explication à part, dans `explications.py` ou `explications_outils.py`.
4. Republier `grimoire-quiz.html` sur le même lien (demander à Yanfil).

Codes de thème : `lin` Linux, `win` Windows & AD, `cli` Ligne de commande, `py` Python, `net` Réseau, `cld` Cloud,
`cry` Cryptographie, `exp` Exploitation, `web` Web, `owa` OWASP, `def` Défense & SOC,
`sol` Pare-feu/IDS/scans, `mal` Malware, `pri` Principes.

Le texte entre accents graves (`` `commande` ``) s'affiche comme du code.
