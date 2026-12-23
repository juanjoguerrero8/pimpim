# Cambio de dominio a la web nueva

Preparación para que `www.pimpimfotomatones.com` pase de la web anterior (Google Sites) a la de este repositorio (Cloudflare Pages). **Nada de esto está activado.** Las reglas de `_redirects` solo actúan en un despliegue de Cloudflare Pages; GitHub Pages las ignora.

## Direcciones antiguas

Inventario del 22/12/2026, sacado de los enlaces de la web anterior.

| Dirección antigua | Destino | Motivo |
| --- | --- | --- |
| `/` | `/` | Misma dirección |
| `/home` | `/` | Portada |
| `/presupuesto` | `/#presupuesto` | Formulario de presupuesto |
| `/contactar` | `/#presupuesto` | No hay página de contacto; el formulario cumple esa función |
| `/trabajos` | `/eventos` | Página de trabajos y eventos |
| `/trabajos/*` | `/eventos` | Subpáginas de eventos concretos, sin equivalente propio |
| `/sobre-nosotros` | `/quienes-somos` | Misma función |
| `/opiniones` | `/opiniones` | Misma dirección, sin regla |
| `/politica-privacidad` | `/privacidad` | Misma función |
| `/blog` | `/` | Página vacía en la web anterior |

Las redirecciones son 301 (permanentes) y conservan los parámetros de campaña, como `utm_source`. Si el rediseño cambia el nombre de `eventos.html`, `quienes-somos.html` o `privacidad.html`, o el ancla `#presupuesto`, hay que actualizar `_redirects`.

## Antes del día del cambio

- [ ] Fotos, vídeos y textos definitivos, incluida la política de privacidad.
- [ ] Desactivar en Cloudflare Pages los [despliegues automáticos de producción](https://developers.cloudflare.com/pages/configuration/branch-build-controls/) antes de corregir la compilación. Si no, cada cambio en `main` se desplegaría solo.
- [ ] Configurar la compilación del proyecto en Cloudflare Pages (**Settings**, **Build**). Sin comando de compilación, el despliegue falla con `Output directory "public" not found`.
  - Comando de compilación:

    ```bash
    npm run build:css && mkdir -p public && cp -R *.html styles.min.css script.js favicon.ico robots.txt sitemap.xml _headers _redirects assets public/
    ```

  - Directorio de salida: `public`. Así se publica solo la web; con la raíz del repositorio también quedarían accesibles la documentación y los scripts.
  - Si la web nueva cambia de estructura o de herramienta, revisar este comando.
- [ ] Comprobar que el despliegue termina sin errores desde la rama de producción.
- [ ] Decidir el formato de las URL. Cloudflare Pages redirige `/fotomaton.html` a `/fotomaton`, mientras que las canonical y el sitemap usan `.html`. Conviene que apunten a la dirección final, sin extensión.
- [ ] Exportar de Google Search Console las páginas con clics o enlaces y añadir a `_redirects` las que falten en la tabla.
- [ ] Ejecutar la comprobación de más abajo contra la dirección `*.pages.dev`.
- [ ] Enviar un presupuesto de prueba desde esa dirección.
- [ ] Anotar, fuera del repositorio, los registros DNS actuales de `www` y del dominio sin `www`. Son la vuelta atrás.

## Día del cambio

1. Confirmar que el último despliegue de producción en Cloudflare Pages es el correcto.
2. En Cloudflare, abrir **Workers & Pages**, el proyecto y **Custom domains**, y añadir `www.pimpimfotomatones.com`. Hay que hacerlo desde ahí: apuntar el DNS a mano sin añadir antes el dominio al proyecto da un error 522.
3. Revisar el cambio de DNS que propone Cloudflare: solo debe cambiar el registro de `www`. No tocar los registros de correo (MX, SPF, DKIM, DMARC).
4. Esperar a que el dominio aparezca como activo y con certificado.
5. Comprobar que el dominio sin `www` lleva a `https://www.pimpimfotomatones.com/`. En la revisión del 22/12/2026 no respondía. `_redirects` no puede resolverlo: hacen falta un registro DNS con proxy para el dominio sin `www` y una [regla de redirección](https://developers.cloudflare.com/rules/url-forwarding/) en Cloudflare.
6. Ejecutar la comprobación contra el dominio.
7. Probar en un móvil la portada, el menú, WhatsApp y el envío del formulario.
8. Enviar `https://www.pimpimfotomatones.com/sitemap.xml` en Search Console. No hace falta la herramienta de cambio de dirección, porque el dominio es el mismo.
9. Actualizar los enlaces de los anuncios y perfiles que apunten a direcciones antiguas.

### Comprobación

```bash
BASE=https://www.pimpimfotomatones.com
for ruta in / /home /presupuesto /contactar /trabajos /trabajos/prueba /sobre-nosotros /opiniones /politica-privacidad /blog; do
  curl -sL -o /dev/null -w "$ruta -> %{http_code} %{url_effective} (%{num_redirects} saltos)\n" "$BASE$ruta"
done
```

Todas deben acabar en 200, con un salto como máximo, y en el destino de la tabla.

## Vuelta atrás

Si algo grave falla, quitar el dominio personalizado del proyecto de Pages y restaurar los registros DNS anotados. No dar de baja la web anterior hasta que la nueva lleve unas semanas estable. Los navegadores pueden recordar las redirecciones 301, así que quien ya haya visitado una dirección antigua puede seguir yendo a la nueva.

## Después

- Primera semana: revisar en Search Console los errores 404 y añadir las redirecciones que falten.
- Mantener las redirecciones al menos un año.

## Referencias

- [Redirecciones en Cloudflare Pages](https://developers.cloudflare.com/pages/configuration/redirects/)
- [Cómo sirve las páginas Cloudflare Pages](https://developers.cloudflare.com/pages/configuration/serving-pages/)
- [Dominios personalizados](https://developers.cloudflare.com/pages/configuration/custom-domains/)
