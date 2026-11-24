# Prototipo de la nueva Home

**Estado:** `Provisional`. Es un prototipo de exploración y no la web publicada. No sustituye a `index.html` de la raíz, y la carpeta `docs/` no se despliega.

**Ver:** abre `index.html` (v2) en el navegador o su [artifact privado](https://claude.ai/artifact/AD3Nohjna2dNcxFyNvuDbf). La primera versión sigue en `index-v1.html` ([artifact v1](https://claude.ai/artifact/WsHr99a6Y291mAskg3V6Xw)).

**v3 (2026-10-18, `index.html`, [artifact](https://claude.ai/artifact/BdE1tnqLb236gdoeFKJjCw)):** intro en la que los puntos de las i se convierten en ojos (una vez por sesión y saltable), ojos vivos en el hero, tiras que se disparan fotograma a fotograma e interruptor de atrezzo mínimo para comparar. La v2 queda en `index-v2.html`.

**v2 (2026-10-17):** sistema de tres elementos, la tira (servicios impresos y opiniones en el álbum), los ojos (logo, hero una vez, formulario) y la cuenta atrás (solo al enviar). Sin luz de fondo animada y con las secciones de extras, inclusiones, pasos, zonas y preguntas limpias, sin metáfora.

## Qué aplica

- Wordmark A3.1 Negra, con los ojos en crema (la preferencia actual del usuario, todavía sin decidir).
- Ruta de color B · Noche azul, con la luz en movimiento solo en pantalla.
- Schibsted Grotesk para titulares y texto.
- Home sin fotos reales: las fotos de eventos tienen su propio apartado. Regla reabierta el 2026-11-23 tras ver esta v3 (ver BRANDBOOK §14): la v4 probará fotos reales de Pimpim dentro de las tiras.
- Comportamientos de los dos puntos: parpadeo del logo al llegar al botón de presupuesto, ojos grandes en el hero que siguen al puntero y estado «recibido» del formulario. Respetan el movimiento reducido.

## Contenido

Precios 2026 sin IVA, extras, inclusiones, zonas y preguntas frecuentes, tomados de `AGENTS.md` y de la web actual. Las opiniones enlazan a Bodas.net y no se inventan reseñas ni valoraciones.

## Antes de llevarlo a producción

- Confirmar qué incluye la opción «3 h con extra» de los packs.
- Revisar los textos con el lenguaje de marca (todavía pendiente en la Fase 6).
- Alojar Schibsted Grotesk en la propia web en vez de cargarla desde Google Fonts.
- Conectar el formulario real (Web3Forms), la medición de clics en WhatsApp y teléfono, el aviso de privacidad y los datos estructurados de negocio local, como en la web actual.
- Conservar las rutas y páginas con valor SEO (servicios, municipios, opiniones).
- Pasar los validadores del proyecto (`npm run audit`) y una revisión de accesibilidad.
