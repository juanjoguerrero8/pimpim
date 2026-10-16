"""Genera el wordmark pimpim A3.1 (grotesca cálida) como SVG estático.

Misma construcción que las hojas de exploración: letras por parámetros,
superelipses para curvas, un único path con relleno nonzero.
"""
import math
import sys
from pathlib import Path

def weight_params(w, k):
    """Peso Negra y demás: compensa anchura, espaciado, contraste y punto (hoja de pesos)."""
    dw = w - 76
    return dict(H=500, w=w, wt=round(w * k), n=2.9, M=780 + 2.4 * dw, BW=470 + 1.4 * dw,
                arch=270 + 0.3 * dw, D=200, o=10 if dw else 6, dotR=0.58 - 0.0006 * dw,
                gap=58 - 0.25 * dw, sS=74 + 0.5 * dw, sR=58 + 0.4 * dw, pStem=0.5)


NEGRA = weight_params(114, 0.78)
P = dict(NEGRA)


def se_pts(cx, cy, a, b, n, t0, t1, steps=72):
    pts = []
    for k in range(steps + 1):
        t = t0 + (t1 - t0) * k / steps
        c, s = math.cos(t), math.sin(t)
        x = cx + a * math.copysign(abs(c) ** (2 / n), c)
        y = cy + b * math.copysign(abs(s) ** (2 / n), s)
        pts.append((x, y))
    return pts


def rect(x, y0, w, y1):
    return [(x, y0), (x + w, y0), (x + w, y1), (x, y1)]


def letter_p(x):
    H, w, wt, n, BW, o, D = P["H"], P["w"], P["wt"], P["n"], P["BW"], P["o"], P["D"]
    cx, cy, ao, bo = x + BW / 2, H / 2, BW / 2, H / 2 + o
    contours = [rect(x, -D, w, H * P["pStem"]),
                se_pts(cx, cy, ao, bo, n, 0, 2 * math.pi, 160),
                se_pts(cx, cy, ao - w, bo - wt, n, 2 * math.pi, 0, 160)]
    return contours, BW


def letter_i(x):
    H, w = P["H"], P["w"]
    r = w * P["dotR"]
    cy, cx = H + P["gap"] + r, x + w / 2
    return [rect(x, 0, w, H), se_pts(cx, cy, r, r, 4, 0, 2 * math.pi, 64)], w


def letter_m(x):
    H, w, wt, n, M, arch, o = P["H"], P["w"], P["wt"], P["n"], P["M"], P["arch"], P["o"]
    xm = x + 0.5 * (M - w)
    cy = H + o - arch
    a = (M + w) / 4
    contours = [rect(x, 0, w, H), rect(xm, 0, w, cy), rect(x + M - w, 0, w, cy)]
    for cx in (x + a, xm + a):
        contours.append(se_pts(cx, cy, a, arch, n, 0, math.pi)
                        + se_pts(cx, cy, a - w, arch - wt, n, math.pi, 0))
    return contours, M


def half(x0):
    contours, x = [], x0
    c, wd = letter_p(x); contours += c; x += wd + P["sR"]
    c, wd = letter_i(x); contours += c; x += wd + P["sS"]
    c, wd = letter_m(x); contours += c; x += wd
    return contours, x - x0


def build():
    c1, w1 = half(0)
    c2, _ = half(w1 + P["sS"])
    return c1 + c2


def to_svg(contours, fill, label="pimpim"):
    xs = [p[0] for c in contours for p in c]
    ys = [p[1] for c in contours for p in c]
    minx, maxx, miny, maxy = min(xs), max(xs), min(ys), max(ys)
    fmt = lambda v: f"{v:.1f}".rstrip("0").rstrip(".")
    d = " ".join(
        "M" + " L".join(f"{fmt(x - minx)} {fmt(maxy - y)}" for x, y in c) + " Z"
        for c in contours)
    w, h = maxx - minx, maxy - miny
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {fmt(w)} {fmt(h)}" '
            f'width="{fmt(w / 10)}" height="{fmt(h / 10)}" role="img" aria-label="{label}">\n'
            f'  <title>{label}</title>\n'
            f'  <path fill="{fill}" fill-rule="nonzero" d="{d}"/>\n</svg>\n'), (w, h)


if __name__ == "__main__":
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    variants = (
        ("pimpim-a31-negro.svg", "#000000", {}),
        # Negativo: el blanco sobre negro engorda a la vista; trazo un 4 % más fino.
        ("pimpim-a31-blanco.svg", "#ffffff", {"w": NEGRA["w"] * 0.96, "wt": NEGRA["wt"] * 0.96}),
        # Versión pequeña (por debajo de unos 48 px): un 12 % más de espacio entre letras.
        ("pimpim-a31-pequeno-negro.svg", "#000000", {"sS": NEGRA["sS"] * 1.12, "sR": NEGRA["sR"] * 1.12}),
    )
    for name, fill, over in variants:
        P.clear(); P.update(NEGRA); P.update(over)
        svg, (w, h) = to_svg(build(), fill)
        (out / name).write_text(svg, encoding="utf-8")
        print(f"{name}: {w:.1f} x {h:.1f}, proporcion {w / h:.4f}")
