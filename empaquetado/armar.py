"""Arma la carpeta «aprender-a-investigar» que se empaqueta para cada plataforma.

Contenido: sitio sin conexión, PDF completo, fuente en Markdown, la herramienta de terminal (si se da) y un lanzador.
Uso: python empaquetado/armar.py --destino DIR --sitio DIR --pdf ARCHIVO --fuente DIR --plataforma windows|macos|linux [--herramienta ARCHIVO]
"""
import argparse
import shutil
import stat
from pathlib import Path

LEEME = """APRENDER A INVESTIGAR · versión {v}
Programa de aprendizaje en español. No es una aplicación ni un agente de IA: se estudia leyendo.

QUÉ HAY EN ESTA CARPETA
  {lanzador:<34} abre el programa completo en tu navegador (sin internet)
  Programa-completo.pdf              todo el programa en un solo PDF
  sitio/                             el sitio web sin conexión (empieza por sitio/index.html)
  contenido/                         las clases y documentos en Markdown, tal como están en GitHub
  herramienta/                       herramienta opcional de terminal (buscar en las clases, calcular semanas)

PARA EMPEZAR
  1. Abre el programa con «{lanzador}».
  2. Elige «Empieza aquí» y la frase que más se parece a ti.
  3. Haz la primera clase.

LIMITACIONES
  Los diagramas interactivos (mermaid) del sitio necesitan internet; en el PDF salen siempre.
  La herramienta de terminal es opcional y no hace falta para estudiar.

Licencias: contenidos CC BY-NC-SA 4.0, código MIT. Código fuente y ayuda: {repo}
"""
REPO = "https://github.com/vladimiracunadev-create/ai-augmented-learning-and-research-program"


def main() -> None:
    a = argparse.ArgumentParser()
    a.add_argument("--destino", required=True, type=Path)
    a.add_argument("--sitio", required=True, type=Path)
    a.add_argument("--pdf", required=True, type=Path)
    a.add_argument("--fuente", required=True, type=Path)
    a.add_argument("--plataforma", required=True, choices=["windows", "macos", "linux"])
    a.add_argument("--herramienta", type=Path)
    a.add_argument("--version", default="0.1.0")
    x = a.parse_args()
    raiz = x.destino / "aprender-a-investigar"
    if raiz.exists():
        shutil.rmtree(raiz)
    raiz.mkdir(parents=True)
    shutil.copytree(x.sitio, raiz / "sitio")
    shutil.copytree(x.fuente, raiz / "contenido")
    shutil.copy2(x.pdf, raiz / "Programa-completo.pdf")
    (raiz / "herramienta").mkdir()
    if x.herramienta:
        shutil.copy2(x.herramienta, raiz / "herramienta" / x.herramienta.name)
    for c in ("LICENSE", "LICENSE-CONTENT.md"):
        if (x.fuente / c).is_file():
            shutil.copy2(x.fuente / c, raiz / c)
    if x.plataforma == "windows":
        lanz = "Abrir el programa.bat"
        (raiz / lanz).write_text('@echo off\r\nstart "" "%~dp0sitio\\index.html"\r\n', encoding="utf-8")
        (raiz / "Abrir el PDF.bat").write_text('@echo off\r\nstart "" "%~dp0Programa-completo.pdf"\r\n', encoding="utf-8")
        (raiz / "Herramienta de terminal.bat").write_text(
            '@echo off\r\ncd /d "%~dp0contenido"\r\n"%~dp0herramienta\\aprender-herramienta.exe" curriculum\r\necho.\r\n'
            'echo Escribe: "%~dp0herramienta\\aprender-herramienta.exe" --help\r\ncmd /k\r\n', encoding="utf-8")
    elif x.plataforma == "macos":
        lanz = "Abrir el programa.command"
        f = raiz / lanz
        f.write_text('#!/bin/bash\nopen "$(dirname "$0")/sitio/index.html"\n', encoding="utf-8")
        f.chmod(f.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
    else:
        lanz = "abrir-el-programa.sh"
        f = raiz / lanz
        f.write_text('#!/bin/sh\nxdg-open "$(dirname "$(readlink -f "$0")")/sitio/index.html"\n', encoding="utf-8")
        f.chmod(f.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
    (raiz / "LEEME.txt").write_text(LEEME.format(v=x.version, lanzador=lanz, repo=REPO), encoding="utf-8")
    if x.herramienta and x.plataforma != "windows":
        h = raiz / "herramienta" / x.herramienta.name
        h.chmod(h.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
    print(raiz)


if __name__ == "__main__":
    main()
