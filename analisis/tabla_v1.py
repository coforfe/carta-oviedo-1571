"""Tabla v1 (30-12-2026). Se escribe después de leer de corrido la carta entera: es edición, no una tabla cerrada antes de una prueba.

De dónde sale la regla, solo del recuento de signos (sin palabras en claro):
  - el 12 lleva solo dos marcas (; quince veces, * dos): «que» y «qui». Luego ; = e y * = i.
  - contando hacia atrás y hacia delante en orden alfabético, 8 10 13 14 son l n r s, las consonantes que cierran sílaba, y son justo las que van sin marca.
  - las otras marcas, por frecuencia: ' = a, + = o, p = u.
Lo demás (vocales sueltas, grupos, palabras) sale del sentido."""
import re

REGLA = {"2": "b", "3": "c", "4": "d", "6": "g", "7": "h", "8": "l", "9": "m", "10": "n", "11": "p", "12": "qu", "13": "r", "14": "s", "15": "t"}
VOC = {";": "e", "*": "i", "'": "a", "+": "o", "p": "u", "": ""}
VOCALES = {"17": "a", "18": "a", "19": "a", "20": "e", "23": "i", "24": "i", "26": "o", "27": "o", "A": "y", "E": "v"}   # sin marca
GRUPOS = {"16": "x", "18": "br", "19": "ch", "21": "cr", "25": "gr", "26": "pl", "28": "tr", "A": "y", "E": "v", "Z": "ll", "e": "rr", "t": "ss"}
SUELTOS = {"Np": "ju", "Mp": "ff", "16": "x", "Z": "ll"}
PALABRAS = {"80=": "[80]", "93=": "[93: reyno?]", "96=": "[96: rey de Francia?]"}
ANULA = {".N."}


def valor(g):
    g = g.rstrip("?")
    for d in (PALABRAS, SUELTOS, VOCALES):
        if g in d: return d[g]
    m = re.fullmatch(r"(\d+|[AEZet])([;*'+p]?)", g)
    if not m: return None
    c = GRUPOS.get(m[1]) if m[1] in GRUPOS else REGLA.get(m[1])
    return None if c is None else c + VOC[m[2]]


def leer(gs):
    o = []
    for g in gs:
        if g == "/" or g.startswith("{"): o.append(g)
        elif g in ANULA: o[-1] = "·"
        else:
            v = valor(g); o.append(f"<{g}>" if v is None else v)
    return o
