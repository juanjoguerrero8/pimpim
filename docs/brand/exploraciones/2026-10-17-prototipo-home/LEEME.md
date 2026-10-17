# Prototipo de la nueva Home

**Estado:** `Provisional`. Es un prototipo de exploración y no la web publicada. No sustituye a `index.html` de la raíz, y la carpeta `docs/` no se despliega.

**Ver:** abre `index.html` en el navegador o el [artifact privado](https://claude.ai/artifact/WsHr99a6Y291mAskg3V6Xw).

## Qué aplica

- Wordmark A3.1 Negra, con los ojos en crema (la preferencia actual del usuario, todavía sin decidir).
- Ruta de color B · Noche azul, con la luz en movimiento solo en pantalla.
- Schibsted Grotesk para titulares y texto.
- Home sin fotos reales: las fotos de eventos tienen su propio apartado.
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
