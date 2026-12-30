"""Dibujo de «cartas» (renglón 1.01) para los README. Formas esquemáticas, no calcadas. Uso: python3 -I analisis/dibujo_cifra.py ."""
import sys, pathlib
R = pathlib.Path(sys.argv[1]); (R / "docs/img").mkdir(parents=True, exist_ok=True)
SIG = [("3", "c", "ca"), ("13", "r", "r"), ("15", "t", "ta"), ("14", "s", "s")]
for nom, enc, sola, alt in (("silabas", "trazo encima = a", "sin marca", "3 13 15 14: ca r ta s"), ("syllables", "stroke above = a", "no mark", "3 13 15 14: ca r ta s")):
    g = []
    for i, (n, c, v) in enumerate(SIG):
        x = 96 + 152 * i; m = len(v) > 1
        g.append(f'<text x="{x}" y="112" font-size="54" fill="#1f3a5f">{n}</text>' + (f'<line x1="{x+8}" y1="62" x2="{x+18}" y2="42" stroke="#b3541e" stroke-width="4" stroke-linecap="round"/>' if m else "")
                 + f'<text x="{x}" y="172" font-size="16" fill="#1f3a5f">{n} = {c}</text><text x="{x}" y="194" font-size="16" fill="#b3541e">{enc if m else sola}</text><text x="{x}" y="242" font-size="34" fill="#111">{v}</text>')
    (R / f"docs/img/{nom}.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 648 270" width="648" height="270" font-family="Georgia, \'Times New Roman\', serif" role="img" aria-label="{alt}">\n<rect width="648" height="270" rx="10" fill="#fbf7ee"/>\n<g text-anchor="middle">\n' + "\n".join(g) + "\n</g></svg>\n")
