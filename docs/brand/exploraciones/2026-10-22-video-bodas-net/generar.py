"""Prueba provisional del vídeo personalizado para solicitudes de Bodas.net.

Uso:
  python -I generar.py base  <salida>                    # escenas comunes + base.mp4 (una vez)
  python -I generar.py lead  <salida> <Nombre> <AAAA-MM-DD>  # intro personal + vídeo final

Lee guion.json de esta carpeta. Las fotos salen de assets/img del repositorio.
La fuente (Schibsted Grotesk, variable) debe estar en <salida>/fonts/SchibstedGrotesk-VF.ttf.
El audio es opcional: si existen <salida>/audio/musica.mp3, <salida>/audio/base_<id>.mp3 y
<salida>/audio/nombres/<clave>.mp3, se mezclan; si no, el vídeo sale sin ese audio.
"""
import json
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

AQUI = Path(__file__).resolve().parent
REPO = AQUI.parents[3]
FOTOS = REPO / "assets" / "img"
WORDMARK = REPO / "docs" / "brand" / "exploraciones" / "2026-10-16-a31-kit" / "pimpim-a31-blanco.svg"

W, H, FPS = 1080, 1920, 30
T = 0.4  # transición entre escenas, en segundos
# Ruta B (Provisional): noche, crema, azul de texto.
NOCHE = (15, 22, 56)
CREMA = (246, 241, 228)
AZUL_TEXTO = (143, 162, 240)
MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio",
         "agosto", "septiembre", "octubre", "noviembre", "diciembre"]


def clave(nombre):
    s = unicodedata.normalize("NFD", nombre.strip().lower())
    return re.sub(r"[^a-z0-9]+", "-", "".join(c for c in s if unicodedata.category(c) != "Mn")).strip("-")


def fecha_larga(iso):
    a, m, d = (int(x) for x in iso.split("-"))
    return f"{d} de {MESES[m - 1]} de {a}"


def fuente(salida, size, peso):
    f = ImageFont.truetype(str(salida / "fonts" / "SchibstedGrotesk-VF.ttf"), size)
    f.set_variation_by_axes([peso])
    return f


def envolver(draw, texto, f, ancho):
    lineas, actual = [], ""
    for palabra in texto.split():
        prueba = (actual + " " + palabra).strip()
        if draw.textlength(prueba, font=f) <= ancho or not actual:
            actual = prueba
        else:
            lineas.append(actual)
            actual = palabra
    return lineas + [actual]


def envolver_equilibrado(draw, texto, f, ancho):
    """Mismo número de líneas que el ajuste normal, pero con el ancho mínimo, para no dejar palabras sueltas."""
    n = len(envolver(draw, texto, f, ancho))
    while ancho > 200 and len(envolver(draw, texto, f, ancho - 10)) == n:
        ancho -= 10
    return envolver(draw, texto, f, ancho)


def texto_centrado(draw, y, texto, f, color, ancho=900, interlineado=1.18):
    lineas = [l for parrafo in texto.split("\n") for l in envolver_equilibrado(draw, parrafo, f, ancho)]
    for linea in lineas:
        draw.text(((W - draw.textlength(linea, font=f)) / 2, y), linea, font=f, fill=color)
        y += int(f.size * interlineado)
    return y


def wordmark(ancho):
    """Rasteriza el SVG del kit A3.1 (solo M/L/Z): contornos exteriores llenos, huecos vacíos."""
    svg = WORDMARK.read_text(encoding="utf-8")
    vb = [float(x) for x in re.search(r'viewBox="([^"]+)"', svg).group(1).split()]
    d = re.search(r' d="([^"]+)"', svg).group(1)
    escala = ancho * 2 / vb[2]
    contornos = []
    for sub in re.findall(r"M([^MZ]+)Z", d):
        nums = [float(x) for x in re.findall(r"-?\d+(?:\.\d+)?", sub)]
        pts = [((nums[i] - vb[0]) * escala, (nums[i + 1] - vb[1]) * escala) for i in range(0, len(nums), 2)]
        area = sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1])) / 2
        contornos.append((area, pts))
    signo = 1 if sum(a for a, _ in contornos) > 0 else -1
    mascara = Image.new("L", (int(vb[2] * escala), int(vb[3] * escala)), 0)
    dr = ImageDraw.Draw(mascara)
    for area, pts in sorted(contornos, key=lambda c: -abs(c[0])):
        dr.polygon(pts, fill=255 if area * signo > 0 else 0)
    mascara = mascara.resize((ancho, int(mascara.height * ancho / mascara.width)), Image.LANCZOS)
    img = Image.new("RGBA", mascara.size, CREMA + (0,))
    img.putalpha(mascara)
    return img


def lienzo(marca_pequena=True):
    img = Image.new("RGB", (W, H), NOCHE)
    if marca_pequena:
        wm = wordmark(220)
        img.paste(wm, ((W - wm.width) // 2, 120), wm)
    return img


def foto_tarjeta(img, nombre_foto, caja=(920, 1060), y=300):
    foto = Image.open(FOTOS / nombre_foto).convert("RGB")
    k = min(caja[0] / foto.width, caja[1] / foto.height)
    foto = foto.resize((int(foto.width * k), int(foto.height * k)), Image.LANCZOS)
    borde = 18  # marco crema, como una copia impresa
    marco = Image.new("RGB", (foto.width + 2 * borde, foto.height + 2 * borde), CREMA)
    marco.paste(foto, (borde, borde))
    x = (W - marco.width) // 2
    img.paste(marco, (x, y))
    return y + marco.height


def escena_png(salida, escena, nombre=None, fecha=None):
    dr_t = lambda im: ImageDraw.Draw(im)
    sub = lambda s: s.replace("{nombre}", nombre or "").replace("{fecha}", fecha or "")
    if escena.get("marca"):
        img = lienzo(marca_pequena=False)
        dr = dr_t(img)
        wm = wordmark(640)
        img.paste(wm, ((W - wm.width) // 2, 620), wm)
        y = texto_centrado(dr, 620 + wm.height + 140, escena["texto"], fuente(salida, 64, 800), CREMA)
        texto_centrado(dr, y + 60, escena["pie"], fuente(salida, 44, 400), AZUL_TEXTO)
    elif escena.get("lista"):
        img = lienzo()
        dr = dr_t(img)
        y = texto_centrado(dr, 520, escena["antetitulo"], fuente(salida, 52, 700), AZUL_TEXTO) + 50
        f = fuente(salida, 52, 700)
        for item in escena["lista"]:
            dr.ellipse((90, y + 20, 114, y + 44), fill=CREMA)
            for linea in envolver(dr, item, f, 860):
                dr.text((146, y), linea, font=f, fill=CREMA)
                y += 66
            y += 40
    elif escena.get("foto"):
        img = lienzo()
        dr = dr_t(img)
        y = foto_tarjeta(img, escena["foto"])
        texto_centrado(dr, y + 80, sub(escena["texto"]), fuente(salida, 64, 800), CREMA)
    elif escena["id"] == "fecha":
        img = lienzo()
        dr = dr_t(img)
        y = texto_centrado(dr, 700, escena["antetitulo"], fuente(salida, 56, 400), AZUL_TEXTO) + 40
        # «12 de junio» en una línea y «de 2027» en otra.
        titular = re.sub(r" de (\d{4})$", r"\nde \1", sub(escena["titular"]))
        texto_centrado(dr, y, titular, fuente(salida, 128, 800), CREMA, ancho=880, interlineado=1.08)
    else:  # saludo
        img = lienzo()
        dr = dr_t(img)
        y = texto_centrado(dr, 680, sub(escena["titular"]), fuente(salida, 150, 800), CREMA, interlineado=1.05) + 60
        texto_centrado(dr, y, escena["texto"], fuente(salida, 58, 400), CREMA, ancho=860, interlineado=1.3)
    return img


def duracion_audio(ruta):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(ruta)],
                       capture_output=True, text=True, check=True)
    return float(r.stdout.strip())


def ffmpeg(args):
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y"] + args, check=True)


def clip(png, segundos, destino, fundido_entrada=False, fundido_salida=False):
    n = int(round(segundos * FPS))
    vf = (f"scale={W * 2}:{H * 2},zoompan=z='1+0.03*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"
          f":d={n}:s={W}x{H}:fps={FPS}")
    if fundido_entrada:
        vf += f",fade=t=in:st=0:d={T}:color=0x0F1638"
    if fundido_salida:
        vf += f",fade=t=out:st={segundos - T:.2f}:d={T}:color=0x0F1638"
    ffmpeg(["-loop", "1", "-i", str(png), "-vf", vf, "-frames:v", str(n),
            "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", "-r", str(FPS), str(destino)])


def encadenar(clips, duraciones, destino):
    """Une clips con fundidos cruzados. Devuelve el instante de inicio de cada escena."""
    entradas, filtro, inicios = [], [], [0.0]
    for c in clips:
        entradas += ["-i", str(c)]
    previo, acumulado = "[0:v]", duraciones[0]
    for i in range(1, len(clips)):
        offset = acumulado - T
        etiqueta = f"[v{i}]"
        filtro.append(f"{previo}[{i}:v]xfade=transition=fade:duration={T}:offset={offset:.3f}{etiqueta}")
        inicios.append(offset)
        previo, acumulado = etiqueta, offset + duraciones[i]
    ffmpeg(entradas + ["-filter_complex", ";".join(filtro), "-map", previo,
                       "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", str(destino)])
    return inicios, acumulado


def duracion_escena(escena, audio):
    d = escena["duracion"]
    if audio and audio.exists():
        # Margen para que, tras el fundido de T, quede una pausa de ~0,5 s antes de la siguiente frase.
        d = max(d, duracion_audio(audio) + 1.0)
    return d


def cmd_base(salida):
    guion = json.loads((AQUI / "guion.json").read_text(encoding="utf-8"))
    tmp = salida / "tmp"
    tmp.mkdir(parents=True, exist_ok=True)
    clips, duraciones, audios = [], [], []
    for i, e in enumerate(guion["base"]):
        png = tmp / f"base_{e['id']}.png"
        escena_png(salida, e).save(png)
        audio = salida / "audio" / f"base_{e['id']}.mp3"
        d = duracion_escena(e, audio)
        mp4 = tmp / f"base_{e['id']}.mp4"
        clip(png, d, mp4, fundido_entrada=(i == 0))
        clips.append(mp4)
        duraciones.append(d)
        audios.append(audio if audio.exists() else None)
    inicios, total = encadenar(clips, duraciones, salida / "base.mp4")
    meta = {"duracion": total, "locuciones": [[str(a), t] for a, t in zip(audios, inicios) if a]}
    (salida / "base.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
    print(f"base.mp4: {total:.1f} s, {len(meta['locuciones'])} locuciones")


def cmd_lead(salida, nombre, fecha_iso):
    guion = json.loads((AQUI / "guion.json").read_text(encoding="utf-8"))
    base = json.loads((salida / "base.json").read_text(encoding="utf-8"))
    k = clave(nombre)
    tmp = salida / "tmp" / k
    tmp.mkdir(parents=True, exist_ok=True)
    saludo_audio = salida / "audio" / "nombres" / f"{k}.mp3"
    clips, duraciones = [], []
    for i, e in enumerate(guion["intro"]):
        png = tmp / f"intro_{e['id']}.png"
        escena_png(salida, e, nombre=nombre, fecha=fecha_larga(fecha_iso)).save(png)
        d = duracion_escena(e, saludo_audio if e["id"] == "saludo" else None)
        mp4 = tmp / f"intro_{e['id']}.mp4"
        clip(png, d, mp4, fundido_salida=(i == len(guion["intro"]) - 1))
        clips.append(mp4)
        duraciones.append(d)
    _, intro_total = encadenar(clips, duraciones, tmp / "intro.mp4")

    # Vídeo: intro personal + base común, sin recodificar la base.
    lista = tmp / "concat.txt"
    lista.write_text(f"file '{(tmp / 'intro.mp4').as_posix()}'\nfile '{(salida / 'base.mp4').as_posix()}'\n", encoding="utf-8")
    mudo = tmp / "video.mp4"
    ffmpeg(["-f", "concat", "-safe", "0", "-i", str(lista), "-c", "copy", str(mudo)])
    total = intro_total + base["duracion"]

    # Audio: música de fondo + saludo con el nombre + locuciones comunes desplazadas.
    pistas = []
    if saludo_audio.exists():
        pistas.append((saludo_audio, 0.3))
    pistas += [(Path(a), intro_total + t + 0.2) for a, t in base["locuciones"]]
    musica = salida / "audio" / "musica.mp3"
    entradas, filtros, mezcla = ["-i", str(mudo)], [], []
    n = 1
    if musica.exists():
        entradas += ["-stream_loop", "-1", "-i", str(musica)]
        vol = 0.22 if pistas else 0.8
        filtros.append(f"[{n}:a]volume={vol},afade=t=out:st={total - 1.5:.2f}:d=1.5[m]")
        mezcla.append("[m]")
        n += 1
    for ruta, t in pistas:
        entradas += ["-i", str(ruta)]
        ms = int(t * 1000)
        filtros.append(f"[{n}:a]adelay={ms}|{ms}[a{n}]")
        mezcla.append(f"[a{n}]")
        n += 1
    destino = salida / f"pimpim-{k}-{fecha_iso}.mp4"
    if mezcla:
        # Volumen final de -16 LUFS, el habitual para vídeo en el móvil.
        filtros.append("".join(mezcla) + f"amix=inputs={len(mezcla)}:duration=longest:normalize=0,"
                       "loudnorm=I=-16:TP=-1.5:LRA=11,aresample=44100[a]")
        ffmpeg(entradas + ["-filter_complex", ";".join(filtros), "-map", "0:v", "-map", "[a]",
                           "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-t", f"{total:.2f}",
                           "-movflags", "+faststart", str(destino)])
    else:
        ffmpeg(["-i", str(mudo), "-c", "copy", "-movflags", "+faststart", str(destino)])
    print(f"{destino.name}: {total:.1f} s, audio: {'sí' if mezcla else 'no'}")


if __name__ == "__main__":
    accion, salida = sys.argv[1], Path(sys.argv[2])
    if accion == "base":
        cmd_base(salida)
    elif accion == "lead":
        cmd_lead(salida, sys.argv[3], sys.argv[4])
    else:
        sys.exit(__doc__)
