# Kit de validación del wordmark A3.1

**Estado:** `Provisional`. No es el logo aprobado. Sirve para validar la dirección de trabajo registrada en [`../../BRANDBOOK.md`](../../BRANDBOOK.md) (registro de versiones, 2026-10-16).

**Dirección:** **pimpim** en minúsculas, dos mitades idénticas, la **p** con el asta naciendo en el centro del ojo, esqueleto grotesca cálida. La animación de impulso y respuesta no forma parte de estos archivos estáticos.

## Contenido

| Archivo | Uso |
| --- | --- |
| `pimpim-a31-negro.svg` | Wordmark en negro, fondo transparente. |
| `pimpim-a31-blanco.svg` | Wordmark en blanco, fondo transparente. Se ve vacío sobre fondo blanco; úsalo sobre fondo oscuro. |
| `prueba-5-segundos.html` | Hoja A4 para la prueba de lectura: instrucciones y registro (página 1) y tres estímulos (páginas 2–4). |
| `tira-tamano-real.html` | Hoja A4 apaisada con cuatro tiras de 2 × 6 pulgadas para recortar y comparar con una tira real. |

## Cómo usarlo

1. Abre los HTML en el navegador desde esta carpeta (deben estar junto a los SVG) e imprime al 100 % («Tamaño real», sin ajustar a la página). En la tira, comprueba con una regla que la barra mide 50 mm.
2. Haz la prueba de cinco segundos con 8–10 personas siguiendo la página 1. No enseñes esa página a los participantes.
3. Compara las tiras recortadas con una tira real de un evento y anota qué tamaño de logo funciona mejor.
4. Registra los resultados en el registro de versiones del brandbook.

## Limitaciones

- Los SVG salen de la construcción por parámetros de la exploración. No tienen todavía el dibujo fino, el kerning ni las correcciones ópticas de la Fase 5.
- El formato de tira de 2 × 6 pulgadas es una suposición. Hay que confirmarlo con la plantilla real ([`../../HERITAGE_AUDIT.md`](../../HERITAGE_AUDIT.md) §17, punto 4).
- El script que genera los SVG no está en el repositorio. Los SVG se pueden regenerar desde las exploraciones publicadas o redibujar en la Fase 5.
- La carpeta `docs/` no se publica con la web: el flujo de despliegue solo copia los HTML de la raíz, `assets/` y los archivos estáticos principales.
