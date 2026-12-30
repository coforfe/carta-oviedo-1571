"""Tabla v3 (30-12-2026): la v2, que no se toca, más un signo que en las copias anteriores estaba tomado por un 9. Es edición, no prueba.
«q» con el pie recto y un punto encima: ñi. Sale una sola vez, en «compañía» (1.03); lo piden el sentido y el descifrado de la época. Que sin punto valga ñ es inferido."""
import tabla_v1 as V1, tabla_v2 as V2
from tabla_v1 import ANULA

MAS = {**V2.MAS, "q*": "ñi"}


def leer(gs):
    o = []
    for g in gs:
        if g in ANULA: o[-1] = "·"
        elif g in MAS: o.append(MAS[g])
        else: o += V1.leer([g])
    return o
