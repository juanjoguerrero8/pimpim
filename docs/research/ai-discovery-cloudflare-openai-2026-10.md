# Descubrimiento por IA: piloto Cloudflare + OpenAI (octubre 2026)

**Estado:** `Provisional` — análisis de investigación. Ninguna recomendación está aprobada ni implementada.
**Fecha:** 2026-10-15.
**Fuentes:**

- Artículo: <https://blog.cloudflare.com/cloudflare-openai-discovery-agentic-web> (Cloudflare Blog, 15/10/2026).
- Un tuit en español que resumía el artículo (pegado en la conversación; autor no registrado). Solo sirve como señal de interés, no como fuente.
- Comprobación de la web en producción y del repositorio realizada el mismo día.

## Qué dice realmente el artículo

- Cloudflare y OpenAI llevan desde julio de 2026 un piloto de investigación: Cloudflare pasa a OpenAI **señales de su red** para que el crawler de búsqueda de OpenAI descubra páginas que no conocía.
- Participa un grupo de webs equivalente a **~1 % de la red de Cloudflare**. Han entrado en el índice de búsqueda de OpenAI **cientos de millones** de páginas nuevas (el tuit dice "más de 100M", que se queda corto pero es coherente).
- Las señales son **metadatos** (qué URLs existen, si han cambiado, si son 404, redirecciones o duplicados). No se comparte el contenido de las páginas ni se usa para entrenar modelos.
- OpenAI evalúa y ordena las páginas **por su cuenta**. Que te descubran no significa que te citen ni que te posicionen.
- Filtran específicamente: URLs inexistentes, webs que redirigen cualquier dirección a la portada y **copias del mismo contenido**.
- También prueban "señales de cambio" para volver a rastrear solo lo que cambia.
- La señal no da permiso de acceso: las decisiones del dominio (robots.txt, AI Crawl Control) siguen mandando.
- El artículo **no explica cómo apuntarse** al piloto. No hay ninguna acción de alta que podamos hacer hoy.

### Sobre el tuit

"El SEO de los backlinks se está muriendo" es una extrapolación del autor. El artículo solo dice que páginas útiles con pocos enlaces pueden ser descubiertas. Lo que sí respalda: para que te encuentren y te citen importa que la página tenga **información concreta y propia** (precios, qué incluye, zona, condiciones). Las cuentas que recomienda el tuit no se han evaluado.

## Estado real de Pimpim (comprobado el 15/10/2026)

| Punto | Producción (`www.pimpimfotomatones.com`) | Repositorio |
| --- | --- | --- |
| Servida por Cloudflare | Sí (`server: cloudflare`) | Preparada para Cloudflare Pages |
| Versión de la web | Web antigua (título "Fotomatón en Madrid para bodas") | ~30 páginas: servicios, extras, bodas, 13 municipios, opiniones |
| `robots.txt` | Solo el preámbulo de *content signals* de Cloudflare, sin directivas ni `Sitemap` | `Allow: /` + `Sitemap` |
| `sitemap.xml` | 404 | Existe, sin `<lastmod>` |
| Datos estructurados (JSON-LD) | Ninguno | `LocalBusiness`, `Service`, `Offer` y `FAQPage` en portada; `LocalBusiness` en páginas locales |
| `/fotomaton.html` | 404 | Existe |

Conclusión: estar en Cloudflare nos coloca en la red adecuada, pero **lo que hoy pueden descubrir los crawlers es la web antigua**. Es una decisión deliberada: la versión del repositorio no se publica hasta que se renueve su apariencia (fase de marca, `brand/BRANDBOOK.md`).

## Recomendaciones (propuestas, sin aprobar)

Las recomendaciones 3 a 7 tratan de **contenido y estructura, no de apariencia**: pueden prepararse en el repositorio en paralelo al rediseño y deben sobrevivir a él. Las URLs actuales del repositorio, sus textos concretos y sus datos estructurados se deben conservar al aplicar el nuevo diseño.

1. **Al publicar el rediseño, hacerlo con el sitemap, el schema y las URLs del repositorio.** Si alguna URL de la web antigua desaparece, redirigirla con 301 a su equivalente; nunca a la portada.
2. **Revisar en el panel de Cloudflare** (se puede hacer ya, no depende del rediseño) (no se ha podido comprobar desde aquí):
   - **AI Crawl Control:** permitir los bots de búsqueda y de usuario (`OAI-SearchBot`, `ChatGPT-User` y sus equivalentes en otros motores). Decidir aparte si se bloquean los bots de entrenamiento (`GPTBot`, etc.).
   - **Robots gestionado / content signals:** declarar de forma explícita `search=yes` y `ai-input=yes`, y decidir `ai-train`. Hoy no se declara ninguna señal (neutral).
   - Comprobar que ningún ajuste de "bloquear bots de IA" esté cortando el acceso a la búsqueda.
3. **Información concreta en cada página de servicio**: precio desde, duración, qué incluye, zona y desplazamiento, antelación, necesidades de montaje (espacio, enchufe) y FAQ propia. Hoy solo `index.html` y `videomaton.html` tienen FAQ. Responder a preguntas reales del tipo "¿cuánto cuesta un fotomatón para una boda en Guadalajara?".
4. **Diferenciar las 13 páginas de municipios.** Comparten plantilla y descripción casi idéntica. El piloto filtra explícitamente las copias del mismo contenido. O llevan contenido local propio (fincas o salones donde se ha trabajado, desplazamiento, eventos reales) o conviene agruparlas.
5. **Señales de cambio:** añadir `<lastmod>` real al sitemap y mantenerlo al día. Valorar *Crawler Hints* / IndexNow de Cloudflare y dar de alta Bing Webmaster Tools (parte de la búsqueda de ChatGPT se apoya en Bing; verificar antes de dar por hecho el alcance).
6. **Higiene de URLs:** 404 reales (no redirigir todo a la portada), una sola URL canónica por página (`www` frente a dominio raíz y con o sin `.html`).
7. **Medir el tráfico de IA:** distinguir las visitas con referrer `chatgpt.com`, `perplexity.ai`, `gemini.google.com`, `copilot.microsoft.com` o `utm_source=chatgpt.com`. Se puede ampliar la atribución que ya existe en `script.js` (`pimpim_attribution_v1`) para guardar el referrer de IA en el formulario, siguiendo `paid-ads-measurement-plan.md` y las reglas de GDPR/LOPD.

## Fuera de alcance o de baja prioridad

- `llms.txt`: el artículo no lo menciona. No es prioritario para una web local de servicios.
- Unirse al piloto: no hay un procedimiento público.

## Siguiente paso práctico

Mientras avanza el rediseño: revisar los ajustes de AI Crawl Control y del robots gestionado en el panel de Cloudflare, y preparar el contenido concreto y las FAQ de las páginas de servicio (puntos 3 y 4), que no dependen de la apariencia.
