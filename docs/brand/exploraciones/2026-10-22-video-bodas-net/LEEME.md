# Prueba a mano del vídeo para solicitudes de Bodas.net

**Estado:** `Provisional`. Es una prueba para valorar la calidad, no una pieza aprobada. La propuesta completa está en [`../../../research/video-personalizado-bodas-net-2026-10.md`](../../../research/video-personalizado-bodas-net-2026-10.md).
**Fecha:** 2026-10-22.

## Qué hay

| Archivo | Para qué |
| --- | --- |
| `guion.json` | Textos en pantalla, locuciones, fotos y duración de cada escena; los cinco nombres de prueba y la petición de música. |
| `generar.py` | Monta las escenas con Pillow y ffmpeg. Hace `base` una sola vez y `lead` para cada solicitud. |
| `elevenlabs.py` | Genera la música y las locuciones con la API de ElevenLabs. Lo que ya existe no se vuelve a generar. |

Los vídeos, las imágenes y el audio **no se guardan en el repositorio**. Se generan en una carpeta de salida, la que se pase como `<salida>`.

## Cómo está hecho

- **Formato vertical** 1080 × 1920 a 30 fps, H.264 con `faststart`, para que se reproduzca bien en el móvil y en WhatsApp.
- **Dos piezas:**
  - una **intro personal**: «Hola, {nombre}» y la fecha, de unos 6 segundos;
  - la **base común**: 8 escenas y unos 21 segundos, que se monta una sola vez.

  Para cada solicitud solo se monta la intro y se une a la base sin recodificarla. Cada vídeo tarda unos 20 segundos en este portátil.
- **Fotos:** las 8 fotos reales de `assets/img`, dentro de un marco crema como una copia impresa. No son fotos generadas.
- **Marca, provisional:**
  - wordmark A3.1 en crema;
  - ruta B de color (noche, crema, azul de texto);
  - Schibsted Grotesk en 800 y 400.

  Nada de esto está cerrado en el brandbook.
- **Texto:** sigue la guía de lenguaje provisional: tuteo, sin emojis ni palabras prohibidas y sin precios. La fecha solo aparece escrita y nunca se locuta, para poder reutilizar las locuciones.
- **Audio:** se mezclan una pista de música a volumen bajo, el saludo con el nombre al principio y una locución común por escena. La intro y las escenas se alargan si la locución dura más que la escena. Sin archivos de audio, el vídeo sale mudo.

## Cómo repetirlo

Requisitos:
- Python con Pillow;
- ffmpeg;
- Schibsted Grotesk variable (SIL OFL), de [google/fonts](https://github.com/google/fonts/tree/main/ofl/schibstedgrotesk), copiada en `<salida>/fonts/SchibstedGrotesk-VF.ttf`.

```bash
python -I generar.py base <salida>
python -I generar.py lead <salida> "María" 2027-06-12
```

Audio. Define antes `ELEVENLABS_API_KEY` en la sesión y no la guardes en ningún archivo.

```bash
python -I elevenlabs.py voces
python -I elevenlabs.py musica <salida>
python -I elevenlabs.py locuciones <salida> <voice_id>
```

Después hay que repetir `base` y `lead`, porque la base cambia de duración con las locuciones.

## Prueba del 22/10/2026

- **Nombres:** los cinco más frecuentes del histórico de `SOLICITUDES`, que son Cristina, Ana, Sara, Laura y María. María sirve para probar la tilde. Fecha de ejemplo: 12/06/2027.
- **Hecho:** los cinco vídeos, todavía **sin audio**, porque no había clave de ElevenLabs. La mezcla se ha probado con tonos de prueba: el saludo alarga la intro y cada locución cae en su escena.
- **Límites del plan gratuito de ElevenLabs por API**, comprobados el 22/10/2026:
  - **no da acceso a la música** (error 402, `paid_plan_required`);
  - **no permite usar voces de la biblioteca**, como Eva Dorado (402). ElevenLabs pide el plan Creator o una recarga de 5 USD;
  - solo funcionan las voces que vienen con la cuenta, que son en inglés. Con Roger se generó una primera tanda: el castellano sale con acento americano y no convenció.
- **Voz elegida por Juanjo:** Eva Dorado (`RgXx32WYOGrd7gFNifSf`), voz de la biblioteca en castellano de España. No se puede generar por API hasta tener un plan de pago o la subvención.
- **Pendiente para valorar:**
  - si la voz elegida suena natural en castellano de España;
  - si «Hola, {nombre}» generado entero suena mejor que empalmar el nombre suelto (se generan las dos versiones: `audio/nombres` y `audio/nombres-solo`);
  - si los textos son claros sin sonido, porque mucha gente abre los vídeos en silencio.

## Cuando llegue la subvención de ElevenLabs

Decidido por Juanjo el 22/10/2026: se espera a la subvención para generar con Eva Dorado y la música.

1. **Comprobar el plan.** En ElevenLabs, mira en Subscription qué plan ha quedado activo y que incluye licencia comercial.
2. **Crear una clave nueva** para la cuenta con la subvención, si es otra cuenta.
3. En PowerShell, desde esta carpeta, definir la clave y la carpeta de salida:

```powershell
$env:ELEVENLABS_API_KEY = Read-Host -MaskInput "Clave de ElevenLabs"
$S = "<carpeta de salida>"
```

4. Generar la música y las locuciones con Eva Dorado:

```powershell
python -I elevenlabs.py musica $S
python -I elevenlabs.py locuciones $S 8be4c94ccd12f5d94d1e5ea17b85defec88a912da3b62c7c21d1688d924c5e2e:RgXx32WYOGrd7gFNifSf
```

5. Montar la base y los cinco vídeos:

```powershell
python -I generar.py base $S
foreach ($n in "Cristina","Ana","Sara","Laura","María") { python -I generar.py lead $S $n 2027-06-12 }
```

Notas:
- La caché va por nombre de archivo, no por voz. Antes de generar con otra voz hay que vaciar `audio/base_*.mp3`, `audio/nombres` y `audio/nombres-solo`. Las locuciones de Roger están guardadas en `audio/_roger`, en la carpeta de salida del 22/10.
- Con locución, los vídeos duraban unos 43 segundos con Roger. La frase más larga es la de «Siempre incluido» (unos 8 segundos). Si con Eva siguen pasando de 35 segundos, conviene acortarla en `guion.json` antes de generar.
- Si la música no encaja, se cambia `musica_prompt` en `guion.json`, se borra `audio/musica.mp3` y se vuelve a lanzar el paso 4.

## Limitaciones

- Hay pocas fotos y algunas son pequeñas: la de animación y la de atrezzo se amplían algo. Con fotos o vídeos reales en vertical y a más resolución mejoraría mucho.
- La foto del fotomatón no enseña el logo personalizado en una copia impresa, que es lo que dice el texto. Hace falta una foto de una tira con logo.
- Si la solicitud llega sin fecha, la escena de la fecha tiene que saltarse. La prueba no cubre ese caso.
- La suavidad del zoom solo se puede juzgar viéndolo en un móvil.
- Los textos no están aprobados. «Lo montamos nosotros» y otras promesas de servicio se han dejado fuera hasta confirmarlas.
