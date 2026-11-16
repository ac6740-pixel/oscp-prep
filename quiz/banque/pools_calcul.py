# Questions de calcul, générées : sous-réseaux, binaire, hexadécimal, permissions.


def _fr(n):
    return f"{n:,}".replace(",", " ")


def _masque(prefixe):
    bits = (0xFFFFFFFF << (32 - prefixe)) & 0xFFFFFFFF
    return ".".join(str((bits >> d) & 255) for d in (24, 16, 8, 0))


def _perm(chiffres):
    lettres = ""
    for c in chiffres:
        v = int(c)
        lettres += ("r" if v & 4 else "-") + ("w" if v & 2 else "-") + ("x" if v & 1 else "-")
    return lettres


_prefixes = [8, 16, 20, 22, 23, 24, 25, 26, 27, 28, 29, 30]
_binaires = [1, 2, 5, 8, 10, 15, 16, 32, 64, 100, 127, 128, 168, 192, 224, 240, 254, 255]
_hexas = [10, 15, 16, 26, 31, 32, 65, 80, 97, 100, 127, 128, 192, 255]
_chmods = ["777", "775", "755", "750", "700", "664", "644", "640", "600", "555", "444", "400"]

_cidr_hosts = []
for p in _prefixes:
    bits_hote = 32 - p
    total = 2 ** bits_hote
    _cidr_hosts.append((
        f"/{p}", _fr(total - 2),
        f"Il reste {bits_hote} bits pour les hôtes : 2^{bits_hote} = {_fr(total)} adresses, moins l'adresse du réseau et celle de diffusion.",
        f"2^(32 - {p}) - 2 = {_fr(total)} - 2 = {_fr(total - 2)}",
    ))

_cidr_mask = []
for p in _prefixes:
    _cidr_mask.append((
        f"/{p}", _masque(p),
        f"Le préfixe compte les bits à 1 du masque, en partant de la gauche : {p} bits à 1, puis {32 - p} bits à 0. Chaque octet plein vaut 255.",
        f"/{p} = " + ".".join(format(int(o), "08b") for o in _masque(p).split(".")),
    ))

_bin_dec = []
for n in _binaires:
    b = format(n, "08b")
    poids = [128, 64, 32, 16, 8, 4, 2, 1]
    termes = [str(w) for w, bit in zip(poids, b) if bit == "1"]
    _bin_dec.append((
        b, str(n),
        "On additionne le poids de chaque bit à 1. Les poids, de gauche à droite : 128, 64, 32, 16, 8, 4, 2, 1.",
        f"{b} = " + " + ".join(termes) + f" = {n}",
    ))

_hex_dec = []
for n in _hexas:
    h = format(n, "02X")
    haut, bas = n // 16, n % 16
    _hex_dec.append((
        f"0x{h}", str(n),
        "En hexadécimal, chaque chiffre vaut de 0 à 15 (A = 10, B = 11, C = 12, D = 13, E = 14, F = 15). Le chiffre de gauche se multiplie par 16.",
        f"0x{h} = {haut} × 16 + {bas} = {n}",
    ))

_chmod = []
for c in _chmods:
    _chmod.append((
        _perm(c), c,
        "On additionne par bloc de trois lettres : r = 4, w = 2, x = 1. Le premier chiffre est pour le propriétaire, le deuxième pour le groupe, le troisième pour les autres.",
        f"{_perm(c)[:3]} = {c[0]}   {_perm(c)[3:6]} = {c[1]}   {_perm(c)[6:]} = {c[2]}\n$ chmod {c} fichier",
    ))

POOLS = [
    dict(nom="cidr-hosts", module="net",
         aller="Combien d'adresses d'hôte utilisables contient un réseau en {k} ?",
         retour=None, lignes=_cidr_hosts),
    dict(nom="cidr-mask", module="net",
         aller="Quel masque de sous-réseau correspond au préfixe {k} ?",
         retour="Quel préfixe CIDR correspond au masque de sous-réseau {v} ?", lignes=_cidr_mask),
    dict(nom="bin-dec", module="net",
         aller="Combien vaut l'octet binaire {k} en décimal ?",
         retour="Comment s'écrit le nombre décimal {v} en binaire, sur 8 bits ?", lignes=_bin_dec),
    dict(nom="hex-dec", module="cry",
         aller="Combien vaut le nombre hexadécimal {k} en décimal ?",
         retour="Comment s'écrit le nombre décimal {v} en hexadécimal ?", lignes=_hex_dec),
    dict(nom="chmod-num", module="lin",
         aller="Quelle valeur numérique correspond aux permissions `{k}` ?",
         retour="Quelles permissions donne la commande `chmod {v}` ?", lignes=_chmod),
]

QCM = [
    ("net", "L'adresse 192.168.1.130/25 appartient à quel réseau ?", "192.168.1.128", ["192.168.1.0", "192.168.1.130", "192.168.1.255"],
     "Un /25 coupe le dernier octet en deux blocs de 128 adresses : 0 à 127, et 128 à 255. 130 tombe dans le second bloc.", "/25 → blocs de 128 :  .0 - .127   |   .128 - .255"),
    ("net", "Quelle est l'adresse de diffusion (broadcast) du réseau 192.168.1.0/24 ?", "192.168.1.255", ["192.168.1.0", "192.168.1.254", "192.168.255.255"],
     "L'adresse de diffusion est la dernière du réseau, celle où tous les bits d'hôte sont à 1. La première (.0) est l'adresse du réseau lui-même.", None),
    ("net", "Combien de sous-réseaux /26 tiennent dans un /24 ?", "4", ["2", "8", "26"],
     "On passe de 24 à 26, soit 2 bits de plus pour le réseau : 2^2 = 4 sous-réseaux de 64 adresses chacun.", ".0 - .63   |   .64 - .127   |   .128 - .191   |   .192 - .255"),
    ("net", "Deux machines en 10.0.1.5/24 et 10.0.2.5/24 peuvent-elles se parler directement ?", "Non, elles sont dans deux réseaux différents : il faut un routeur", ["Oui, elles ont le même premier octet", "Oui, elles ont le même masque", "Non, car ce sont des adresses publiques"],
     "Avec un /24, les trois premiers octets désignent le réseau : 10.0.1 et 10.0.2 sont deux réseaux distincts.", None),
    ("net", "Pour relier seulement deux routeurs entre eux, quel préfixe gaspille le moins d'adresses ?", "/30", ["/24", "/28", "/8"],
     "Un /30 offre exactement 2 adresses utilisables : une pour chaque routeur.", None),
    ("cry", "Combien de valeurs différentes peut prendre un octet (8 bits) ?", "256", ["8", "128", "255"],
     "2^8 = 256 valeurs, de 0 à 255. C'est pourquoi chaque nombre d'une adresse IPv4 va de 0 à 255.", None),
    ("cry", "Combien de bits représente un seul chiffre hexadécimal ?", "4", ["2", "8", "16"],
     "Un chiffre hexadécimal va de 0 à F, soit 16 valeurs = 2^4. Deux chiffres hexadécimaux font donc un octet.", "F = 1111     A5 = 1010 0101"),
    ("cry", "Une empreinte MD5 fait 32 caractères hexadécimaux. Combien de bits cela représente-t-il ?", "128", ["32", "64", "256"],
     "Chaque caractère hexadécimal porte 4 bits : 32 × 4 = 128 bits. De même, SHA-256 fait 64 caractères, soit 256 bits.", None),
    ("lin", "Que fait `chmod u+x script.sh` ?", "Il ajoute le droit d'exécution au propriétaire seulement", ["Il donne tous les droits à tout le monde", "Il retire le droit d'exécution", "Il change le propriétaire du fichier"],
     "Notation symbolique : u = propriétaire, g = groupe, o = autres, a = tous ; `+` ajoute, `-` retire ; r, w, x sont les droits.", "$ chmod u+x script.sh\n$ chmod go-w rapport.txt   # retire l'écriture au groupe et aux autres"),
    ("lin", "Un fichier est en 640. Que peut faire un utilisateur qui n'est ni le propriétaire ni dans le groupe ?", "Rien du tout", ["Le lire", "Le lire et l'écrire", "L'exécuter"],
     "6 = lecture et écriture pour le propriétaire, 4 = lecture pour le groupe, 0 = aucun droit pour les autres.", None),
]
