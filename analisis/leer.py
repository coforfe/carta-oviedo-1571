"""Lectura por signos de una copia con la tabla v2, y recuento. Uso: python3 -I analisis/leer.py . transcripcion/copia_v2.txt"""
import sys, re, pathlib
R = pathlib.Path(sys.argv[1]).resolve(); sys.dont_write_bytecode = True; sys.path.insert(0, str(R / "analisis"))
import tabla_v1 as V1, tabla_v2 as T
n = dict(signos=0, tabla_v1=0, de_la_epoca=0, anulados=0, sin_leer=0)
for l in (R / sys.argv[2]).read_text().splitlines():
    if l[:1] == "#": continue
    gs = re.findall(r"\{[^}]*\}|\S+", l[5:]); print(l[:4], " ".join(T.leer(gs)))
    for g in gs:
        if g == "/" or g.startswith("{Guarde"): continue
        if g in V1.ANULA: n["anulados"] += 1; continue
        n["signos"] += 1; v = T.leer([g])[0]
        n["sin_leer" if v.startswith("<") else "de_la_epoca" if g in T.MAS and g not in ("96=", "93=") else "tabla_v1"] += 1
print(n)
