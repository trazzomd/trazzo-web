# Web de Trazzo · cómo publicarla y hacer que te encuentren

## Qué hay

- `docs/`: la web lista para subir (13 páginas, sitemap, robots, imágenes y estilos).
- `src/build.py`: el generador. Si cambia un texto, el dominio o el correo, se edita aquí y se vuelve a generar.

**Páginas:** inicio, diseño de marca, diseño gráfico, marketing digital, estudios de mercado, estudios para clínicas, la agencia, contacto, aviso legal, blog y 3 artículos.

**SEO ya incluido:**
- un título y una descripción distintos en cada página;
- una URL limpia por servicio;
- datos estructurados para Google: empresa, servicios, preguntas frecuentes, artículos y migas de pan;
- sitemap y robots;
- enlaces internos entre servicios y artículos;
- imagen para compartir en redes;
- web rápida y adaptada a móvil.

## Antes de publicar (3 datos)

1. **Dominio.** Comprueba si puedes recuperar el antiguo. Si no, compra uno nuevo, por ejemplo trazzo.es o trazzo.studio (10–15 €/año en cualquier registrador).
2. **Correo de contacto.** Mejor uno con tu dominio (hola@tudominio). Si no, el que uses para Trazzo.
3. **NIF** para el aviso legal: sustituye «[completar]».

Vuelve a generar la web con tus datos:

```bash
CONTACT_MAIL=tu@correo BASE_URL=https://tudominio python3 src/build.py
```

## Publicar gratis (opción recomendada: Cloudflare Pages o Netlify)

1. Crea una cuenta gratuita en Netlify o Cloudflare Pages.
2. Sube la carpeta `docs` arrastrándola (Netlify Drop) o conecta un repositorio de GitHub.
3. En la configuración del sitio, añade tu dominio y sigue las instrucciones para apuntarlo (DNS).
4. Activa HTTPS (es automático).

## Para que Google te encuentre

1. Da de alta el dominio en **Google Search Console** y envía `https://tudominio/sitemap.xml`.
2. Pon el enlace de la web en tu perfil de LinkedIn, tu firma de correo y tus propuestas.
3. **Publica un artículo al mes.** Ideas con búsquedas reales y poca competencia:
   - Cuánto cuesta diseñar una marca para una pyme (con rangos orientativos).
   - Rebranding: cuándo cambiar la imagen de tu empresa.
   - Cómo elegir los colores de tu marca.
   - Mystery shopping: qué es y cómo se hace.
   - Cómo analizar a tu competencia en una tarde.
   - Manual de marca para franquicias: qué debe incluir.
4. **Consigue enlaces:** directorios de diseñadoras y agencias (Sortlist, Clutch), artículos invitados en blogs de marketing y, si Rockinpixels lo ofrece, un repaso de SEO técnico.
5. **Proyectos:** añade una página de proyectos solo con trabajos que tengas permiso por escrito para enseñar. Revisa antes las cláusulas de confidencialidad de cada contrato.
