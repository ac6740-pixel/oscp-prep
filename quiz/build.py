"""Construit grimoire-quiz.html à partir de app.template.html et de la banque (dossier banque/).

Formats acceptés dans chaque module de banque/ :
  QCM   = [(module, question, bonne_reponse, [leurre1, leurre2, leurre3], explication), ...]
  VF    = [(module, affirmation, True/False, explication), ...]
  POOLS = [dict(nom, module, aller, retour, lignes=[(cle, valeur, explication), ...]), ...]
          aller  : modèle de question avec {k}  -> réponse = valeur  (leurres = autres valeurs du pool)
          retour : modèle avec {v} -> réponse = clé (None pour ne pas générer le sens retour)
          une ligne peut porter un 4e élément : son propre module.
Les identifiants (SID) sont dérivés du texte : la progression survit aux reconstructions.
"""
import hashlib
import importlib
import json
import pathlib
import sys

ICI = pathlib.Path(__file__).parent
sys.path.insert(0, str(ICI))

MODS = {
    "lin": "Linux",
    "win": "Windows & AD",
    "cli": "Ligne de commande",
    "net": "Réseau",
    "cld": "Cloud",
    "cry": "Cryptographie",
    "exp": "Exploitation",
    "web": "Web",
    "owa": "OWASP",
    "def": "Défense & SOC",
    "sol": "Pare-feu, IDS, scans",
    "mal": "Malware",
    "pri": "Principes",
}

MODULES_BANQUE = [
    "banque.pools",
    "banque.glossaire",
    "banque.qcm_systemes",
    "banque.qcm_reseau",
    "banque.qcm_crypto_exp",
    "banque.qcm_web",
    "banque.qcm_defense",
    "banque.vf",
]

items, ids, erreurs = [], set(), []


def sid(texte):
    n = int(hashlib.sha1(texte.encode("utf-8")).hexdigest()[:8], 16) % 8_999_999 + 1_000_000
    while n in ids:
        n += 1
    ids.add(n)
    return n


def ajoute(mod, typ, q, a, w=None, p=None, x=None):
    if mod not in MODS:
        erreurs.append(f"module inconnu {mod!r} : {q[:60]}")
        return
    if typ == "q" and (not str(q).strip() or not str(a).strip()):
        erreurs.append(f"question ou réponse vide : {q[:60]}")
        return
    it = {"i": sid(mod + "|" + str(q) + "|" + str(a)), "m": mod, "t": typ, "q": q, "a": a}
    if w:
        it["w"] = w
    if p:
        it["p"] = p
    if x:
        it["x"] = x
    items.append(it)


vus = set()
for nom in MODULES_BANQUE:
    m = importlib.import_module(nom)
    for (mod, q, a, w, x) in getattr(m, "QCM", []):
        cle = (q, a)
        if cle in vus:
            erreurs.append(f"doublon QCM : {q[:60]}")
            continue
        vus.add(cle)
        if len(w) != 3 or len(set(w)) != 3 or a in w:
            erreurs.append(f"leurres invalides : {q[:60]}")
            continue
        ajoute(mod, "q", q, a, w=list(w), x=x)
    for (mod, s, v, x) in getattr(m, "VF", []):
        if (s, v) in vus:
            erreurs.append(f"doublon VF : {s[:60]}")
            continue
        vus.add((s, v))
        ajoute(mod, "v", s, bool(v), x=x)
    for pool in getattr(m, "POOLS", []):
        lignes = pool["lignes"]
        valeurs = [l[1] for l in lignes]
        if pool.get("retour") and len(set(l[0] for l in lignes)) != len(lignes):
            erreurs.append(f"pool {pool['nom']} : clés non uniques, sens retour impossible")
        if len(set(valeurs)) < 4:
            erreurs.append(f"pool {pool['nom']} : moins de 4 réponses distinctes")
        for ligne in lignes:
            k, v, x = ligne[0], ligne[1], ligne[2]
            mod = ligne[3] if len(ligne) > 3 else pool["module"]
            ajoute(mod, "q", pool["aller"].format(k=k, v=v), v, p=pool["nom"] + ":a", x=x)
            if pool.get("retour"):
                ajoute(mod, "q", pool["retour"].format(k=k, v=v), k, p=pool["nom"] + ":r", x=x)

if erreurs:
    print("ERREURS :")
    for e in erreurs:
        print(" -", e)
    sys.exit(1)

banque = {"mods": MODS, "items": items}
data = json.dumps(banque, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
gabarit = (ICI / "app.template.html").read_text(encoding="utf-8")
assert "/*__BANK__*/" in gabarit
(ICI / "grimoire-quiz.html").write_text(gabarit.replace("/*__BANK__*/", data), encoding="utf-8", newline="\n")

par_mod = {}
for it in items:
    par_mod[it["m"]] = par_mod.get(it["m"], 0) + 1
print(f"{len(items)} questions")
for k, lib in MODS.items():
    print(f"  {lib:<22} {par_mod.get(k, 0)}")
print(f"taille : {(ICI / 'grimoire-quiz.html').stat().st_size // 1024} Ko")
