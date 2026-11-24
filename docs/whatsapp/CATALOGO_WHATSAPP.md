# Catálogo de WhatsApp Business

**Estado:** `Borrador`, pendiente de que lo revise Juanjo antes de subirlo.
**Fuente de los datos:** precios 2026 de `AGENTS.md` y textos de las páginas de servicio del repo (`fotomaton.html`, `videomaton.html`, `fotomaton-espejo.html`, `plataforma-360.html`, `photocall.html`, `neones.html`, `sofa-chester.html`, `telefono-videomensajes.html`, `fondos.html`).
**Tono:** guía de lenguaje provisional (`docs/brand/exploraciones/2026-10-17-lenguaje/GUIA.md`): dato antes que adjetivo, «sin IVA» junto al precio, sin emojis ni clichés.

## Cómo rellenar cada artículo

WhatsApp tiene un campo de precio numérico que no admite «desde» ni «sin IVA». Por eso:

- **Precio:** el de 2 horas, en euros.
- **Descripción:** empieza siempre por «Desde X € sin IVA», para que nadie entienda que el precio es cerrado o con IVA.
- **Enlace:** `https://www.pimpimfotomatones.com` por ahora. Las páginas de cada servicio están en el repo, pero aún no se han publicado: el 22/11/2026 daban 404. Cuando se publique la web nueva, cambia cada enlace por su página.
- **Código del artículo:** opcional; sirve para identificarlos si más adelante se gestiona el catálogo por API.

## Colecciones

1. **Servicios**: Fotomatón, Videomatón, Fotomatón espejo, Plataforma 360.
2. **Packs**: Fotomatón + 360, Fotomatón espejo + 360.
3. **Photocall y extras**: el resto.

## Servicios

### Fotomatón
- **Código:** `PIM-FOTO`
- **Precio:** 350 €
- **Descripción:**
  Desde 350 € sin IVA (2 horas). 3 horas: 430 €.
  Fotos ilimitadas impresas al momento con la plantilla y el logo de vuestro evento. Incluye personal de Pimpim, atrezzo variado, álbum físico de firmas, álbum digital y USB con todas las fotos.
  El precio puede cambiar según la distancia.

### Videomatón
- **Código:** `PIM-VIDEO`
- **Precio:** 400 €
- **Descripción:**
  Desde 400 € sin IVA (2 horas). 3 horas: 475 €.
  Todo lo del fotomatón y, además, videomensajes HD, making of del evento y opción temática con confesionario, preguntas o retos.
  El precio puede cambiar según la distancia.

### Fotomatón espejo
- **Código:** `PIM-ESPEJO`
- **Precio:** 500 €
- **Descripción:**
  Desde 500 € sin IVA (2 horas). 3 horas: 575 €.
  Espejo de cuerpo entero con pantalla táctil y la cámara detrás del cristal. Incluye personal de Pimpim, atrezzo, plantilla y logo personalizados, álbum físico de firmas, álbum digital y USB.
  El precio puede cambiar según la distancia.

### Plataforma 360
- **Código:** `PIM-360`
- **Precio:** 400 €
- **Descripción:**
  Desde 400 € sin IVA (2 horas). 3 horas: 475 €.
  Vídeos en cámara lenta grabados con GoPro, listos al momento para ver, descargar y compartir. Incluye personal de Pimpim, álbum digital y USB con todos los vídeos. El álbum físico de firmas va incluido si se combina con fotomatón o espejo.
  El precio puede cambiar según la distancia.

## Packs

### Fotomatón + Plataforma 360
- **Código:** `PIM-PACK-FOTO360`
- **Precio:** 700 €
- **Descripción:**
  Desde 700 € sin IVA (2 horas). 3 horas: 750 €. 3 horas con extra: 800 €.
  Fotos impresas y vídeos 360 en el mismo evento, con un solo equipo. Incluye todo lo de cada servicio por separado.
  El precio puede cambiar según la distancia.

### Fotomatón espejo + Plataforma 360
- **Código:** `PIM-PACK-ESPEJO360`
- **Precio:** 800 €
- **Descripción:**
  Desde 800 € sin IVA (2 horas). 3 horas: 850 €. 3 horas con extra: 900 €.
  El espejo y la plataforma 360 juntos, con un solo equipo. Incluye todo lo de cada servicio por separado.
  El precio puede cambiar según la distancia.

## Photocall y extras

### Jardín vertical
- **Código:** `PIM-EXT-JARDIN`
- **Precio:** 50 €
- **Descripción:** Desde 50 € sin IVA. Fondo vegetal para el photocall. Se añade a cualquier servicio.

### Muro floral
- **Código:** `PIM-EXT-MURO`
- **Precio:** 50 €
- **Descripción:** Desde 50 € sin IVA. Fondo de flores para el photocall. Se añade a cualquier servicio.

### Estructura floral
- **Código:** `PIM-EXT-ESTRUCTURA`
- **Precio:** 100 €
- **Descripción:** Desde 100 € sin IVA. Estructura decorada con flores que enmarca el photocall. Se añade a cualquier servicio.

### Sofá Chester
- **Código:** `PIM-EXT-CHESTER`
- **Precio:** 60 €
- **Descripción:** 60 € sin IVA. Sofá Chester para montar un photocall elegante. Se añade a cualquier servicio.

### Neones clásicos
- **Código:** `PIM-EXT-NEON`
- **Precio:** 30 €
- **Descripción:** 30 € sin IVA. Neones decorativos para el photocall. Se añade a cualquier servicio.

### Neones premium XXL
- **Código:** `PIM-EXT-NEONXXL`
- **Precio:** 60 €
- **Descripción:** Desde 60 € sin IVA. Neones de gran tamaño para el photocall. Neones personalizados, bajo presupuesto.

### Teléfono de videomensajes
- **Código:** `PIM-EXT-TELEFONO`
- **Precio:** 60 €
- **Descripción:** 60 € sin IVA, oferta de lanzamiento 2026. Los invitados descuelgan y dejan un mensaje grabado. Funciona solo o como complemento del videomatón.

### Fondo personalizado
- **Código:** `PIM-EXT-FONDO`
- **Precio:** sin precio (el campo es opcional)
- **Descripción:** Fondo impreso a medida con vuestro diseño. Precio según tamaño, bajo presupuesto. Pídelo con al menos 4 semanas de antelación.

## Fotos

Cada artículo necesita al menos una imagen. Usa fotos reales de eventos de Pimpim, con el equipo bien visible y sin caras de invitados reconocibles salvo que haya permiso.

| Artículo | Foto ideal |
| --- | --- |
| Fotomatón | Cabina montada en un evento, con una tira impresa en primer plano |
| Videomatón | Invitados grabando un mensaje frente a la cabina |
| Fotomatón espejo | El espejo encendido con la pantalla de inicio |
| Plataforma 360 | La plataforma en marcha, con el brazo girando |
| Packs | Las dos máquinas juntas en el mismo montaje |
| Photocall y extras | Cada fondo, el sofá, los neones y el teléfono montados en un evento |

## Pendiente de confirmar con Juanjo

- **Teléfono de videomensajes:** que la oferta de 60 € sigue vigente.
- **Precios de los packs:** qué incluye exactamente «3 horas con extra».
- **Fondo personalizado:** si se pone en el catálogo sin precio o se deja fuera.
