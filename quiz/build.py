"""Construit grimoire-quiz.html à partir de app.template.html et de la banque (dossier banque/).

Formats acceptés dans chaque module de banque/ :
  QCM   = [(module, question, bonne_reponse, [leurre1, leurre2, leurre3], explication[, exemple]), ...]
  VF    = [(module, affirmation, True/False, explication[, exemple]), ...]
  POOLS = [dict(nom, module, aller, retour, lignes=[(cle, valeur, explication[, exemple][, module]), ...]), ...]
          aller  : modèle de question avec {k}  -> réponse = valeur  (leurres = autres valeurs du pool)
          retour : modèle avec {v} -> réponse = clé (None pour ne pas générer le sens retour)
          après l'explication, un élément égal à un code de module fixe le module de la ligne ;
          tout autre élément est l'exemple (ligne(s) de commande affichée(s) en bloc de code).
Les identifiants (SID) sont dérivés du texte : la progression survit aux reconstructions.
Le script échoue si une question est invalide ou si une salle du parcours est sous-représentée.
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
    "py": "Python",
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
    "banque.pools_systemes",
    "banque.pools_reseau",
    "banque.pools_web_crypto",
    "banque.pools_defense",
    "banque.glossaire",
    "banque.qcm_systemes",
    "banque.qcm_reseau",
    "banque.qcm_crypto_exp",
    "banque.qcm_web",
    "banque.qcm_defense",
    "banque.qcm_salles",
    "banque.vf",
    "banque.python_bases",
    "banque.pools_calcul",
    "banque.qcm_scenarios",
    "banque.qcm_web_jr",
    "banque.qcm_plus",
]

# Compléments d'explication appliqués aux lignes qui n'en ont pas.
MODULES_EXPLICATIONS = ["banque.explications", "banque.explications_outils"]

# Chaque salle de Cyber Security 101 et les mots qui signalent ses questions (insensible à la casse).
SEUIL = 6
COUVERTURE = [
    ("Offensive Security Intro", ["test d'intrusion", "red team", "gobuster"]),
    ("Defensive Security Intro", ["blue team", "threat intelligence", "ioc", "sécurité défensive"]),
    ("Search Skills", ["nvd", "virustotal", "opérateur de recherche", "site:", "`man", "github", "source fiable"]),
    ("Linux Fundamentals Part 1", ["`pwd`", "`ls", "`cd`", "`find", "`grep", "&&", ">>"]),
    ("Linux Fundamentals Part 2", ["ssh", "chmod", "permission", "/etc", "/tmp", "`su`"]),
    ("Linux Fundamentals Part 3", ["nano", "wget", "scp", "systemctl", "cron", "apt", "/var/log"]),
    ("Windows Fundamentals 1", ["ntfs", "system32", "uac", "gestionnaire des tâches", "lusrmgr", "panneau de configuration"]),
    ("Windows Fundamentals 2", ["msconfig", "compmgmt", "msinfo32", "resmon", "regedit", "registre"]),
    ("Windows Fundamentals 3", ["windows update", "bitlocker", "tpm", "shadow", "defender", "smartscreen"]),
    ("Active Directory Basics", ["active directory", "contrôleur de domaine", "gpo", "kerberos", "ntlm", "forêt"]),
    ("Windows Command Line", ["systeminfo", "ipconfig", "netstat", "tasklist", "taskkill", "`dir`"]),
    ("Windows PowerShell", ["cmdlet", "get-", "where-object", "powershell"]),
    ("Linux Shells", ["shell", "shebang", "bash", "zsh", "script"]),
    ("Cloud Security Fundamentals", ["iaas", "paas", "saas", "iam", "responsabilité partagée", "métadonnées"]),
    ("Networking Concepts", ["osi", "tcp/ip", "udp", "encapsulation", "sous-réseau", "/24"]),
    ("Networking Essentials", ["dhcp", "arp", "icmp", "routage", "nat", "ospf"]),
    ("Networking Core Protocols", ["dns", "whois", "ftp", "smtp", "pop3", "imap"]),
    ("Networking Secure Protocols", ["tls", "https", "sftp", "ftps", "vpn"]),
    ("Wireshark: The Basics", ["wireshark"]),
    ("Tcpdump: The Basics", ["tcpdump"]),
    ("Nmap: The Basics", ["nmap"]),
    ("TShark Challenge I", ["tshark"]),
    ("Cryptography Basics", ["symétrique", "xor", "modulo", "césar", "aes"]),
    ("Public Key Cryptography Basics", ["rsa", "diffie-hellman", "clé publique", "certificat", "gpg"]),
    ("Hashing Basics", ["hach", "empreinte", "sel", "collision", "md5"]),
    ("John the Ripper: The Basics", ["john", "unshadow", "2john"]),
    ("Moniker Link (CVE-2024-21413)", ["moniker", "outlook"]),
    ("Metasploit: Introduction", ["msfconsole", "metasploit", "rhosts", "charge utile"]),
    ("Metasploit: Exploitation", ["db_nmap", "msfvenom", "metasploit"]),
    ("Metasploit: Meterpreter", ["meterpreter"]),
    ("Blue", ["eternalblue", "ms17-010", "smbv1"]),
    ("Web Application Basics", ["url", "code de statut", "en-tête", "cookie", "http"]),
    ("JavaScript Essentials", ["javascript"]),
    ("SQL Fundamentals", ["select", "insert", "update", "where", "crud"]),
    ("Burp Suite: The Basics", ["burp"]),
    ("Hydra", ["hydra"]),
    ("Gobuster: The Basics", ["gobuster"]),
    ("Shells Overview", ["reverse shell", "bind shell", "web shell", "nc -lvnp", "stabilis"]),
    ("SQLMap: The Basics", ["sqlmap"]),
    ("ToolsRus", ["nikto", "tomcat"]),
    ("SOC Fundamentals", ["soc", "faux positif", "5 w", "tri d"]),
    ("Digital Forensics Fundamentals", ["forensique", "chaîne de possession", "volatilité", "bloqueur", "exiftool"]),
    ("Incident Response Fundamentals", ["picerl", "confinement", "éradication", "playbook", "runbook"]),
    ("Logs Fundamentals", ["event id", "journal", "apache"]),
    ("Introduction to SIEM", ["siem", "corrél", "normalis"]),
    ("Firewall Fundamentals", ["pare-feu", "stateful", "stateless", "ufw", "ngfw"]),
    ("IDS Fundamentals", ["ids", "ips", "signature", "anomalie"]),
    ("Vulnerability Scanner Overview", ["cve", "cvss", "nessus", "openvas"]),
    ("Snort Challenge - The Basics", ["snort"]),
    ("CyberChef: The Basics", ["cyberchef"]),
    ("CAPA: The Basics", ["capa", "mbc", "maec"]),
    ("REMnux: Getting Started", ["remnux", "inetsim", "oledump"]),
    ("FlareVM: Arsenal of Tools", ["flarevm", "pestudio", "process monitor", "process explorer", "floss"]),
    ("Security Principles", ["cia", "dad", "bell-lapadula", "biba", "19249", "zero trust"]),
    ("Careers in Cyber", ["métier", "carrière", "pentester", "grc", "analyste"]),
    ("OWASP Top 10 2025 : IAAA Failures", ["contrôle d'accès", "iaaa", "authentification"]),
    ("OWASP Top 10 2025 : Application Design Flaws", ["mauvaise configuration", "chaîne d'approvisionnement", "conception non sécurisée"]),
    ("OWASP Top 10 2025 : Insecure Data Handling", ["injection", "cryptographiques", "intégrité"]),
    ("Python Basics", ["python"]),
    ("Training Impact on Teams", ["formation", "sensibilisation", "simulation d'hameçonnage"]),
]

items, ids, erreurs = [], set(), []


def sid(texte):
    n = int(hashlib.sha1(texte.encode("utf-8")).hexdigest()[:8], 16) % 8_999_999 + 1_000_000
    while n in ids:
        n += 1
    ids.add(n)
    return n


def ajoute(mod, typ, q, a, w=None, p=None, x=None, e=None):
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
    if e:
        it["e"] = e
    items.append(it)


EXPL, EXPL_QCM = {}, {}
for nom in MODULES_EXPLICATIONS:
    m = importlib.import_module(nom)
    EXPL.update(getattr(m, "EXPL", {}))
    EXPL_QCM.update(getattr(m, "EXPL_QCM", {}))
utilisees = set()

vus = set()
for nom in MODULES_BANQUE:
    m = importlib.import_module(nom)
    for row in getattr(m, "QCM", []):
        mod, q, a, w, x = row[:5]
        e = row[5] if len(row) > 5 else None
        if (q, a) in vus:
            erreurs.append(f"doublon QCM : {q[:60]}")
            continue
        vus.add((q, a))
        if len(w) != 3 or len(set(w)) != 3 or a in w:
            erreurs.append(f"leurres invalides : {q[:60]}")
            continue
        if not x and q in EXPL_QCM:
            x = EXPL_QCM[q]
            utilisees.add(q)
        ajoute(mod, "q", q, a, w=list(w), x=x, e=e)
    for row in getattr(m, "VF", []):
        mod, s, v, x = row[:4]
        e = row[4] if len(row) > 4 else None
        if (s, v) in vus:
            erreurs.append(f"doublon VF : {s[:60]}")
            continue
        vus.add((s, v))
        ajoute(mod, "v", s, bool(v), x=x, e=e)
    for pool in getattr(m, "POOLS", []):
        lignes = pool["lignes"]
        if pool.get("retour") and len(set(l[0] for l in lignes)) != len(lignes):
            erreurs.append(f"pool {pool['nom']} : clés non uniques, sens retour impossible")
        if len(set(l[1] for l in lignes)) < 4:
            erreurs.append(f"pool {pool['nom']} : moins de 4 réponses distinctes")
        for ligne in lignes:
            k, v, x = ligne[0], ligne[1], ligne[2]
            mod, e = pool["module"], None
            for extra in ligne[3:]:
                if extra in MODS:
                    mod = extra
                elif extra:
                    e = extra
            if not x and (pool["nom"], k) in EXPL:
                x = EXPL[(pool["nom"], k)]
                utilisees.add((pool["nom"], k))
            ajoute(mod, "q", pool["aller"].format(k=k, v=v), v, p=pool["nom"] + ":a", x=x, e=e)
            if pool.get("retour"):
                ajoute(mod, "q", pool["retour"].format(k=k, v=v), k, p=pool["nom"] + ":r", x=x, e=e)

# Toute question doit avoir une explication ; tout complément doit servir.
for it in items:
    if not it.get("x"):
        erreurs.append(f"sans explication : {str(it['q'])[:70]}")
for cle in list(EXPL) + list(EXPL_QCM):
    if cle not in utilisees:
        erreurs.append(f"complément d'explication inutilisé : {cle}")

# Contrôle de couverture salle par salle.
textes = [" ".join(str(it.get(c, "")) for c in ("q", "a", "x", "e")).lower() for it in items]
couverture = []
for salle, mots in COUVERTURE:
    n = sum(1 for t in textes if any(mot in t for mot in mots))
    couverture.append((salle, n))
    if n < SEUIL:
        erreurs.append(f"salle sous-représentée : {salle} ({n} question(s), seuil {SEUIL})")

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
avec_x = sum(1 for it in items if it.get("x"))
avec_e = sum(1 for it in items if it.get("e"))
print(f"{len(items)} questions · {avec_x} avec explication · {avec_e} avec exemple")
for k, lib in MODS.items():
    print(f"  {lib:<22} {par_mod.get(k, 0)}")
print(f"Couverture : {len(COUVERTURE)} salles, toutes au-dessus du seuil de {SEUIL} questions")
for salle, n in sorted(couverture, key=lambda c: c[1])[:8]:
    print(f"  (les moins couvertes) {salle:<44} {n}")
print(f"taille : {(ICI / 'grimoire-quiz.html').stat().st_size // 1024} Ko")
