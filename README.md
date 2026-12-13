# Manual de Usuario — Módulo de Barbería (jate-erp)

Sitio publicado: https://franciscohiguera1975.github.io/jate-erp-manual-barberia/

## Estructura

- `00-introduccion.md` … `09-preguntas-frecuentes.md` — contenido fuente en Markdown.
- `images/` — capturas de pantalla reales del sistema.
- `build/generate.py` — genera las páginas `.html` publicadas a partir del Markdown
  (usa `pandoc`), con el layout de barra lateral + "En esta página" + tema oscuro de jate-erp.
- `*.html`, `index.html` — páginas generadas, servidas tal cual por GitHub Pages
  (ver `.nojekyll` — no pasan por Jekyll).

## Regenerar las páginas

```bash
python3 build/generate.py
```
