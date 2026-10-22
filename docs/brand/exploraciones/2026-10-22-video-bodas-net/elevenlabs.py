"""Audio de la prueba con la API de ElevenLabs. Lee la clave de la variable ELEVENLABS_API_KEY.

Uso:
  python -I elevenlabs.py voces                          # voces de tu cuenta
  python -I elevenlabs.py biblioteca  <salida>           # voces de España más usadas + sus muestras
  python -I elevenlabs.py comparar    <salida> <owner_id:voice_id> ...  # misma frase con cada voz
  python -I elevenlabs.py musica      <salida>           # una pista instrumental -> audio/musica.mp3
  python -I elevenlabs.py locuciones  <salida> <voice_id> # frases comunes + saludo de cada nombre de prueba

Lo que ya existe no se vuelve a generar: es la caché de la que habla la propuesta.
"""
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from generar import clave  # noqa: E402

API = "https://api.elevenlabs.io"
MODELO = "eleven_multilingual_v2"
SEMILLA = 2026  # misma semilla en todas las frases para que la voz suene igual


def peticion(metodo, ruta, cuerpo=None):
    key = os.environ.get("ELEVENLABS_API_KEY")
    if not key:
        sys.exit("Falta la variable ELEVENLABS_API_KEY.")
    datos = json.dumps(cuerpo).encode("utf-8") if cuerpo is not None else None
    req = urllib.request.Request(API + ruta, data=datos, method=metodo,
                                 headers={"xi-api-key": key, "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            return r.read()
    except urllib.error.HTTPError as e:
        sys.exit(f"ElevenLabs respondió {e.code} en {ruta}: {e.read()[:500].decode('utf-8', 'replace')}")


def guardar(destino, datos):
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_bytes(datos)
    print(f"  {destino.parent.name}/{destino.name}")


def voces():
    for v in json.loads(peticion("GET", "/v1/voices"))["voices"]:
        l = v.get("labels") or {}
        print(f"{v['voice_id']}  {v['name']:<28} {l.get('language', '')} {l.get('accent', '')} {l.get('gender', '')}")


def biblioteca(salida, cuantas=12):
    """Voces de la biblioteca en castellano de España, de más a menos usadas en el último año.
    Descarga la muestra de cada una (no gasta créditos) en audio/muestras/."""
    q = urllib.parse.urlencode({"language": "es", "accent": "peninsular", "sort": "usage_character_count_1y",
                                "page_size": 60})
    voces_es = json.loads(peticion("GET", f"/v1/shared-voices?{q}"))["voices"]
    if not voces_es:  # por si el filtro de acento tiene otro nombre en la API
        q = urllib.parse.urlencode({"locale": "es-ES", "sort": "usage_character_count_1y", "page_size": 60})
        voces_es = json.loads(peticion("GET", f"/v1/shared-voices?{q}"))["voices"]
    voces_es = [v for v in voces_es if v.get("free_users_allowed")][:cuantas]
    if not voces_es:
        sys.exit("La biblioteca no ha devuelto voces de España disponibles para cuentas gratuitas.")
    destino = salida / "audio" / "muestras"
    destino.mkdir(parents=True, exist_ok=True)
    for i, v in enumerate(voces_es, 1):
        nombre = v["name"].split(" - ")[0].strip()
        print(f"{i:>2}. {nombre:<22} {v.get('gender', ''):<7} {v['public_owner_id']} {v['voice_id']}")
        if v.get("preview_url"):
            with urllib.request.urlopen(v["preview_url"], timeout=60) as r:
                (destino / f"{i:02d}-{clave(nombre)}.mp3").write_bytes(r.read())


def asegurar_voz(c):
    """Acepta un voice_id de la cuenta o «owner_id:voice_id» de la biblioteca; en ese caso la añade si falta."""
    if ":" not in c:
        return c
    owner, voz = c.split(":")
    mias = {v["voice_id"] for v in json.loads(peticion("GET", "/v1/voices"))["voices"]}
    if voz in mias:
        return voz
    return json.loads(peticion("POST", f"/v1/voices/add/{owner}/{voz}", {"new_name": f"prueba-{voz[:6]}"}))["voice_id"]


def comparar(salida, guion, candidatas, modelo=MODELO):
    """Añade cada voz (owner_id:voice_id) a la cuenta y genera la misma frase del vídeo con cada una."""
    frase = guion["intro"][0]["locucion"].replace("{nombre}", "Laura") + " " + guion["base"][0]["locucion"]
    for c in candidatas:
        voz = asegurar_voz(c)
        cuerpo = {"text": frase, "model_id": modelo, "seed": SEMILLA}
        guardar(salida / "audio" / "comparativa" / f"{modelo}-{voz}.mp3",
                peticion("POST", f"/v1/text-to-speech/{voz}?output_format=mp3_44100_128", cuerpo))


def musica(salida, guion):
    destino = salida / "audio" / "musica.mp3"
    if destino.exists():
        return print("musica.mp3 ya existe")
    guardar(destino, peticion("POST", "/v1/music?output_format=mp3_44100_128", {
        "prompt": guion["musica_prompt"], "music_length_ms": 35000, "force_instrumental": True}))


def tts(destino, texto, voz, anterior=None, siguiente=None):
    if destino.exists():
        return
    cuerpo = {"text": texto, "model_id": MODELO, "seed": SEMILLA,
              "voice_settings": {"stability": 0.5, "similarity_boost": 0.75, "style": 0.2, "speed": 1.0}}
    if anterior:
        cuerpo["previous_text"] = anterior
    if siguiente:
        cuerpo["next_text"] = siguiente
    guardar(destino, peticion("POST", f"/v1/text-to-speech/{voz}?output_format=mp3_44100_128", cuerpo))


def locuciones(salida, guion, voz):
    audio = salida / "audio"
    escenas = [e for e in guion["base"] if e.get("locucion")]
    for i, e in enumerate(escenas):
        tts(audio / f"base_{e['id']}.mp3", e["locucion"], voz,
            anterior=escenas[i - 1]["locucion"] if i else None,
            siguiente=escenas[i + 1]["locucion"] if i + 1 < len(escenas) else None)
    saludo = guion["intro"][0]["locucion"]
    for nombre in guion["nombres_prueba"]:
        k = clave(nombre)
        tts(audio / "nombres" / f"{k}.mp3", saludo.replace("{nombre}", nombre), voz)
        # Solo el nombre, para oír si un empalme «Hola, + nombre» sonaría cortado.
        tts(audio / "nombres-solo" / f"{k}.mp3", nombre, voz)


if __name__ == "__main__":
    accion = sys.argv[1] if len(sys.argv) > 1 else ""
    guion = json.loads((AQUI / "guion.json").read_text(encoding="utf-8"))
    if accion == "voces":
        voces()
    elif accion == "biblioteca":
        biblioteca(Path(sys.argv[2]))
    elif accion == "comparar":
        modelo = os.environ.get("ELEVENLABS_MODELO", MODELO)
        comparar(Path(sys.argv[2]), guion, sys.argv[3:], modelo)
    elif accion == "musica":
        musica(Path(sys.argv[2]), guion)
    elif accion == "locuciones":
        locuciones(Path(sys.argv[2]), guion, asegurar_voz(sys.argv[3]))
    else:
        sys.exit(__doc__)
