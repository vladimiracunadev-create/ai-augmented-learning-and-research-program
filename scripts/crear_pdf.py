"""Crea un solo PDF con todos los contenidos del programa (clases, soluciones, documentación, prácticas, proyectos, caso, agentes y plantillas).

Cómo funciona:
1. Reúne los .md en el orden del curso (curriculum/grupos.json) y los agrupa en partes.
2. Convierte cada parte a HTML (python-markdown), reescribe los enlaces entre páginas como enlaces internos del PDF
   y deja los diagramas mermaid listos para dibujarse con mermaid.js.
3. Imprime cada parte con Chrome sin cabeza (las figuras SVG y los diagramas mermaid salen igual que en el sitio).
4. Une las partes con pypdf, agrega marcadores y numera las páginas con reportlab.

Uso (necesita Chrome o Chromium y red la primera vez, para bajar mermaid.js):
    uv run --no-project --with markdown --with pypdf --with reportlab python scripts/crear_pdf.py [--salida RUTA] [--solo N]

El PDF queda en dist/pdf/ (no se versiona; se adjunta al release). `--solo N` crea solo las N primeras partes (prueba).
"""
import argparse
import html
import json
import os
import re
import shutil
import subprocess
import sys
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
REPO = "https://github.com/vladimiracunadev-create/ai-augmented-learning-and-research-program"
MERMAID = "https://cdn.jsdelivr.net/npm/mermaid@10/dist/mermaid.min.js"
EXCLUIR = ("dist/", "node_modules/", ".claude/", "empaquetado/")

CSS = """
@page { size: A4; margin: 16mm 15mm 18mm 15mm; }
body { font-family: 'Noto Sans','DejaVu Sans',Arial,sans-serif; font-size: 10.3pt; line-height: 1.5; color: #1f2937; }
h1, h2, h3, h4 { color: #111827; line-height: 1.25; page-break-after: avoid; }
h1 { font-size: 20pt; border-bottom: 2px solid #7c5cff; padding-bottom: 4px; margin-top: 0; }
h2 { font-size: 14.5pt; margin-top: 20px; border-bottom: 1px solid #e5e7eb; padding-bottom: 2px; }
h3 { font-size: 12pt; } h4 { font-size: 10.8pt; }
section.doc { page-break-before: always; }
section.doc:first-of-type { page-break-before: auto; }
p, li { orphans: 3; widows: 3; }
img { max-width: 100%; height: auto; display: block; margin: 8px auto; page-break-inside: avoid; }
table { border-collapse: collapse; width: 100%; font-size: 9.2pt; margin: 8px 0; page-break-inside: auto; }
tr { page-break-inside: avoid; } th, td { border: 1px solid #d1d5db; padding: 4px 6px; vertical-align: top; }
th { background: #f3f4f6; }
code { font-family: 'DejaVu Sans Mono',monospace; font-size: 8.8pt; background: #f3f4f6; padding: 0 2px; border-radius: 3px; }
pre { background: #f6f8fa; border: 1px solid #e5e7eb; padding: 8px; white-space: pre-wrap; word-wrap: break-word; font-size: 8.6pt; page-break-inside: avoid; }
pre code { background: none; padding: 0; }
blockquote { border-left: 4px solid #a78bfa; margin: 8px 0; padding: 2px 12px; background: #faf5ff; color: #374151; page-break-inside: avoid; }
details { border: 1px solid #e5e7eb; border-radius: 4px; padding: 4px 10px; margin: 8px 0; background: #fafafa; }
summary { font-weight: 600; }
a { color: #1d4ed8; text-decoration: none; }
.mermaid { text-align: center; margin: 10px 0; page-break-inside: avoid; }
.portada { text-align: center; padding-top: 70mm; }
.portada h1 { font-size: 30pt; border: none; }
.indice li { margin: 2px 0; }
hr { border: none; border-top: 1px solid #e5e7eb; }
"""


def slug(ruta: str) -> str:
    return "d-" + re.sub(r"[^a-z0-9]+", "-", ruta.lower()).strip("-")


def gh(texto: str) -> str:
    """Identificador de encabezado al estilo de GitHub, sin guiones en los extremos."""
    return re.sub(r"[^\w\- ]", "", texto.strip().lower()).replace(" ", "-").strip("-")


def todos_los_md() -> list:
    t = subprocess.check_output(["git", "ls-files", "-co", "--exclude-standard"], cwd=RAIZ, text=True).splitlines()
    return [f for f in t if f.endswith(".md") and not f.startswith(EXCLUIR)]


def ordenar() -> list:
    """Devuelve [(nombre_de_la_parte, [rutas])] en el orden del libro."""
    md = set(todos_los_md())
    usados = set()

    def tomar(rutas):
        r = [x for x in rutas if x in md and x not in usados]
        usados.update(r)
        return r

    partes = []
    base = ["README.md", "INSTALL.md", "CHANGELOG.md", "CONTRIBUTING.md", "SUPPORT.md", "SECURITY.md",
            "CODE_OF_CONDUCT.md", "LICENSING_AUDIT.md", "DATA_LICENSES.md", "THIRD_PARTY_NOTICES.md", "LICENSE-CONTENT.md"]
    partes.append(("Presentación y reglas del proyecto", tomar(base)))
    partes.append(("Documentación", tomar(sorted(f for f in md if f.startswith("docs/")))))
    grupos = json.loads((RAIZ / "curriculum/grupos.json").read_text(encoding="utf-8"))
    catalogo = json.loads((RAIZ / "curriculum/catalog.json").read_text(encoding="utf-8"))
    carpeta = {}
    for c in catalogo:
        carpeta[c["block"]] = str(Path(c["path"]).parent)
    partes.append(("Índice del curso", tomar(["curriculum/INDEX.md"] + sorted(f for f in md if f.startswith("curriculum/") and f.count("/") == 1))))
    for g in grupos["grupos"]:
        rutas = []
        for b in g["bloques"]:
            d = carpeta[b]
            rutas += sorted(f for f in md if f.startswith(d + "/"))
            rutas += sorted(f"solutions/{c['id']}.md" for c in catalogo if c["block"] == b and f"solutions/{c['id']}.md" in md)
        partes.append((g["titulo"], tomar(rutas)))
    for nombre, pref in (("Soluciones", "solutions/"), ("Prácticas con datos abiertos", "practicas/"),
                         ("Proyectos y caso integrador", ("proyectos/", "caso/")), ("Agentes", "agents/"),
                         ("Plantillas", "templates/"), ("Datos, evaluación y otros", "")):
        partes.append((nombre, tomar(sorted(f for f in md if f.startswith(pref)))))
    return [(n, r) for n, r in partes if r]


EMOJI = re.compile("[\U0001F000-\U0001FAFF\uFE0F\u200D\u2705\u274C\u2728\u2B50\u2B1B\u2B1C\u23E9-\u23FA\u2B05-\u2B07]")


def sin_emoji(t: str) -> str:
    """El PDF no incluye una fuente de emojis; se quitan para que no salgan como cuadros."""
    return re.sub(r"[ \t]{2,}", " ", EMOJI.sub("", t))


def md_a_html(ruta: str, conjunto: set) -> str:
    import markdown
    t = sin_emoji((RAIZ / ruta).read_text(encoding="utf-8"))
    t = re.sub(r"<!-- cabecera:inicio -->.*?<!-- cabecera:fin -->", lambda m: _titulo_cabecera(m.group(0)), t, flags=re.S)
    t = re.sub(r"<!-- pie:inicio -->.*?<!-- pie:fin -->", "", t, flags=re.S)
    t = re.sub(r"<!-- (?:nav|pie|figura|bloques):?[a-z]* -->", "", t)
    t = re.sub(r"<div([^>]*)>", lambda m: m.group(0) if "markdown" in m.group(1) else f"<div{m.group(1)} markdown=\"1\">", t)
    # las alertas de GitHub pasan a citas con título
    t = re.sub(r"^> \[!(\w+)\]\s*$", lambda m: "> **" + {"NOTE": "Nota", "TIP": "Consejo", "IMPORTANT": "Importante",
               "WARNING": "Atención", "CAUTION": "Cuidado"}.get(m.group(1).upper(), m.group(1)) + "**", t, flags=re.M)
    t = t.replace("<details>", '<details markdown="1">')
    t = re.sub(r"<(table|tr|td|th)(\s[^>]*)?>", lambda m: m.group(0) if "markdown" in m.group(0) else f"<{m.group(1)}{m.group(2) or ''} markdown=\"1\">", t)
    mermaids = []

    def guardar(m):
        mermaids.append(m.group(1))
        return f"\n\n@@MERMAID{len(mermaids) - 1}@@\n\n"
    t = re.sub(r"^```mermaid\n(.*?)^```", guardar, t, flags=re.S | re.M)
    cuerpo = markdown.markdown(t, extensions=["tables", "fenced_code", "md_in_html", "sane_lists", "attr_list", "toc"],
                              extension_configs={"toc": {"slugify": lambda v, s: f"{slug(ruta)}--{gh(v)}"}})
    for i, m in enumerate(mermaids):
        cuerpo = cuerpo.replace(f"<p>@@MERMAID{i}@@</p>", f'<pre class="mermaid">{html.escape(m)}</pre>')
    base = Path(ruta).parent

    def enlace(m):
        pre, url, post = m.group(1), m.group(2), m.group(3)
        if re.match(r"[a-z]+:|mailto:", url):
            return m.group(0)
        p, _, frag = url.partition("#")
        destino = os.path.normpath(str(base / p)).replace(os.sep, "/") if p else ruta
        if destino in conjunto:
            f = gh(urllib.parse.unquote(frag)) if frag else ""
            return f'{pre}#{slug(destino)}{"--" + f if f else ""}{post}'
        if (RAIZ / destino).is_dir() and f"{destino}/README.md" in conjunto:
            return f'{pre}#{slug(destino + "/README.md")}{post}'
        return f'{pre}{REPO}/blob/main/{destino}{post}'

    def imagen(m):
        url = m.group(2)
        if re.match(r"[a-z]+:", url):
            return m.group(0)
        f = (RAIZ / base / url.split("#")[0]).resolve()
        return f'{m.group(1)}{f.as_uri()}{m.group(3)}' if f.is_file() else m.group(0)
    cuerpo = re.sub(r'(<a [^>]*href=")([^"]+)(")', enlace, cuerpo)
    cuerpo = re.sub(r'(<img [^>]*src=")([^"]+)(")', imagen, cuerpo)
    return f'<section class="doc" id="{slug(ruta)}">\n{cuerpo}\n</section>\n'


def _titulo_cabecera(bloque: str) -> str:
    m = re.search(r"^(# .+)$", bloque, re.M)
    return (m.group(1) + "\n") if m else ""


def pagina(titulo: str, cuerpo: str, mermaid_js: Path | None) -> str:
    js = ""
    if mermaid_js and "class=\"mermaid\"" in cuerpo:
        js = (f'<script src="{mermaid_js.as_uri()}"></script>'
              '<script>mermaid.initialize({startOnLoad:false,theme:"neutral",securityLevel:"loose"});'
              'mermaid.run().then(()=>{document.title="listo"}).catch(()=>{document.title="listo"});</script>')
    return f'<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><title>{html.escape(titulo)}</title><style>{CSS}</style></head><body>{cuerpo}{js}</body></html>'


def escribir(ruta: Path, texto: str) -> None:
    """Solo reescribe si cambió, para no volver a imprimir partes iguales."""
    if not ruta.is_file() or ruta.read_text(encoding="utf-8") != texto:
        ruta.write_text(texto, encoding="utf-8")


def chrome() -> str:
    for c in ("google-chrome", "chromium", "chromium-browser", "chrome"):
        r = shutil.which(c)
        if r:
            return r
    sys.exit("No se encontró Chrome ni Chromium.")


def imprimir(html_path: Path, pdf: Path) -> None:
    perfil = html_path.parent / ("perfil-" + html_path.stem)
    cmd = [chrome(), "--headless=new", "--no-sandbox", "--disable-gpu", "--allow-file-access-from-files",
           f"--user-data-dir={perfil}", "--no-pdf-header-footer", "--virtual-time-budget=60000",
           f"--print-to-pdf={pdf}", html_path.as_uri()]
    subprocess.run(cmd, check=True, timeout=1500, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    shutil.rmtree(perfil, ignore_errors=True)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--salida", default=str(RAIZ / "dist/pdf/ai-augmented-learning-and-research-program.pdf"))
    ap.add_argument("--solo", type=int, default=0)
    ap.add_argument("--hilos", type=int, default=3)
    a = ap.parse_args()
    out = Path(a.salida).resolve()
    trabajo = out.parent / "partes"
    trabajo.mkdir(parents=True, exist_ok=True)
    mjs = out.parent / "mermaid.min.js"
    if not mjs.is_file():
        urllib.request.urlretrieve(MERMAID, mjs)
    partes = ordenar()
    conjunto = {r for _, rs in partes for r in rs}
    if a.solo:
        partes = partes[: a.solo]
    total = sum(len(r) for _, r in partes)
    print(f"{len(partes)} partes, {total} páginas de texto")

    version = (RAIZ / "CHANGELOG.md").read_text(encoding="utf-8")
    cifras = re.search(r"(\d+) bloques · (\d+) clases · (\d+) horas", version)
    indice = "".join(f"<li><b>{html.escape(n)}</b> — {len(r)} páginas</li>" for n, r in partes)
    portada = (f'<section class="portada"><h1>AI-Augmented Learning and Research Program</h1>'
               f'<p><b>Programa de aprendizaje e investigación asistido por IA</b></p>'
               f'<p>{cifras.group(0) if cifras else ""}</p><p>Versión 0.1.0 · Edición completa en PDF</p>'
               f'<p style="font-size:9pt;color:#6b7280">Licencia de contenidos CC BY-NC-SA 4.0 · {REPO}</p></section>'
               f'<section class="doc"><h1>Contenido de este libro</h1><ul class="indice">{indice}</ul>'
               f'<p>Los enlaces entre páginas de este PDF llevan a la página citada; los demás abren el repositorio en GitHub. '
               f'El índice lateral (marcadores) del lector de PDF recorre las partes y las páginas.</p></section>')
    escribir(trabajo / "00.html", pagina("Portada", portada, None))
    tareas = [("00", "Portada", [])]
    paginas = {r: md_a_html(r, conjunto) for _, rutas in partes for r in rutas}
    ids = set(re.findall(r'\bid="([^"]+)"', "".join(paginas.values())))

    def sin_destino(m):  # un enlace a una sección que no existe lleva al comienzo de la página
        h = m.group(1)
        return m.group(0) if h in ids else f'href="#{h.split("--")[0]}"'
    for r in paginas:
        paginas[r] = re.sub(r'href="#([^"]+)"', sin_destino, paginas[r])
    for i, (nombre, rutas) in enumerate(partes, 1):
        cuerpo = "".join(paginas[r] for r in rutas)
        escribir(trabajo / f"{i:02d}.html", pagina(nombre, cuerpo, mjs))
        tareas.append((f"{i:02d}", nombre, rutas))

    def hacer(t):
        n = t[0]
        pdf = trabajo / f"{n}.pdf"
        h = trabajo / f"{n}.html"
        if not (pdf.is_file() and pdf.stat().st_mtime > h.stat().st_mtime):  # no repite partes ya impresas
            imprimir(h, pdf)
        print("listo", n, t[1], flush=True)
        return pdf
    with ThreadPoolExecutor(a.hilos) as ex:
        pdfs = list(ex.map(hacer, tareas))

    from pypdf import PdfReader, PdfWriter
    from reportlab.pdfgen import canvas
    from reportlab.lib.pagesizes import A4
    import io
    w = PdfWriter()
    for t, pdf in zip(tareas, pdfs):
        r = PdfReader(str(pdf))
        ini = len(w.pages)
        for p in r.pages:
            w.add_page(p)
        padre = w.add_outline_item(title=t[1], page_number=ini)
        for nombre, dest in r.named_destinations.items():  # sin esto los enlaces entre páginas se pierden al unir las partes
            w.add_named_destination(str(nombre).lstrip("/"), ini + r.get_destination_page_number(dest))
        if t[2]:
            # un marcador por página de texto, buscando su título en el HTML de la parte
            pass
    n = len(w.pages)
    for i, p in enumerate(w.pages):
        buf = io.BytesIO()
        c = canvas.Canvas(buf, pagesize=(float(p.mediabox.width), float(p.mediabox.height)))
        c.setFont("Helvetica", 8)
        c.setFillGray(0.4)
        c.drawCentredString(float(p.mediabox.width) / 2, 18, f"{i + 1} / {n}")
        c.save()
        buf.seek(0)
        p.merge_page(PdfReader(buf).pages[0])
    w.add_metadata({"/Title": "AI-Augmented Learning and Research Program", "/Author": "Programa de aprendizaje e investigación",
                    "/Subject": "Edición completa en PDF, versión 0.1.0"})
    for p in w.pages:
        p.compress_content_streams()
    w.compress_identical_objects(remove_duplicates=True, remove_unreferenced=True)
    with open(out, "wb") as f:
        w.write(f)
    print(f"PDF: {out} · {n} páginas · {out.stat().st_size / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
