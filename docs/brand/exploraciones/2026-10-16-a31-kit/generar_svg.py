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


# --- Dos puntos ---------------------------------------------------------------
# Los puntos de las dos i, acercados para caber en un cuadrado (decisión del 2026-10-17).

def dot_size():
    return NEGRA["w"] * NEGRA["dotR"]


def dots_contours(r, gap, cx=0.0, cy=0.0):
    off = r + gap / 2
    return [se_pts(cx - off, cy, r, r, 4, 0, 2 * math.pi, 64),
            se_pts(cx + off, cy, r, r, 4, 0, 2 * math.pi, 64)]


def path_d(contours, flip_y=True, dx=0.0, dy=0.0):
    fmt = lambda v: f"{v:.1f}".rstrip("0").rstrip(".")
    sy = -1 if flip_y else 1
    return " ".join("M" + " L".join(f"{fmt(x + dx)} {fmt(sy * y + dy)}" for x, y in c) + " Z"
                    for c in contours)


def favicon_svg(size=512, radius=0.18, fit=0.62):
    r = fit * size / 4.9
    d = path_d(dots_contours(r, 0.9 * r), flip_y=True, dx=size / 2, dy=size / 2)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size} {size}" role="img" aria-label="pimpim">\n'
            f'  <title>pimpim</title>\n'
            f'  <rect width="{size}" height="{size}" rx="{size * radius:.0f}" fill="#000000"/>\n'
            f'  <path fill="#ffffff" d="{d}"/>\n</svg>\n')


def favicon_pngs(out, sizes=(16, 32, 48, 180, 512)):
    """Requiere Pillow. Dibuja a 8x y reduce para suavizar bordes."""
    from PIL import Image, ImageDraw
    images = {}
    for s in sizes:
        k = 8; S = s * k
        img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
        dr = ImageDraw.Draw(img)
        dr.rounded_rectangle([0, 0, S - 1, S - 1], radius=int(S * 0.18), fill=(0, 0, 0, 255))
        r = 0.62 * S / 4.9
        for c in dots_contours(r, 0.9 * r, S / 2, S / 2):
            dr.polygon([(x, y) for x, y in c], fill=(255, 255, 255, 255))
        img = img.resize((s, s), Image.LANCZOS)
        img.save(out / f"favicon-{s}.png")
        images[s] = img
    images[48].save(out / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])


def apertura_svg():
    """Animación de apertura: los dos puntos se encienden, después suben las letras."""
    P.clear(); P.update(WHITE)
    body, dots = [], []
    c1, w1 = half(0)
    c2, _ = half(w1 + P["sS"])
    for c in c1 + c2:
        # El punto de cada i es el único contorno que empieza por encima de la altura de x.
        (dots if min(y for _, y in c) > P["H"] else body).append(c)
    xs = [x for c in body + dots for x, _ in c]; ys = [y for c in body + dots for _, y in c]
    minx, maxx, miny, maxy = min(xs), max(xs), min(ys), max(ys)
    W, Hh = maxx - minx, maxy - miny
    vw, vh = W * 1.7, W * 1.7 * 9 / 16
    dx, dy = (vw - W) / 2 - minx, (vh - Hh) / 2 + maxy
    css = """
    .d1, .d2, .body { transform-box: fill-box; }
    .d1, .d2 { transform-origin: 50% 50%; animation: pim 3.2s ease-out infinite; }
    .d2 { animation-delay: .24s; }
    .body { transform-origin: 50% 100%; animation: rise 3.2s cubic-bezier(.2,.9,.25,1) infinite; }
    @keyframes pim { 0% { opacity: 0; transform: scale(.2); } 10% { opacity: 1; transform: scale(1.5); } 18% { transform: scale(.9); } 24%, 86% { opacity: 1; transform: scale(1); } 100% { opacity: 0; } }
    @keyframes rise { 0%, 18% { opacity: 0; transform: translateY(18%); } 36%, 86% { opacity: 1; transform: translateY(0); } 100% { opacity: 0; } }
    @media (prefers-reduced-motion: reduce) { .d1, .d2, .body { animation: none; } }
    """
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {vw:.0f} {vh:.0f}" role="img" aria-label="pimpim">\n'
            f'  <title>pimpim · apertura</title>\n  <style>{css}</style>\n'
            f'  <rect width="100%" height="100%" fill="#000000"/>\n'
            f'  <path class="body" fill="#ffffff" d="{path_d(body, True, dx, dy)}"/>\n'
            f'  <path class="d1" fill="#ffffff" d="{path_d([dots[0]], True, dx, dy)}"/>\n'
            f'  <path class="d2" fill="#ffffff" d="{path_d([dots[1]], True, dx, dy)}"/>\n</svg>\n')


WHITE = dict(NEGRA, w=NEGRA["w"] * 0.96, wt=NEGRA["wt"] * 0.96)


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
    r = dot_size()
    for name, fill in (("pimpim-dos-puntos-negro.svg", "#000000"), ("pimpim-dos-puntos-blanco.svg", "#ffffff")):
        svg, _ = to_svg(dots_contours(r, 0.9 * r), fill, label="pimpim · dos puntos")
        (out / name).write_text(svg, encoding="utf-8")
        print(name)
    (out / "favicon.svg").write_text(favicon_svg(), encoding="utf-8")
    (out / "pimpim-apertura.svg").write_text(apertura_svg(), encoding="utf-8")
    try:
        favicon_pngs(out)
        print("favicon PNG e ICO generados")
    except ImportError:
        print("Pillow no disponible: no se generan los PNG")
