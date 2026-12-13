#!/usr/bin/env python3
"""Generates the styled static docs site for the Barbería manual, mirroring
the layout of /home/higuera/Documents/projects/workshop-ia/taller-web
(header + left "Módulos" nav + right "En esta página" TOC + main content),
but themed with jate-erp's own dark palette instead of the UTE blue theme,
and titled for this module instead."""
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from pages import PAGES  # noqa: E402

SRC_DIR = Path("/home/higuera/Documents/projects/erp/codes/docs/manual_usuario")
OUT_DIR = Path("/tmp/manual-barberia-repo")

SITE_TITLE = "JATE — Módulo Barbería"
SITE_SUBTITLE = "Manual de usuario · Registro de barberos, agenda, comisiones y liquidaciones"

CSS = """
:root {
  --jate-bg: #0b0f19;
  --jate-bg-elevated: #10182b;
  --jate-bg-card: #161f35;
  --jate-border: #232d45;
  --jate-text: #e7eaf2;
  --jate-text-secondary: #9aa5bd;
  --jate-accent: #3b82f6;
  --jate-accent-light: #60a5fa;
  --jate-success: #22c55e;
  --jate-danger: #f87171;
  --sidebar-width: 290px;
  --toc-width: 240px;
  --code-bg: #0d1424;
}

* { box-sizing: border-box; }

body {
  font-family: 'Roboto', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
  margin: 0;
  background: var(--jate-bg);
  color: var(--jate-text);
  line-height: 1.65;
  display: flex;
  flex-direction: column;
  min-height: 100vh;
}

header {
  background: var(--jate-bg-elevated);
  color: var(--jate-text);
  padding: 1rem 2rem;
  display: flex;
  align-items: center;
  flex-wrap: wrap;
  gap: 1.25rem;
  box-shadow: 0 2px 14px rgba(0, 0, 0, 0.35);
  position: sticky;
  top: 0;
  z-index: 1000;
  border-bottom: 3px solid var(--jate-accent);
}

.logo-badge {
  width: 52px;
  height: 52px;
  border-radius: 10px;
  background: linear-gradient(135deg, var(--jate-accent) 0%, var(--jate-accent-light) 100%);
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: 700;
  font-size: 1.1rem;
  color: #fff;
  flex-shrink: 0;
  letter-spacing: 0.5px;
}

.header-text { flex: 1; min-width: 200px; }

h1.header-title {
  font-size: 1.3rem;
  margin: 0;
  font-weight: 500;
  color: #fff;
}

.header-subtitle {
  font-size: 0.85rem;
  color: var(--jate-text-secondary);
  margin: 2px 0 0;
}

.container {
  display: flex;
  flex: 1;
  max-width: 1400px;
  margin: 0 auto;
  width: 100%;
}

.sidebar {
  width: var(--sidebar-width);
  background: var(--jate-bg-elevated);
  padding: 1.5rem;
  height: calc(100vh - 86px);
  position: sticky;
  top: 86px;
  overflow-y: auto;
  border-right: 1px solid var(--jate-border);
  flex-shrink: 0;
}

.toc-sidebar {
  width: var(--toc-width);
  padding: 1.5rem 1.5rem 1.5rem 0;
  height: calc(100vh - 86px);
  position: sticky;
  top: 86px;
  overflow-y: auto;
  flex-shrink: 0;
}

.sidebar h3, .toc-sidebar h3 {
  font-size: 0.82rem;
  color: var(--jate-text-secondary);
  margin-top: 1.5rem;
  margin-bottom: 0.5rem;
  text-transform: uppercase;
  letter-spacing: 0.6px;
  padding-bottom: 0.5rem;
  border-bottom: 2px solid var(--jate-accent);
}

.sidebar h3:first-child, .toc-sidebar h3:first-child { margin-top: 0; }

.modules-list ul, .toc-list ul {
  list-style: none;
  padding: 0;
  margin: 0;
}

.modules-list li, .toc-list li { margin-bottom: 0.25rem; }

.modules-list a, .toc-list a {
  text-decoration: none;
  color: var(--jate-text-secondary);
  font-size: 0.88rem;
  display: block;
  padding: 6px 10px;
  border-radius: 6px;
  transition: all 0.15s;
}

.modules-list a:hover, .toc-list a:hover, .toc-list a.active {
  background: rgba(59, 130, 246, 0.14);
  color: var(--jate-accent-light);
}

.modules-list a.current {
  background: var(--jate-accent);
  color: #fff;
  font-weight: 500;
}

main {
  flex: 1;
  min-width: 0;
  padding: 2rem 3rem;
  max-width: 820px;
}

main h1 {
  font-size: 1.7rem;
  color: #fff;
  margin-top: 0;
  padding-bottom: 0.75rem;
  border-bottom: 2px solid var(--jate-border);
}

main h2 {
  color: #fff;
  font-size: 1.25rem;
  border-bottom: 1px solid var(--jate-border);
  padding-bottom: 0.5rem;
  margin-top: 2.5rem;
}

main h3 {
  color: var(--jate-accent-light);
  margin-top: 1.5rem;
  font-size: 1.05rem;
}

p { margin-bottom: 1rem; color: var(--jate-text); }

a { color: var(--jate-accent-light); }

strong { color: #fff; }

img {
  max-width: 100%;
  border-radius: 8px;
  border: 1px solid var(--jate-border);
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.35);
  margin: 0.5rem 0;
}

figure { margin: 1.5rem 0; }
figcaption {
  font-size: 0.82rem;
  color: var(--jate-text-secondary);
  margin-top: 0.4rem;
  text-align: center;
}

pre {
  position: relative;
  background: var(--code-bg);
  padding: 1rem;
  border-radius: 8px;
  overflow-x: auto;
  box-shadow: inset 0 0 0 1px var(--jate-border);
  margin: 1.5rem 0;
}

code { font-family: 'Consolas', 'Monaco', monospace; }

p code, li code {
  background: var(--jate-bg-card);
  color: #ffb38a;
  padding: 2px 6px;
  border-radius: 4px;
  font-size: 0.9em;
  border: 1px solid var(--jate-border);
}

button.copy-btn {
  position: absolute;
  top: 10px;
  right: 10px;
  background: rgba(255, 255, 255, 0.08);
  color: #fff;
  border: 1px solid rgba(255, 255, 255, 0.18);
  padding: 4px 10px;
  font-size: 12px;
  cursor: pointer;
  border-radius: 4px;
  transition: background 0.2s;
}

button.copy-btn:hover { background: rgba(255, 255, 255, 0.18); }

blockquote {
  padding: 1rem 1.25rem;
  border-radius: 8px;
  margin: 1.25rem 0;
  border-left: 4px solid var(--jate-accent);
  background: var(--jate-bg-card);
  color: var(--jate-text);
}
blockquote p:last-child { margin-bottom: 0; }

table {
  border-collapse: collapse;
  width: 100%;
  margin: 1.5rem 0;
  font-size: 0.92rem;
}

th, td {
  border: 1px solid var(--jate-border);
  padding: 8px 12px;
  text-align: left;
}

th { background: var(--jate-bg-card); color: #fff; }
tr:nth-child(even) { background: rgba(255, 255, 255, 0.02); }

.table-wrap { overflow-x: auto; }

hr { border: none; border-top: 1px solid var(--jate-border); margin: 2rem 0; }

footer {
  text-align: center;
  padding: 2rem;
  background: var(--jate-bg-elevated);
  color: var(--jate-text-secondary);
  border-top: 1px solid var(--jate-border);
  margin-top: auto;
  font-size: 0.85rem;
}

@media (max-width: 1150px) {
  .toc-sidebar { display: none; }
}

@media (max-width: 1024px) {
  .container { flex-direction: column; }
  .sidebar {
    width: 100%;
    height: auto;
    position: static;
    border-right: none;
    border-bottom: 1px solid var(--jate-border);
  }
  main { padding: 1.5rem; max-width: 100%; }
}

@media (max-width: 640px) {
  header { padding: 1rem; gap: 0.75rem; }
  .logo-badge { width: 42px; height: 42px; font-size: 0.9rem; }
  h1.header-title { font-size: 1.05rem; }
  main { padding: 1rem; }
}
"""

SCRIPT = """
document.querySelectorAll('.copy-btn').forEach(btn => {
  btn.addEventListener('click', () => {
    const codeBlock = btn.nextElementSibling;
    const code = codeBlock.innerText;
    navigator.clipboard.writeText(code).then(() => {
      const originalText = btn.innerText;
      btn.innerText = 'Copiado';
      setTimeout(() => { btn.innerText = originalText; }, 2000);
    });
  });
});

const sections = document.querySelectorAll('main section[id]');
if (sections.length) {
  const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        document.querySelectorAll('.toc-list a').forEach(link => {
          link.classList.remove('active');
          if (link.getAttribute('href') === '#' + entry.target.id) {
            link.classList.add('active');
          }
        });
      }
    });
  }, { threshold: 0.4 });
  sections.forEach(s => observer.observe(s));
}
"""


def run_pandoc(md_path: Path) -> str:
    result = subprocess.run(
        ["pandoc", str(md_path), "--to=html5", "--section-divs", "--wrap=none"],
        capture_output=True, text=True, check=True,
    )
    return result.stdout


def extract_h2_toc(fragment: str):
    # Pandoc with --section-divs puts the id on the wrapping <section>, not
    # on the <h2> itself: <section id="x" class="level2"><h2>Text</h2>
    pattern = re.compile(
        r'<section id="([^"]+)" class="level2">\s*<h2[^>]*>(.*?)</h2>',
        re.DOTALL,
    )
    toc = []
    for match in pattern.finditer(fragment):
        anchor, text = match.group(1), match.group(2)
        text = re.sub(r"<[^>]+>", "", text)  # strip inline tags like <code>
        toc.append((anchor, text))
    return toc


def strip_outer_h1_wrapper(fragment: str) -> str:
    """The source .md always starts with a single H1 (the page title).
    Pandoc wraps the whole page in <section class="level1">...</section> —
    unwrap just that outer tag (keep the h1 and the level2 sections inside
    as direct children of <main>, matching how the reference site nests
    level2 sections directly under <main>)."""
    fragment = re.sub(r'^<section id="[^"]+" class="level1">\s*', "", fragment)
    fragment = re.sub(r"\s*</section>\s*$", "", fragment)
    return fragment


def build_modules_nav(current_slug: str) -> str:
    items = ['<li><a href="index.html" class="{cls}">Inicio</a></li>'.format(
        cls="current" if current_slug == "index" else ""
    )]
    for slug, _title, nav_label in PAGES:
        cls = "current" if slug == current_slug else ""
        items.append(f'<li><a href="{slug}.html" class="{cls}">{nav_label}</a></li>')
    return "\n".join(items)


def build_toc_nav(toc) -> str:
    if not toc:
        return "<p style=\"color:var(--jate-text-secondary);font-size:0.85rem;\">Sin secciones</p>"
    items = [f'<li><a href="#{anchor}">{text}</a></li>' for anchor, text in toc]
    return "\n".join(items)


PAGE_TEMPLATE = """<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>{page_title} — {site_title}</title>
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.8.0/styles/github-dark.min.css" />
<link href="https://fonts.googleapis.com/css2?family=Roboto:wght@300;400;500;700&display=swap" rel="stylesheet">
<style>{css}</style>
</head>
<body>

<header>
  <div class="logo-badge">JATE</div>
  <div class="header-text">
    <h1 class="header-title">{site_title}</h1>
    <p class="header-subtitle">{site_subtitle}</p>
  </div>
</header>

<div class="container">
  <aside class="sidebar">
    <h3>Módulos</h3>
    <nav class="modules-list"><ul>
{modules_nav}
    </ul></nav>
  </aside>

  <main>
{content}
  </main>

  <aside class="toc-sidebar">
    <h3>En esta página</h3>
    <nav class="toc-list"><ul>
{toc_nav}
    </ul></nav>
  </aside>
</div>

<footer>
  <p>{site_title} — {site_subtitle}</p>
</footer>

<script src="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.8.0/highlight.min.js"></script>
<script>hljs.highlightAll();</script>
<script>{script}</script>
</body>
</html>
"""


def build_page(slug: str, page_title: str) -> str:
    md_path = SRC_DIR / f"{slug}.md"
    fragment = run_pandoc(md_path)
    toc = extract_h2_toc(fragment)
    content = strip_outer_h1_wrapper(fragment)
    return PAGE_TEMPLATE.format(
        page_title=page_title,
        site_title=SITE_TITLE,
        site_subtitle=SITE_SUBTITLE,
        css=CSS,
        modules_nav=build_modules_nav(slug),
        content=content,
        toc_nav=build_toc_nav(toc),
        script=SCRIPT,
    )


INDEX_CONTENT = """
<h1>Manual de usuario — Módulo de Barbería</h1>
<p>Guía de uso del módulo de <strong>Barbería</strong> del ERP jate-erp: registro
de barberos, acceso de usuario opcional, agenda de citas, órdenes de
servicio, comisiones, adelantos, pagos, liquidaciones, empresas y el panel
de administración de la plataforma.</p>

<section id="contenido" class="level2">
<h2>Contenido</h2>
<div class="table-wrap">
<table>
<thead><tr><th>Capítulo</th><th>Tema</th></tr></thead>
<tbody>
{rows}
</tbody>
</table>
</div>
</section>

<section id="como-leer-este-manual" class="level2">
<h2>Cómo leer este manual</h2>
<p>Cada capítulo describe una pantalla o un flujo tal como está implementado
hoy — incluidas sus limitaciones reales (por ejemplo, qué todavía no se
puede hacer desde la pantalla). No asume funciones que no existen.</p>
</section>
"""


def build_index() -> str:
    rows = "\n".join(
        f'<tr><td>{slug.split("-")[0]}</td><td><a href="{slug}.html">{title}</a></td></tr>'
        for slug, title, _nav in PAGES
    )
    content = INDEX_CONTENT.format(rows=rows)
    toc = [("contenido", "Contenido"), ("como-leer-este-manual", "Cómo leer este manual")]
    return PAGE_TEMPLATE.format(
        page_title="Inicio",
        site_title=SITE_TITLE,
        site_subtitle=SITE_SUBTITLE,
        css=CSS,
        modules_nav=build_modules_nav("index"),
        content=content,
        toc_nav=build_toc_nav(toc),
        script=SCRIPT,
    )


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUT_DIR / "index.html").write_text(build_index(), encoding="utf-8")
    print("wrote index.html")
    for slug, title, _nav in PAGES:
        html = build_page(slug, title)
        out_path = OUT_DIR / f"{slug}.html"
        out_path.write_text(html, encoding="utf-8")
        print(f"wrote {out_path.name}")


if __name__ == "__main__":
    main()
