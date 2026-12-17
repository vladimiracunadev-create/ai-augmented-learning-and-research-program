"""Prepara el sitio web del programa a partir de los mismos .md del repositorio.

Uso: python web/preparar.py                -> deja dist/sitio/ con docs/ y mkdocs.yml
     python web/preparar.py --sin-conexion -> igual, pero el sitio se puede abrir desde una carpeta, sin servidor ni internet
Solo usa la biblioteca estándar. MkDocs se ejecuta después (ver web/README.md).
"""
import json
import sys
import posixpath
import re
import shutil
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "dist" / "sitio"
REPO = "https://github.com/vladimiracunadev-create/ai-augmented-learning-and-research-program"
SITE = "https://vladimiracunadev-create.github.io/ai-augmented-learning-and-research-program/"
CARPETAS = ["assets", "caso", "curriculum", "docs", "practicas", "proyectos", "solutions", "templates"]
ALERTAS = {"NOTE": "note", "TIP": "tip", "IMPORTANT": "info", "WARNING": "warning", "CAUTION": "danger"}


def publicada(ruta: str) -> bool:
    return ruta == "README.md" or ruta.split("/")[0] in CARPETAS


def reescribir_enlace(destino: str, origen: str, raiz: Path = ROOT) -> str:
    """Los enlaces a lo que no entra en el sitio apuntan a GitHub."""
    if re.match(r"([a-z]+:|#)", destino):
        return destino
    camino, sep, ancla = destino.partition("#")
    ruta = posixpath.normpath(posixpath.join(posixpath.dirname(origen), unquote(camino)))
    if (raiz / ruta).is_dir():
        indice = "README.md" if ruta == "." else f"{ruta}/README.md"
        if publicada(indice) and (raiz / indice).is_file():
            return posixpath.join(camino, "README.md") + sep + ancla
        return f"{REPO}/tree/main/{'' if ruta == '.' else ruta}"
    if publicada(ruta):
        return destino
    return f"{REPO}/blob/main/{ruta}{sep}{ancla}"


def convertir(texto: str, origen: str, raiz: Path = ROOT) -> str:
    """Traduce el Markdown de GitHub al que entiende MkDocs."""
    salida, valla, alerta = [], None, False
    for linea in texto.split("\n"):
        marca = re.match(r"\s*(`{3,}|~{3,})", linea)
        if valla:
            salida.append(linea)
            if marca and marca[1].startswith(valla) and linea.strip() == marca[1]:
                valla = None
            continue
        if alerta:
            if linea.startswith(">"):
                salida.append("    " + re.sub(r"^> ?", "", linea))
                continue
            alerta = False
        anterior = salida[-1] if salida else ""
        inicio = re.match(r"([-*+] |\d+\. |\|)", linea)
        if anterior.strip() and (inicio or marca) and not re.match(r"\s*([-*+] |\d+\. |\||>)", anterior):
            salida.append("")
        if marca:
            valla = marca[1]
            salida.append(linea)
            continue
        if linea.strip() == "<!-- nav -->":
            salida.append('<div markdown="1" data-search-exclude>\n')
            continue
        if linea.strip() == "<!-- /nav -->":
            salida.append("\n</div>")
            continue
        aviso = re.match(r"> \[!(\w+)\]\s*$", linea)
        if aviso and aviso[1] in ALERTAS:
            salida.append(f"!!! {ALERTAS[aviso[1]]}\n")
            alerta = True
            continue
        linea = re.sub(r"<(details|div)(?![^>]*markdown=)([^>]*)>", r'<\1 markdown="1"\2>', linea)
        linea = re.sub(r"(\]\()([^)\s]+)(\))", lambda m: m[1] + reescribir_enlace(m[2], origen, raiz) + m[3], linea)
        salida.append(linea)
    return "\n".join(salida)


def navegacion(raiz: Path = ROOT) -> list:
    catalogo = json.loads((raiz / "curriculum/catalog.json").read_text(encoding="utf-8"))
    bloques: dict = {}
    for clase in catalogo:
        bloques.setdefault((clase["block"], clase["block_title"]), []).append(clase)
    grupos = json.loads((raiz / "curriculum/grupos.json").read_text(encoding="utf-8"))["grupos"]
    curso = [{"Índice de clases": "curriculum/INDEX.md"}]
    for grupo in grupos:
        contenido = []
        for numero in grupo["bloques"]:
            (_, titulo), clases = next((k, v) for k, v in bloques.items() if k[0] == numero)
            carpeta = posixpath.dirname(clases[0]["path"])
            paginas = [f"{carpeta}/README.md"] + [{f"{c['id']} · {c['title']}": c["path"]} for c in clases]
            if (raiz / carpeta / "AUTOEVALUACION.md").is_file():
                paginas.append({"✅ Autoevaluación": f"{carpeta}/AUTOEVALUACION.md"})
            contenido.append({f"{numero:02d} · {titulo}": paginas})
        curso.append({grupo["titulo"]: contenido})
    nav = [{"Inicio": "README.md"}, {"Curso": curso}]
    if (raiz / "docs/EMPIEZA-AQUI.md").is_file():
        nav.append({"Empieza aquí": "docs/EMPIEZA-AQUI.md"})
    for titulo, carpeta in [("El caso completo", "caso"), ("Proyectos", "proyectos")]:
        if (raiz / carpeta / "README.md").is_file():
            etapas = [f"{carpeta}/etapa-{x}.md" for x in "abcdef" if (raiz / carpeta / f"etapa-{x}.md").is_file()]
            nav.append({titulo: [f"{carpeta}/README.md"] + etapas})
    if (raiz / "practicas/README.md").is_file():
        nav.append({"Prácticas": ["practicas/README.md"] + [
            f"practicas/{p.name}" for p in sorted((raiz / "practicas").glob("[0-9]*.md"))]})
    plantillas = raiz / "templates/para-llenar"
    if (plantillas / "README.md").is_file():
        nav.append({"Plantillas": ["templates/para-llenar/README.md"] + [
            f"templates/para-llenar/{p.name}" for p in sorted(plantillas.glob("[0-9]*.md"))]})
    nav.append({"Revistas y webs": "docs/REVISTAS-Y-WEBS.md"})
    nav.append({"Glosario": "docs/GLOSARIO.md"})
    nav.append({"Documentación": ["docs/README.md"] + sorted(
        f"docs/{p.name}" for p in (raiz / "docs").glob("*.md")
        if p.name not in {"README.md", "EMPIEZA-AQUI.md", "GLOSARIO.md", "REVISTAS-Y-WEBS.md"})})
    return nav


CONFIG = """site_name: Aprender a investigar
site_description: Programa de aprendizaje en español para aprender a investigar
site_url: {site}
repo_url: {repo}
edit_uri: ""
docs_dir: docs
site_dir: html
exclude_docs: "!/templates/"
validation:
  nav:
    omitted_files: ignore
  links:
    anchors: warn
theme:
  name: material
  language: es
  font: false
  features: [navigation.tabs, navigation.indexes, navigation.top, navigation.footer, search.suggest, search.highlight, content.code.copy]
  palette:
    - media: "(prefers-color-scheme: light)"
      scheme: default
      primary: indigo
      toggle: {{icon: material/weather-night, name: Modo oscuro}}
    - media: "(prefers-color-scheme: dark)"
      scheme: slate
      primary: indigo
      toggle: {{icon: material/weather-sunny, name: Modo claro}}
extra_javascript: [assets/buscador.js]
plugins:
  - search:
      lang: es
markdown_extensions:
  - admonition
  - attr_list
  - md_in_html
  - tables
  - toc:
      permalink: true
      slugify: !!python/object/apply:pymdownx.slugs.slugify {{kwds: {{case: lower}}}}
  - pymdownx.details
  - pymdownx.tasklist:
      custom_checkbox: true
  - pymdownx.superfences:
      custom_fences:
        - name: mermaid
          class: mermaid
          format: !!python/name:pymdownx.superfences.fence_code_format
nav: {nav}
"""


def main() -> None:
    sin_conexion = "--sin-conexion" in sys.argv
    if OUT.exists():
        shutil.rmtree(OUT)
    docs = OUT / "docs"
    docs.mkdir(parents=True)
    fuentes = [ROOT / "README.md"]
    for carpeta in CARPETAS:
        fuentes += [p for p in sorted((ROOT / carpeta).rglob("*")) if p.is_file() and "__pycache__" not in p.parts]
    for p in fuentes:
        rel = p.relative_to(ROOT).as_posix()
        destino = docs / rel
        destino.parent.mkdir(parents=True, exist_ok=True)
        if p.suffix == ".md":
            destino.write_text(convertir(p.read_text(encoding="utf-8"), rel), encoding="utf-8")
        else:
            shutil.copy2(p, destino)
    shutil.copy2(ROOT / "web" / "buscador.js", docs / "assets" / "buscador.js")
    config = CONFIG.format(site=SITE, repo=REPO, nav=json.dumps(navegacion(), ensure_ascii=False))
    if sin_conexion:
        config = config.replace("site_url: " + SITE, "site_url: \"\"\nuse_directory_urls: false").replace("  - search:\n      lang: es\n", "  - search:\n      lang: es\n  - offline\n")
    (OUT / "mkdocs.yml").write_text(config, encoding="utf-8")
    print(f"{len(fuentes)} archivos preparados en {OUT}")


if __name__ == "__main__":
    main()
