"""Revisa que sigan vivos los enlaces externos del programa.

Uso: python scripts/revisar_enlaces.py [informe.md]
Sale con código 0 si no hay enlaces rotos y con 1 si hay. Solo usa la biblioteca estándar.

Se llama «roto» únicamente a lo que no existe (404, 410, dominio inexistente, DOI sin registrar).
Un 403, un 429, un 5xx o un tiempo agotado suelen ser un sitio que bloquea robots o que está
caído un rato: esos se informan aparte y no hacen fallar la revisión.
"""
import http.client
import re
import socket
import ssl
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
CARPETAS = ["caso", "curriculum", "docs", "practicas", "proyectos", "solutions", "templates"]
OMITIR = ("img.shields.io", "localhost", "127.0.0.1", "example.com", "example.org")
OK, ROTO, DUDOSO = "ok", "roto", "dudoso"


def extraer(texto: str) -> set:
    """URL de enlaces Markdown y autoenlaces, fuera de bloques y fragmentos de código."""
    texto = re.sub(r"^[ \t]*(`{3,}|~{3,}).*?^[ \t]*\1[^\n]*$", "", texto, flags=re.S | re.M)
    texto = re.sub(r"`[^`\n]*`", "", texto)
    patron = r"\]\((https?://(?:[^()\s]|\([^()\s]*\))+)\)|<(https?://[^<>\s]+)>"
    urls = {a or b for a, b in re.findall(patron, texto)}
    return {u for u in urls if revisable(u)}


def revisable(url: str) -> bool:
    partes = urlsplit(url)
    host = partes.hostname or ""
    if any(o in host for o in OMITIR):
        return False
    # GitHub responde 404 en /stargazers a quien no ha iniciado sesión, exista o no la página.
    return not (host == "github.com" and partes.path.rstrip("/").endswith("/stargazers"))


def destino(url: str) -> str:
    """Un DOI se consulta en el registro de doi.org: la web de la editorial suele bloquear."""
    partes = urlsplit(url)
    if partes.hostname in ("doi.org", "dx.doi.org") and partes.path.startswith("/10."):
        return "https://doi.org/api/handles/" + quote(unquote(partes.path[1:]), safe="/()")
    return quote(url.split("#")[0], safe=":/?&=%+,;@()~!$'*[]-._")


def clasificar(codigo=None, error=None) -> tuple:
    if codigo is not None:
        if codigo < 400:
            return OK, str(codigo)
        return (ROTO if codigo in (404, 410) else DUDOSO), f"HTTP {codigo}"
    causa = getattr(error, "reason", error)
    if isinstance(causa, socket.gaierror) and causa.errno in (socket.EAI_NONAME, getattr(socket, "EAI_NODATA", -5)):
        return ROTO, "el dominio no existe"
    return DUDOSO, f"{type(causa).__name__}: {causa}"[:160]


def consultar(url: str, intentos: int = 2) -> tuple:
    resultado = (DUDOSO, "sin respuesta")
    for intento in range(intentos):
        peticion = urllib.request.Request(destino(url), headers={
            "User-Agent": "Mozilla/5.0 (compatible; revisor-de-enlaces)", "Accept": "text/html,*/*"})
        try:
            with urllib.request.urlopen(peticion, timeout=25) as respuesta:
                return clasificar(respuesta.status)
        except urllib.error.HTTPError as e:
            resultado = clasificar(e.code)
        except (urllib.error.URLError, http.client.HTTPException, ssl.SSLError, OSError, ValueError) as e:
            resultado = clasificar(error=e)
        if intento + 1 < intentos:
            time.sleep(3)
    return resultado


def recolectar(raiz: Path = ROOT) -> dict:
    archivos = sorted(raiz.glob("*.md"))
    for carpeta in CARPETAS:
        archivos += sorted((raiz / carpeta).rglob("*.md"))
    donde: dict = {}
    for archivo in archivos:
        for url in extraer(archivo.read_text(encoding="utf-8")):
            donde.setdefault(url, []).append(archivo.relative_to(raiz).as_posix())
    return donde


def informe(donde: dict, resultados: dict) -> str:
    grupos = {OK: [], ROTO: [], DUDOSO: []}
    for url, (estado, detalle) in resultados.items():
        grupos[estado].append((url, detalle))
    lineas = ["# Revisión de enlaces externos", "",
              f"{len(resultados)} enlaces revisados: {len(grupos[OK])} bien, "
              f"**{len(grupos[ROTO])} rotos**, {len(grupos[DUDOSO])} sin poder comprobar.", ""]

    def filas(estado):
        for url, detalle in sorted(grupos[estado]):
            archivos = donde[url]
            extra = f" y {len(archivos) - 3} más" if len(archivos) > 3 else ""
            yield f"- {detalle} · <{url}> · en " + ", ".join(f"`{a}`" for a in archivos[:3]) + extra

    if grupos[ROTO]:
        lineas += ["## Rotos: hay que corregirlos", "", *filas(ROTO), ""]
    if grupos[DUDOSO]:
        lineas += ["## Sin poder comprobar", "",
                   "Suelen ser sitios que bloquean robots. Mirar a mano solo si se repiten.", "",
                   "<details>", "<summary>Ver la lista</summary>", "", *filas(DUDOSO), "", "</details>", ""]
    return "\n".join(lineas)


def main(argv: list) -> int:
    donde = recolectar()
    with ThreadPoolExecutor(max_workers=12) as grupo:
        resultados = dict(zip(donde, grupo.map(consultar, donde)))
    texto = informe(donde, resultados)
    if len(argv) > 1:
        Path(argv[1]).write_text(texto, encoding="utf-8")
    print(texto)
    return 1 if any(e == ROTO for e, _ in resultados.values()) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
