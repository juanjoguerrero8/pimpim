# Prototipo v4: tiras con fotos reales

**Estado:** exploración. No está aprobado.

**Prueba A (`index-a.html`, 2026-11-23):** es la v3 con un único cambio. En la sección de servicios, los fotogramas con ojos de las cuatro tiras pasan a ser fotos reales de impresiones de Pimpim. Todo lo demás queda igual: intro, hero, colores y animación. Así se ve si el aire "artificial" venía de los ojos.

- Fotos recortadas de `Downloads/Pimpim/eventos/*/Impresiones` (septiembre y octubre de 2026). Cada tira usa tres fotos de una misma impresión.
- Las fotos no corresponden al servicio que ilustran: también se han usado impresiones del fotomatón para Videomatón, Espejo y 360.
- `fotos/` no entra en git (tiene su propio `.gitignore`). Antes de publicar o subir cualquiera de estas fotos hace falta el consentimiento de las personas que salen (ver BRANDBOOK §14).
- Para verlo: sirve la raíz del repositorio con `python -m http.server 4173` y abre `/docs/brand/exploraciones/2026-11-23-v4-tiras-reales/index-a.html`. Abierto como archivo suelto, puede no cargar las fotos.

**Prueba B (`index-b.html`, 2026-11-23):** es la prueba A con un solo cambio más: la primera pantalla.

- El fondo del hero pasa a ser casi negro (`#07080C`). El color lo ponen solo las fotos.
- A la derecha hay una rejilla de 2×2 con cuatro fotos de noche hechas con flash, a ras, sin sombras ni esquinas redondeadas. En móvil, la rejilla va debajo y ocupa todo el ancho.
- Las fotos son la última de cuatro tiras de una misma boda (`s71_2`, `s64_2`, `s72_2`, `s67_2`).
- El botón principal del hero pasa a crema sobre negro. La segunda línea del titular deja de ser azul.
- Los ojos se quedan pequeños, encima del titular, porque la intro aterriza en ellos.
- La cabecera fija sigue en noche azul. El resto de la página no cambia.

**Prueba C (`index-c.html`, 2026-11-23):** es la prueba B con un solo cambio más: la sección de servicios pasa de "impresora" a collage plano, al estilo de Roberta's y TOMO.

- Desaparecen la ranura de la impresora, el aviso de impresión y la animación de las tiras saliendo. En un collage no hay impresora, así que las tiras ya están puestas al cargar. Se mantiene el destello de los fotogramas.
- Las tiras van planas: sin sombra ni esquinas redondeadas, con un filete de 1,5 px en noche azul. Cada una lleva un giro distinto (de −4° a 5°).
- En escritorio, las tiras se solapan un poco y las pares bajan unos 80 px. Así los precios de todas quedan a la vista.
- El nombre de cada servicio pasa a ser una pegatina naranja sobre la tira, girada al revés que la tira.
- En móvil van de dos en dos, con giros alternos y sin escalonar.

Valoración (2026-11-23): se prefiere la animación de la impresora. Las tiras planas y sin esquinas valen. El collage enseña demasiado de golpe y la información no se lee clara. Por eso salen tres variantes que vuelven a la impresora de B, con las tiras planas (sin sombra ni esquinas, con filete de 1,5 px), y que cambian solo dónde va la información. En las tres, la tira solo lleva fotos y un pie con `pimpim`, como la plantilla de una impresión real. Los nombres y los precios están en el HTML: se leen sin JavaScript y sin esperar a la animación.

**Prueba C1 (`index-c1.html`):** la ficha va debajo de cada tira. Cada columna tiene la tira, alineada a la izquierda, y debajo el nombre, una línea de descripción y los precios de 2 h y 3 h. Todo comparte línea base entre columnas. Los combinados siguen en el bloque oscuro de siempre.

**Prueba C2 (`index-c2.html`):** las tiras son solo ambiente, con el nombre debajo, y toda la información va a una sola tabla. La tabla tiene servicio con descripción, 2 h, 3 h y 3 h con extra, con los combinados en la misma tabla. Sustituye al bloque oscuro de combinados.

**Prueba C3 (`index-c3.html`):** una tira cada vez. Cuatro pestañas (nombre y "desde" precio) y, al elegir una, la impresora saca esa tira y al lado aparece su ficha: nombre, descripción, precios y botón de presupuesto por WhatsApp con el servicio ya escrito. Las pestañas se manejan también con las flechas del teclado. Sin JavaScript se ven las cuatro fichas seguidas.

Valoración (2026-11-23): de momento se elige la C3 como base para las siguientes pruebas. Sigue siendo exploratoria; no es una decisión aprobada.

**Prueba D (`index-d.html`, 2026-11-23):** es la C3 con un solo cambio más: una sección nueva de hoja de contactos, al estilo de AXEL ARIGATO, entre servicios e incluido. Los servicios de la C3 no cambian.

- Fondo casi negro (`#07080C`), como el hero. Hay 18 fotogramas de seis tiras de la misma boda, en orden y sin escoger. Cada tira ocupa media fila en escritorio (6 columnas) y una fila entera en móvil (3 columnas).
- Cada fotograma lleva su número (01–18) en ámbar y, en escritorio, la etiqueta de su tira. Hay filetes finos entre filas, como en una hoja de contactos de verdad.
- Los cuatro fotogramas que salen en el hero van marcados a mano en naranja, como hace un fotógrafo al elegir. Así se ve de dónde salen las fotos de la portada.
- No hay animación. Las fotos cargan en diferido (`loading="lazy"`).
- Fotos: `s64`, `s66`, `s67`, `s69`, `s71` y `s72`, en `fotos/` (fuera de git). Se ha descartado `s61` (eran pruebas sin gente) y no se repiten las tiras de servicios.

Valoración (2026-11-23): la hoja de contactos no va en la home ni en la web principal. Se guarda como idea para cuando se enseñen los eventos en la web, en una zona con contraseña para cada evento. Las siguientes pruebas siguen partiendo de la C3, sin la hoja.

**Prueba E (`index-e.html`, 2026-11-23):** es la C3 con un solo cambio más: casi sin animación. La página se comporta como si el sistema pidiera movimiento reducido.

- No hay intro ni botón para repetirla.
- Los ojos no parpadean, no siguen el puntero y no guiñan.
- La impresora no imprime: la tira de cada pestaña aparece ya entera y el aviso dice "Tira lista". Cambiar de pestaña es instantáneo.
- Tampoco hay destello en los fotogramas ni animación en el recibo del formulario.
- Se mantienen los estados al pasar el ratón y el giro del "+" de las preguntas frecuentes.
- Contenido, colores y maquetación iguales que en la C3. Hay que compararla con la C3 abriendo las dos, porque la diferencia solo se ve en movimiento.

Valoración (2026-11-23): de entrada no convence. Queda pendiente revisarla con calma en el ordenador.

**Revisión de estilo (color y tipografía).** Hasta aquí las pruebas cambiaban la estructura y mantenían el estilo de la v3: noche azul, crema, naranja y Schibsted Grotesk 800 en todo. Noche azul y Schibsted son elecciones `Provisional` en el BRANDBOOK. Estas pruebas exploran alternativas a partir de las referencias de Refero (DICE, Roberta's, TOMO, AXEL ARIGATO). Lo que comparten esas referencias:

- Una base casi monocroma (negro, blanco o crema) con un solo acento fuerte.
- El resto del color lo ponen las fotos.
- Dos fuentes con papeles distintos: una de titulares con carácter y una sans sencilla para el texto.

Cada prueba parte de la C3 y cambia un solo eje. No es una decisión aprobada.

**Prueba F (`index-f.html`, 2026-11-23):** solo cambia el color. La fuente es la de la C3.

- Desaparece el azul. El noche azul pasa a casi negro (`#0B0B0C`) en la cabecera, las secciones oscuras y el texto sobre papel.
- La crema pasa a un tono más cálido (`#F2ECE1`). Los grises azulados pasan a grises cálidos (`#A39E94` sobre negro, `#5E594F` sobre crema).
- El naranja (`#FF6A3D`) es el único acento. Queda en los botones de presupuesto, la pestaña activa y la barra de prototipo. Los antetítulos y los números de los pasos pasan a gris y negro.

**Prueba G1 (`index-g1.html`, 2026-11-23):** solo cambian los titulares, con los colores de la C3. Usan Anton, una fuente estrecha y alta en mayúsculas, al estilo de DICE y Roberta's. Es una sustituta libre (OFL) de sus fuentes de pago.

- La cambian el titular del hero, los h2, los nombres de servicio de la ficha, las zonas, el teléfono de contacto y la cuenta atrás. Al ser estrecha, va más grande.
- El texto, los botones, las pestañas y el wordmark siguen en Schibsted.

**Prueba G2 (`index-g2.html`, 2026-11-23):** lo mismo que la G1, pero los titulares usan DM Serif Display, una fuente con remates al estilo de TOMO. Va en minúsculas, con la segunda línea del hero en cursiva.

Las dos fuentes se cargan de Google Fonts, como Schibsted. En producción se servirían desde el propio sitio.

Valoración (2026-11-23): de las tres, gustan F y G2.

**Prueba F+G2 (`index-fg2.html`, 2026-11-23):** es la C3 con el color de la F y los titulares de la G2, sin ningún otro cambio. Ahora mismo es la candidata de estilo, pero sigue siendo exploratoria y noche azul y Schibsted no quedan sustituidas en el BRANDBOOK.

Valoración (2026-11-23): antes de quedarse con G2 se quieren ver más opciones de titulares. Salen cuatro más, todas con el color de la F y con el mismo alcance que la G2 (titular del hero, h2, nombres de servicio, zonas, teléfono y cuenta atrás). El texto sigue en Schibsted.

**Prueba F+G3 (`index-fg3.html`):** Fraunces 600. Remates suaves y cálidos. Segunda línea del hero en cursiva.

**Prueba F+G4 (`index-fg4.html`):** Young Serif. Gruesa y amable, la más parecida a la Recife de TOMO. No tiene cursiva.

**Prueba F+G5 (`index-fg5.html`):** Gloock. Mucho contraste entre trazos gruesos y finos, con aire de cartel. No tiene cursiva.

**Prueba F+G6 (`index-fg6.html`):** Instrument Serif. Estrecha y editorial. Va más grande porque es fina, con la segunda línea del hero en cursiva. Ojo: ahora se usa mucho en webs de startups, y eso puede volver a dar el aire "IA" que se quiere evitar.

**Muestrario (`muestrario-titulares.html`):** pone las cinco opciones (G2 y G3 a G6) una al lado de otra, con la misma frase, el mismo color y el mismo texto. Sirve para compararlas de un vistazo. Cada tarjeta enlaza a su página completa.

Valoración (2026-11-23): de las cinco se elige la G3 (Fraunces). La candidata de estilo pasa a ser la F+G3 (`index-fg3.html`) y sustituye a la F+G2. Sigue siendo exploratoria: noche azul y Schibsted no quedan sustituidas en el BRANDBOOK hasta que se apruebe y se registre allí.

**Prueba H (`index-h.html`, 2026-11-23):** secciones de abajo sobre la F+G3. Busca quitar el aire "IA" que queda debajo de los servicios: menos tarjetas, píldoras y cajas redondeadas, y más filetes y tipografía. No cambia el contenido, los precios ni el texto, salvo lo que se indica.

- En escritorio, Incluido, Extras y Preguntas ponen el titular a la izquierda, que se queda fijo al bajar, y el contenido a la derecha.
- Se quitan los antetítulos que repetían el titular. El aviso de Incluido pasa al párrafo ("En fotomatón, videomatón y espejo…") y el titular de Extras pasa a "Extras para el photocall.".
- Incluido es una lista numerada (01–05, Fraunces cursiva) separada por filetes, en lugar de tarjetas.
- Extras es una carta de precios: nombre, puntos guía y precio en Fraunces.
- En Cómo funciona, los números de los pasos son grandes, en Fraunces cursiva.
- Los municipios de Zonas van como texto corrido separado por " · ", sin píldoras.
- El álbum de Opiniones es una página plana, sin sombra ni pliegue. La tira de ojos dibujada pasa a ser una tira real de muestra (`s66`), con un pie que aclara que es de otro evento y no corresponde a la dedicatoria. Antes de publicar la foto hace falta el permiso de las personas que salen. Sigue sin publicarse ninguna opinión inventada.
- El formulario de Contacto va sin caja, con campos de filete inferior. La cuenta atrás y el resguardo no cambian.

Sigue siendo exploratoria.

Valoración (2026-11-23): se elige la H. La candidata de estilo pasa a ser `index-h.html` (F+G3 con las secciones de abajo de la H). Sigue siendo exploratoria: noche azul y Schibsted no quedan sustituidas en el BRANDBOOK hasta que se apruebe y se registre allí. La E (casi sin animación) sigue pendiente de revisar en el PC.

**Prueba I (`index-i.html`, 2026-11-23):** parte de arriba sobre la H, con el mismo criterio de menos cajas y más filetes. No cambian los precios.

- Se quita la franja de cuatro datos bajo el hero ("Desde 350 €", "Álbum y USB", "Tu logo", "Animación"). Era el patrón típico de landing generada y repetía el hero y la sección Incluido.
- En Servicios se quita el antetítulo "Servicios y precios 2026". El año pasa a la nota: "Precios de 2026, sin IVA; pueden variar según la distancia.".
- Combinados deja de ser una caja negra redondeada. Pasa a ser una tabla sobre el papel, con un filete grueso arriba, el título en Fraunces y los precios en Fraunces.
- El hero, las pestañas y la tira que se imprime no cambian.

Sigue siendo exploratoria.

Valoración (2026-11-23): se elige la I. La candidata de estilo pasa a ser `index-i.html` (F+G3 con la H abajo y la I arriba). Sigue siendo exploratoria: noche azul y Schibsted no quedan sustituidas en el BRANDBOOK hasta que se apruebe y se registre allí. La E (casi sin animación) sigue pendiente de revisar en el PC.

## Prueba J (`index-j.html`, 2026-11-23): portada

Parte de `index-i.html` y solo toca el hero.

- El titular ocupa todo el ancho, en dos líneas en escritorio ("Fotomatón. *Videomatón.*" / "Espejo. 360.") y en tres en móvil.
- Los ojos quedan encima del titular, pequeños, como firma.
- El texto de entrada y un único botón de WhatsApp van en una misma fila. Se quita "Ver precios", porque Servicios empieza justo debajo.
- Las cuatro fotos van en una sola banda bajo el texto; en móvil, en rejilla de 2×2. Se mantienen pequeñas porque los originales miden 552 px.
- El fondo del hero pasa del casi negro de C3 (#07080C) a la noche de F.
- La intro de los ojos no cambia.

Comprobado a 1280×860 y a 375×812: sin desbordamiento horizontal ni errores de consola. En móvil, el botón de WhatsApp queda dentro de la primera pantalla.

Sigue siendo exploratoria.

Valoración (2026-11-23): se elige la J. La candidata de estilo pasa a ser `index-j.html`. Comentario del usuario: los ojos encima del titular no terminan de estar integrados; le gusta la idea, pero propone probar una intro de flash en lugar de los ojos.

## Prueba K (`index-k.html`, 2026-11-23): intro de flash

Parte de `index-j.html`. Solo cambian la intro y los ojos del hero.

- Se quitan los ojos de encima del titular. Los ojos se quedan donde nacen, en los puntos de las i del wordmark, y siguen en la cuenta atrás y en la tira de «¡Recibido!» del formulario.
- La intro dura unos 1,8 segundos (antes, unos 3). Aparece el wordmark, los puntos de las i parpadean una vez, como quien se prepara para la foto, y salta un único flash que se desvanece y deja ver la portada. Las fotos de la banda salen sobreexpuestas y se asientan, como recién disparadas.
- Es un solo destello, por debajo del límite de tres por segundo. Con movimiento reducido no hay intro. Se puede saltar con un clic o con Escape, igual que antes.
- Se mantiene una vez por sesión.

Comprobado a 1280×860 y a 375×812: sin desbordamiento ni errores de consola, y el flash termina oculto.

Sigue siendo exploratoria.

## Prueba K2 (`index-k2.html`, 2026-11-23): los puntos de las i como flash

Parte de `index-k.html`. Solo cambia el principio de la intro. Propuesta del usuario, para que sea más realista.

- `pimpim` aparece sin los puntos de las i.
- Los puntos aparecen uno tras otro (140 ms entre ellos), con un fundido corto y sin más efecto. Una primera versión los hacía nacer como destellos blancos, más grandes y con halo, pero al crecer se cortaban por arriba; el usuario pidió que aparecieran normal.
- Pausa breve, los puntos parpadean juntos y salta el flash que revela la portada, igual que en la K.
- Dura unos 2,1 segundos. Se mantienen el salto con clic o Escape, la intro una vez por sesión y la ausencia de intro con movimiento reducido. Al repetir la intro, los puntos vuelven a empezar ocultos.

Comprobado a 1280×860 y a 375×812: sin desbordamiento ni errores de consola, y la intro termina oculta con el flash retirado.

Sigue siendo exploratoria.

Valoración (2026-11-23): se elige la K2. La candidata de estilo pasa a ser `index-k2.html` (parte de la J, con la intro de flash y los puntos que aparecen sin destello). La E sigue pendiente de revisión en el PC.

## Prueba L (`index-l.html`, 2026-11-23): servicios explicados

Parte de `index-k2.html`. Solo cambia la sección de servicios. Comentario del usuario: salen las cuatro opciones y la animación funciona, pero los clientes no saben qué es cada cosa.

- Cada pestaña lleva, bajo el nombre, qué es en pocas palabras: «Fotos impresas al momento», «Fotomatón que también graba vídeo», «Te ves mientras posas» y «Vídeo girando a tu alrededor».
- La línea de descripción de cada ficha pasa a ser una explicación de dos frases (qué hacen los invitados y qué se llevan), seguida de tres puntos con lo que incluye.
- En móvil, la explicación y el precio van antes que la tira de muestra; antes, la tira ocupaba la pantalla entera antes de explicar nada.
- Los datos salen de las páginas de servicio del repo (`fotomaton.html`, `videomaton.html`, `fotomaton-espejo.html` y `plataforma-360.html`) y del dossier. Hay que confirmar dos detalles que no aparecen tal cual en esas fuentes: que en la plataforma 360 la GoPro gira alrededor de los invitados, y que el espejo imprime la foto al momento, como el fotomatón (la ficha no lo afirma; solo dice que lleva el diseño del evento).

Comprobado a 1280×860 y a 375×812: sin desbordamiento ni errores de consola.

Sigue siendo exploratoria.

## Prueba M (`index-m.html`, 2026-11-23): servicios con foto y vídeo

Parte de `index-l.html`. Solo cambia la ficha de cada servicio. Propuesta: enseñar cada dispositivo con material real, en tres piezas.

1. **El aparato:** foto 4:5 del dispositivo montado en un evento.
2. **En acción:** bucle vertical 9:16 de 6 a 8 s, sin sonido.
3. **Lo que se llevan:** la tira impresa en fotomatón y espejo (la de muestra que ya había, con su animación de impresora); en videomatón, un videomensaje real de 10 a 15 s con subtítulos; en la 360, el propio vídeo a cámara lenta.

Por ahora son huecos rayados que describen el plano que hay que grabar:

| Servicio | El aparato | En acción |
|---|---|---|
| Fotomatón | Montado, con el photocall y la mesa de atrezzo | Cogen el atrezzo, posan, cuenta atrás y la tira cae de la impresora |
| Videomatón | Con el micrófono de mano y la pantalla | Un invitado deja un videomensaje; plano de lado para ver la pantalla |
| Espejo | De cuerpo entero, montado y encendido | Desde detrás: se ven reflejados, tocan el espejo y salta la animación |
| Plataforma 360 | Con el brazo y la luz, montada en el salón | Plano abierto: el brazo gira alrededor de un grupo |

- En escritorio, las tres piezas van en fila sobre la explicación. En móvil van entre la explicación y lo que incluye, en una fila que se desliza con el dedo.
- En videomatón y 360 no hay tira, así que la impresora no se activa.
- Las piezas no llevan rótulo («El aparato», «En acción», «Lo que se llevan»): el usuario pidió quitarlos para que la ficha fuera menos textual.
- Requisitos al montar el material real: bucles en MP4 y WebM de 1,5 MB como mucho, imagen fija de portada, reproducción solo en la pestaña abierta y cuando está en pantalla, y foto fija con movimiento reducido. Las personas que salgan necesitan cesión de derechos de imagen (y consentimiento expreso si el material se usa en anuncios).
- Pendiente de confirmar, como en la L: el giro de la GoPro en la 360 y si el espejo imprime en tira.

Comprobado a 1280×860 y a 375×812: sin desbordamiento ni errores de consola.

Sigue siendo exploratoria. A la espera de los vídeos del usuario.

## Prueba M2 (`index-m2.html`, 2026-11-23): servicios con material real

Es la M con el material que ya existe en los huecos donde encaja. La M se mantiene como estaba.

| Pieza | Material | De dónde sale |
|---|---|---|
| Fotomatón, el aparato | Foto `assets/img/pimpim-fotomaton.webp` | La web actual |
| Videomatón, en acción | Vídeo `fotos/vm-accion.mp4` (7 s, 360×640, 291 KB) | Carpeta «Entre foto y foto». Volteado en horizontal porque la cámara graba en espejo, y recortado a 9:16 |
| Videomatón, lo que se llevan | Vídeo `fotos/vm-mensaje.mp4` (unos 258 KB) | Carpeta «Mensajes»: un invitado con el micrófono. Mismo volteo y recorte |
| 360, el aparato | Foto `assets/img/pimpim-plataforma-360.webp` | La web actual |
| 360, lo que se llevan | Vídeo `fotos/p360-video.mp4` (450×800, 1,38 MB) | Carpeta `360` (GoPro). Lleva el monograma de la boda |

- **Siguen como hueco:** el fotomatón en acción, las tres piezas del espejo y la 360 en acción. Los clips de la 360 que hay son todos desde la GoPro y no enseñan el brazo girando. La foto del videomatón está en el dossier (p. 7), pero hace falta el PDF original.
- **Formato de los vídeos:**
  - H.264 sin audio, con `+faststart`, más una imagen de portada `.jpg` del mismo nombre.
  - Solo hay MP4, no WebM.
- **Reproducción:**
  - Los vídeos solo se cargan cuando se ven y se pausan al salir de pantalla.
  - Cada uno tiene un botón de pausa.
  - Con movimiento reducido arrancan en pausa y se ve la portada.
- **Fuera de git:** los vídeos están en `fotos/`, que tiene `.gitignore`. Para verlos en otro equipo hay que regenerarlos desde las carpetas de eventos.
- **Antes de producción:**
  - Salen invitados reales, así que hace falta su cesión de derechos de imagen, y consentimiento expreso si el material va a anuncios.
  - Hay que valorar si el monograma puede aparecer.

Comprobado a 1280×860 y a 375×812: los vídeos se reproducen y la pausa funciona, sin desbordamiento ni errores de consola.

Sigue siendo exploratoria. Sustituye a la M solo si el usuario la aprueba.

Valoración (2026-11-24): de momento se elige la M2. La candidata de estilo pasa a ser `index-m2.html`: la K2 con los servicios explicados de la L y las tres piezas por servicio, con material real donde ya lo hay. Sigue siendo exploratoria. Faltan los huecos que no tienen material y la revisión de la E.
