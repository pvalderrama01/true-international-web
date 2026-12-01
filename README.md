# True International: sitio web

Sitio estático en español e inglés para True International. Se publica en Netlify desde la carpeta `public/`.

- Español: `public/index.html`
- Inglés: `public/en/index.html`
- Páginas de agradecimiento del formulario: `public/gracias/` y `public/en/thanks/`

## Cómo está armado

| Parte | Dónde |
|---|---|
| Textos (ES y EN) y datos de contacto | `tools/content.py` |
| Plantilla de la página | `tools/template.html` |
| Ilustraciones (fila "de un chip a un tren", mapa, íconos) | `tools/graphics.py` |
| Estilos | `public/assets/site.css` |
| Menú y formulario | `public/assets/site.js` |
| Mapa (puntos y rutas) | `tools/make-map.mjs` genera `tools/map.json` |
| Imágenes para compartir en redes | `tools/og.py` genera `public/assets/og-*.png` |

## Cambiar un texto

1. Edita `tools/content.py`.
2. Genera el sitio: `pip install jinja2 && python3 tools/build.py`
3. Si cambiaste el título principal, regenera las imágenes para redes: `python3 tools/og.py`

## Publicación

- Proyecto de Netlify: `true-international` (https://true-international.netlify.app).
- El formulario de cotización usa Netlify Forms (formulario `cotizacion`). Para recibir cada solicitud por correo, activar un aviso en Netlify: Forms > Form notifications.
- Al conectar el dominio `trueinternational.us`, cambiar `BASE` en `tools/build.py` por `https://trueinternational.us` y volver a generar el sitio.

## Por confirmar antes de difundir el sitio

- Número de registro ITAR y su vigencia.
- Número de NVOCC ante la FMC y condiciones del seguro de carga.
- Que DGM está de acuerdo con que se le nombre como aliado.
- Redacción de la experiencia de Paulo Valderrama (Panalpina, proyectos portuarios y ferroviarios, Antonov).
- Dirección de la oficina de Miami (hoy la web solo dice "Miami, Florida").
- Que la oficina de Argentina es en Buenos Aires.
