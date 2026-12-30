"""Tabla v2 (30-12-2026): la v1, que no se toca, más seis valores. Es edición, no prueba.
De dónde sale cada uno: el descifrado de la época de esta carta (1401,137) y el margen de la carta de 1-7-1571 (1401,142)."""
import tabla_v1 as V1
from tabla_v1 import ANULA

EPOCA = {"{cor}": "[franceses]", "{cur*}": "[francia]", "80=": "[duque de florencia]", "96=": "[rey de francia]", "93=": "[reyno]", "{li}": "[V. M.d]"}
CARTA_142 = {"62=": "[negocio]", "23'": "fra"}
MAS = {**EPOCA, **CARTA_142}


def leer(gs):
    o = []
    for g in gs:
        if g in ANULA: o[-1] = "·"
        elif g in MAS: o.append(MAS[g])
        else: o += V1.leer([g])
    return o
