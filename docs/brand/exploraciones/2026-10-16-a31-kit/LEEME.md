# Kit de validación del wordmark A3.1

**Estado:** `Provisional`. No es el logo aprobado. Sirve para validar la dirección de trabajo registrada en [`../../BRANDBOOK.md`](../../BRANDBOOK.md) (registro de versiones, 2026-10-16).

**Dirección:** **pimpim** en minúsculas, dos mitades idénticas, la **p** con el asta naciendo en el centro del ojo, esqueleto grotesca cálida, **peso Negra** (asta ≈ 23 % de la altura de x). La animación de impulso y respuesta no forma parte de estos archivos estáticos.

**Historial:** la primera versión del kit usaba el peso anterior, más fino. Con ella, 5 de 5 personas leyeron «pimpim» al primer intento. Esa versión está en el commit `d50747d`. El peso Negra todavía no se ha probado con personas.

## Contenido

| Archivo | Uso |
| --- | --- |
| `pimpim-a31-negro.svg` | Wordmark en negro, fondo transparente. Versión principal. |
| `pimpim-a31-blanco.svg` | Wordmark en blanco para fondos oscuros. Lleva el trazo un 4 % más fino para compensar la irradiación (el blanco sobre negro parece más grueso). Sobre fondo blanco se ve vacío. |
| `pimpim-a31-pequeno-negro.svg` | Versión para tamaños pequeños (por debajo de unos 48 px de ancho o 13 mm impresos), con un 12 % más de espacio entre letras. |
| `prueba-5-segundos.html` | Hoja A4 para la prueba de lectura: instrucciones y registro (página 1) y tres estímulos (páginas 2–4). |
| `tira-tamano-real.html` | Hoja A4 apaisada con cuatro tiras de 2 × 6 pulgadas para recortar y comparar con una tira real. |
| `pimpim-dos-puntos-negro.svg` / `pimpim-dos-puntos-blanco.svg` | Los dos puntos de las i, acercados. Recurso para tamaños donde el wordmark no cabe; siempre convive con el wordmark completo. |
| `favicon.svg`, `favicon.ico`, `favicon-16/32/48/180/512.png` | Favicon con los dos puntos en blanco sobre cuadrado negro redondeado. El de 180 px sirve como icono de acceso directo en iPhone. |
| `pimpim-apertura.svg` | Animación de apertura en bucle: los dos puntos aparecen y después suben las letras. Se abre en el navegador; respeta el movimiento reducido. |
| `generar_svg.py` | Script que genera todos los SVG, PNG e ICO. Uso: `python -I generar_svg.py <carpeta de salida>`. Los PNG necesitan Pillow. |

## Cómo usarlo

1. Abre los HTML en el navegador desde esta carpeta (deben estar junto a los SVG) e imprime al 100 % («Tamaño real», sin ajustar a la página). En la tira, comprueba con una regla que la barra mide 50 mm.
2. Repite la prueba de cinco segundos con el peso Negra, idealmente con 8–10 personas distintas de las de la primera ronda, siguiendo la página 1. No enseñes esa página a los participantes.
3. Compara las tiras recortadas con una tira real de un evento y con la tira del peso anterior, y anota qué tamaño de logo funciona mejor.
4. Registra los resultados en el registro de versiones del brandbook.

## Limitaciones

- Los SVG salen de la construcción por parámetros de la exploración. Ya llevan algunas correcciones ópticas: curvas que sobresalen, trazos horizontales más finos, compensación en negativo y versión pequeña. Faltan los adelgazamientos en las uniones de la m, el kerning fino y el dibujo de la Fase 5.
- El formato de tira de 2 × 6 pulgadas es una suposición. Hay que confirmarlo con la plantilla real ([`../../HERITAGE_AUDIT.md`](../../HERITAGE_AUDIT.md) §17, punto 4).
- La carpeta `docs/` no se publica con la web: el flujo de despliegue solo copia los HTML de la raíz, `assets/` y los archivos estáticos principales.
