# Vídeo personalizado para solicitudes de Bodas.net (octubre 2026)

**Estado:** `Provisional`. Es una propuesta con comprobaciones iniciales. No hay nada aprobado ni implementado.
**Fecha:** 2026-10-22.
**Origen:** idea de Juanjo en una sesión de Claude Code, el mismo día.

## La idea

Cuando llega una solicitud de Bodas.net, se responde con un enlace a una página hecha para esa pareja. La página tiene un vídeo que presenta Pimpim: es como el dossier, pero sin precios. El objetivo es que la pareja nos escriba por WhatsApp. Cuando contesta, se le envía el dossier con precios.

Texto de respuesta propuesto (borrador):

> Hola {nombre}: aún no nos conocemos y ya hemos preparado esto para ti. Imagina lo que podríamos hacer el día de tu boda. {enlace}
> Gracias por pensar en nosotros.

Notas sobre el texto: "Gracias por confiar en nosotros" se ha cambiado porque todavía no nos han contratado. El tono y la firma deben respetar el lenguaje de marca (`../brand/BRANDBOOK.md`).

## Decisiones tomadas por Juanjo (22/10/2026)

- **Vídeo base común** con los textos que cambian según la solicitud (nombre, fecha). No se genera un vídeo entero con IA para cada pareja.
- **Música de fondo hecha con IA.**
- **Locución con ElevenLabs.** Se dice el nombre, pero no la fecha, para poder reutilizar las locuciones.
- **Las locuciones se reutilizan.** Se genera una vez por nombre y se guarda.

Pendientes de decidir:
- Si la respuesta en Bodas.net la envía una persona o el sistema.
- La identidad visual del vídeo, porque la fase de marca sigue abierta.

## Recorrido propuesto

1. **Llega la solicitud.** Bodas.net envía un email de aviso al correo registrado del proveedor.
2. **Se leen los datos.** Del aviso se sacan el nombre, la fecha, el lugar y el servicio.
3. **Se crea la página.** Se genera un código aleatorio, por ejemplo `pimpimfotomatones.com/p/k7m2qx`. El nombre y la fecha **nunca** van en la dirección.
4. **Se monta el vídeo:**
   - vídeo base;
   - texto en pantalla con el nombre y la fecha;
   - locución del nombre sacada de la caché, o generada y guardada si es la primera vez;
   - música fija.
5. **Se prepara la respuesta** en Bodas.net con el enlace. Al principio la revisa y la envía una persona.
6. **La pareja abre la página.** Queda registrado que la ha visitado, lo que sirve como señal para hacer seguimiento.
7. **La pareja pulsa el botón de WhatsApp.** El chat se abre con un mensaje ya escrito que incluye el código, así sabemos quién es. Entonces se le envía el dossier.

Variante más barata para empezar: los pasos 3 y 7 con un vídeo genérico y el nombre solo como texto en la página. Sirve para medir si la pareja abre la página y si escribe, antes de invertir en el montaje del vídeo.

## Comprobaciones (22/10/2026)

### Bodas.net

- Las [Condiciones Legales](https://www.bodas.net/condiciones-legales.php) (última actualización: febrero de 2024) prohíben insertar datos de contacto en campos distintos de los previstos para ello en los formularios (sección 2.3). Bodas.net puede editar los contenidos que lo incumplan (2.4).
- Las condiciones **no dicen expresamente** si un proveedor puede incluir un enlace a su web en la respuesta a una solicitud. No aparece ninguna norma pública sobre esto.
- **API:** no se ha encontrado ninguna API pública para proveedores. Según su formulario de alta, las solicitudes llegan como notificación al email registrado. Hay que contar con leer ese email.
- **Pendiente:** preguntar a la persona asesora de Bodas.net (hubo una llamada el 30/09/2026) si se puede incluir un enlace y un número de WhatsApp en la respuesta, y si eso penaliza la posición o la métrica de respuesta. También mirar cómo se ven en el panel las respuestas actuales que llevan teléfono.

### ElevenLabs: locución

- Fuentes de terceros coinciden en que el **plan gratuito no permite uso comercial** y que todos los planes de pago (Starter y superiores) sí. Falta confirmarlo en las condiciones oficiales.
- **Lo generado mientras se tiene un plan de pago mantiene las condiciones de ese plan** aunque luego se baje de plan o se cancele: lo dicen las condiciones de Eleven Music (1.5) y fuentes de terceros sobre la locución. Esto encaja con generar ahora una biblioteca de nombres y reutilizarla después.
- **De dónde sale la promoción.** Viene de la Claude Startup Stack, las ofertas de terceros del programa Claude Startups (ver `C:\Users\jjguerrero\AI_CONTEXT\claude-cuentas-y-facturacion.md`, sección 9).
  - La prensa y la [subvención para startups de ElevenLabs](https://elevenlabs.io/blog/elevenlabs-startup-grants-just-got-bigger-now-12-months-and-over-680-hours-of-conversational-ai-audio) hablan de **12 meses y 33 M de créditos**, no de 6 meses. El plazo de 6 meses es el de los 1.000 USD de crédito de la API de Claude, que caducan el 9/4/2027.
  - La página de ElevenLabs dice que la cuenta se mejora en cuanto la aceptan, pero **no nombra el plan ni habla de licencia comercial**.
  - Al terminar se puede pasar a un plan de pago o dejar de usarlo, sin compromiso.
- **Confirmado en la Console (22/10/2026):** «12 months free + 33M characters», unas 600 horas de audio.
  - Es una por empresa y se puede canjear hasta el 30/09/2027.
  - Es para fundadores a tiempo completo de startups de menos de 25 empleados. No pueden pedirla agencias ni consultoras, ni empresas que hagan proyectos para menores de 18 años.
  - Se pide como solicitud de subvención («grant application»). Juanjo envió la solicitud el 22/10/2026 y está pendiente de que ElevenLabs responda. ElevenLabs confirmó la recepción ese mismo día y dijo que respondería «en las próximas semanas», más despacio en las que llegan por Claude Startups. Mientras tanto, la prueba se hace con la cuenta gratuita, solo para uso interno.
- **Pendiente:** Al canjearla, confirmar en ElevenLabs qué plan queda activo y que permite uso comercial. **No canjearla hasta tener aprobada la prueba**, porque el plazo empieza a contar al canjear.
- **Voz:** usar una voz de la biblioteca de ElevenLabs con licencia comercial, o clonar la voz de alguien del equipo con su consentimiento. Clonar a un tercero sin consentimiento está prohibido.

### ElevenLabs: música

Según las [condiciones de Eleven Music](https://elevenlabs.io/eleven-music-model-specific-terms):

| Plan | Uso comercial | Atribución obligatoria |
| --- | --- | --- |
| Free | Sí, con exclusiones | Sí ("Created in collaboration with ElevenLabs") |
| Starter | Sí, con exclusiones | No |
| Creator / Pro | Sí, con exclusiones | No |

- Las exclusiones son cine, televisión, radio y videojuegos de estudio. **El uso online que planteamos sí está permitido.**
- Basta con generar una o dos pistas, revisarlas y reutilizarlas siempre.

### Histórico de solicitudes

**Ya hay automatización que lee las solicitudes.** El proyecto SecretarIA (`C:\Users\jjguerrero\repos\Pimpim\pimpim-secretaria`) tiene un Apps Script, `pollBodasnet`, que lee los avisos de Bodas.net en `pimpimfotomatones@gmail.com` cada pocos minutos. Saca estos campos:
- nombre, teléfono y email;
- fecha del evento, provincia, finca y comensales;
- comentarios.

Luego da de alta la solicitud en Supabase (`POST /v2/requests`), que la copia a la hoja `SOLICITUDES`. El aviso tiene el formato "{nombre} se ha puesto en contacto…". **El vídeo debería colgarse de ese flujo**, no de un lector de email nuevo.

Análisis de la hoja `SOLICITUDES` (22/10/2026). Se han leído las 299 filas y solo se han sacado recuentos; no se ha guardado ningún dato personal.

| Dato | Valor |
| --- | --- |
| Solicitudes | 299 (2024: 22 · 2025: 139 · 2026 hasta octubre: 138) |
| Procedentes de Bodas.net | 292 (98 %) |
| Con dos nombres ("X y Y") | 5. **Casi siempre llega un solo nombre** |
| Nombres de pila distintos | 153, de los que 101 aparecen una sola vez |
| Cobertura de los nombres más frecuentes | Los 10 primeros cubren el 30 %; los 25, el 47 %; los 50, el 65 %; los 100, el 82 % |

Conclusiones:
- Con unas 140 solicitudes al año, generar la locución cuando hace falta cuesta muy poco.
- El histórico por sí solo no basta como biblioteca, porque siguen apareciendo nombres nuevos (un tercio sale una sola vez). Hay que precargar también una lista amplia del INE.

**Regla de coste de SecretarIA.** SecretarIA tiene una regla de coste 0 € en la que los créditos de prueba temporales no cuentan como gratuitos. Si el vídeo se integra allí, la promoción de ElevenLabs no vale como solución permanente. Por eso la biblioteca de locuciones tiene que estar generada y guardada antes de que acabe la promoción, y el vídeo tiene que poder salir sin locución.

## Biblioteca de locuciones

- **Qué se graba:** una frase corta de saludo por nombre, por ejemplo "Hola, Laura". El resto de la locución es común y la fecha solo aparece en texto. Así se reutiliza todo.
- **Clave de la caché:** el nombre normalizado (minúsculas, sin tildes en la clave, pero con la grafía correcta en el texto que se envía a ElevenLabs).
- **Caso de dos nombres** ("Laura y Pablo"):
  - opción A: una locución por pareja, generada cuando hace falta y guardada;
  - opción B: unir dos locuciones sueltas, con riesgo de que suene cortada.

  Según el histórico, solo 5 de 299 solicitudes traen dos nombres. Se usa el primer nombre y, en el caso raro de dos, la opción A.
- **Precarga:** antes de que acabe la promoción, generar los nombres más frecuentes de la franja de edad de quien se casa. La lista de partida sería la de nombres más frecuentes del INE por década de nacimiento (años 80 y 90), más los nombres que salgan del histórico. Si una frase ocupa unos 20 caracteres, 1.000 nombres son unos 20.000 caracteres: muy poco consumo. Hay que verificarlo con el precio real de créditos.
- **Nombres desconocidos:** si el nombre no está en la caché y ya no hay plan activo, el vídeo sale **sin locución del nombre** y solo con el texto en pantalla. Nunca se usa una locución equivocada.
- **Revisión:** escuchar la biblioteca por encima antes de usarla. La IA pronuncia mal algunos nombres, sobre todo los extranjeros, los compuestos o los diminutivos.

## Opciones técnicas (sin decidir)

| Pieza | Opción ligera | Opción más automática |
| --- | --- | --- |
| Montaje de vídeo | Remotion o ffmpeg en un script local | Servicio de montaje por encargo (Creatomate, Shotstack) |
| Página personalizada | Cloudflare Pages Functions + KV o D1 | Igual |
| Lectura de solicitudes | Revisión manual con un script de apoyo | Lectura automática del email de aviso |
| Envío de la respuesta | Manual, copiando el texto preparado | Solo si Bodas.net lo permite y la persona asesora lo confirma |

Alternativa sin montar un vídeo por pareja: un **único vídeo base** y, encima, en la página, el nombre y la fecha como texto animado más la locución del nombre como audio separado. Es más simple y rápida, pero el vídeo no se puede descargar ni compartir personalizado.

## Riesgos y requisitos

- **La web dejaría de ser estática.** Las páginas personalizadas necesitan funciones de servidor y un almacén de datos. Requiere una decisión de arquitectura aprobada (`../../AGENTS.md`, `../ai/COLLABORATION.md`).
- **Protección de datos:**
  - **Base legal:** medidas precontractuales a petición de la pareja, porque es ella quien pide presupuesto.
  - **Proveedores externos:** hace falta un contrato de encargado de tratamiento con cada proveedor que reciba datos (ElevenLabs solo recibe el nombre; el montaje de vídeo, si es un servicio externo).
  - **Plazo:** borrar la página y el vídeo a los 90 días.
  - **Buscadores:** las páginas llevan `noindex` y quedan fuera del sitemap.
  - **Información:** avisar en la política de privacidad.
- **Marca.** La identidad está en redefinición. El vídeo base debe ser provisional y sencillo, o esperar a que se cierren el logotipo y los colores.
- **Confianza.** Usar imágenes reales de eventos de Pimpim, no escenas generadas con IA que parezcan clientes reales.
- **Velocidad.** Muchas parejas piden presupuesto a varios proveedores a la vez. Si montar el vídeo retrasa la respuesta, se envía el enlace al momento y el vídeo se termina de montar después.

## Próximos pasos

1. **Juanjo:**
   - ver en la Console de Claude el texto de la oferta de ElevenLabs (plazo, créditos, plan) sin canjearla todavía;
   - preguntar a Bodas.net por los enlaces y el WhatsApp en las respuestas.
2. Cerrar el texto para un solo nombre, que es el caso casi universal según el histórico.
3. Prueba a mano: un vídeo base provisional, una pista de música y cinco locuciones de nombres frecuentes, para valorar la calidad antes de automatizar. **En curso desde el 22/10/2026:** el vídeo está montado. Con el plan gratuito, la API no da acceso a las voces de la biblioteca ni a la música. Juanjo ha elegido la voz Eva Dorado y espera a la subvención para generar el audio. Ver [`../brand/exploraciones/2026-10-22-video-bodas-net/LEEME.md`](../brand/exploraciones/2026-10-22-video-bodas-net/LEEME.md).
4. Si convence, decidir la arquitectura (funciones de Cloudflare) y registrarla antes de implementar.
