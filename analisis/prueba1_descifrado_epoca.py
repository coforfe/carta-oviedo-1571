"""Prueba 1. La tabla v1 (cerrada en f7f50db, sin conocer el descifrado) frente al descifrado de la época (1401,137).
Medida: parecido de letras (difflib) entre la lectura y el descifrado, sin espacios ni signos sin valor.
Control: 1.000 tablas con las consonantes de la regla y las vocales de las marcas barajadas. Refutaría: que alguna barajada se acerque.
Uso: python3 -I analisis/prueba1_descifrado_epoca.py ."""
import sys, re, random, unicodedata, difflib, json, pathlib
R = pathlib.Path(sys.argv[1]).resolve(); sys.dont_write_bytecode = True; sys.path.insert(0, str(R / "analisis"))
import tabla_v1 as T
SEED = 20420001


def norm(s):
    s = re.sub(r"\bq\b", "que", s.lower().replace("ñ", "n")).replace("her.no", "hermano").replace(" 25 ", " veynte y cinco ")
    s = "".join(c for c in unicodedata.normalize("NFD", s) if not unicodedata.combining(c))
    return re.sub(r"[^a-z]", "", s.replace("v", "u").replace("j", "i"))


epoca = [l for l in (R / "transcripcion/descifrado_epoca_1401_137.txt").read_text().splitlines() if l[:1] != "#"]
EPOCA = norm(" ".join(epoca[:-1]))
signos = []
for l in (R / "transcripcion/copia_v1.txt").read_text().splitlines():
    if l[:1] == "#": continue
    signos += [g for g in re.findall(r"\{[^}]*\}\??|\S+", l[5:]) if g != "/" and not g.startswith("{Guarde")]
par = lambda: difflib.SequenceMatcher(None, norm(" ".join(x for x in T.leer(signos) if not x.startswith(("<", "{", "[")))), EPOCA, autojunk=False).ratio()
real = par(); az = random.Random(SEED); base = {n: dict(getattr(T, n)) for n in ("REGLA", "VOC", "VOCALES", "GRUPOS")}; ctrl = []
for _ in range(1000):
    for n, d in base.items():
        k = sorted(d); v = [d[x] for x in k]; az.shuffle(v); getattr(T, n).clear(); getattr(T, n).update(zip(k, v))
    ctrl.append(par())
for n, d in base.items(): getattr(T, n).clear(); getattr(T, n).update(d)
ctrl.sort()
sal = dict(semilla=SEED, signos=len(signos), letras_epoca=len(EPOCA), parecido=round(real, 4), mejor_barajada=round(ctrl[-1], 4), mediana_barajadas=round(ctrl[500], 4), p=(1 + sum(c >= real for c in ctrl)) / 1001)
(R / "resultados/prueba1_descifrado_epoca.json").write_text(json.dumps(sal, ensure_ascii=False, indent=1)); print(sal)
a = norm(" ".join(x for x in T.leer(signos) if not x.startswith(("<", "{", "["))))
for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, EPOCA, autojunk=False).get_opcodes():
    if op != "equal": print(op, "|", a[max(0, i1 - 8):i1], "[", a[i1:i2], "] ->", "[", EPOCA[j1:j2], "]")
