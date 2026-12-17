"""Da una figura SVG propia a cada .md que todavía no tiene gráfica, para que se vea igual en GitHub, en el sitio y en el PDF.

Qué genera, según el tipo de página:
- README de bloque     -> assets/diagramas/bloques/BNN.svg        (las clases del bloque, en orden)
- AUTOEVALUACION       -> assets/diagramas/autoevaluaciones/BNN.svg (qué clase repasa cada pregunta)
- solutions/BxxCyy.md  -> reutiliza el diagrama de su clase
- el resto             -> assets/diagramas/paginas/<ruta>.svg     (mapa de las secciones de la página)

Se inserta entre marcas `<!-- figura:inicio -->` y `<!-- figura:fin -->`, así que repetirlo no duplica nada.
No toca AGENTS.md, PROMPT-MAESTRO.md ni las plantillas que la herramienta copia a los manuscritos de las personas.

Uso: python3 scripts/generar_figuras.py            (escribe)
     python3 scripts/generar_figuras.py --probar DIR (deja ejemplos en DIR, sin tocar el repositorio)
"""
import json
import os
import re
import subprocess
import sys
import unicodedata
from pathlib import Path
from xml.sax.saxutils import escape

RAIZ = Path(__file__).resolve().parents[1]
EXCLUIDOS = {"AGENTS.md", "PROMPT-MAESTRO.md"}
# Lo que `paper-init` y las plantillas copian a los textos de otras personas no lleva imagen.
EXCLUIR_PREFIJOS = ("templates/publication/markdown/", "templates/publication/latex/", "empaquetado/")
EXCLUIR_PLANTILLAS = {f"templates/{n}.md" for n in (
    "AI-DISCLOSURE", "CONTRIBUTOR-ROLES", "DEFENSE", "EVIDENCE", "LEARNING-LOG", "LITERATURE",
    "MANUSCRIPT", "PEER-RESPONSE", "PROTOCOL", "VENUE-CHECKLIST")}
PALETA = {  # (relleno, trazo)
    "azul": ("#eff6ff", "#1d4ed8"), "verde": ("#f0fdf4", "#15803d"), "morado": ("#f5f3ff", "#6d28d9"),
    "naranja": ("#fff7ed", "#c2410c"), "rojo": ("#fef2f2", "#b91c1c"), "cafe": ("#faf5f0", "#78350f"),
    "turquesa": ("#f0fdfa", "#0f766e"), "gris": ("#f3f4f6", "#374151"), "rosa": ("#fdf2f8", "#9d174d"),
}
COLOR_GRUPO = {"🟢": "verde", "🔵": "azul", "🟣": "morado", "🟠": "naranja", "🔴": "rojo", "🟤": "cafe",
               "🔬": "turquesa", "✍": "rosa", "🧭": "naranja"}
COLOR_CARPETA = {"docs": "morado", "practicas": "verde", "templates": "naranja", "proyectos": "azul",
                 "caso": "turquesa", "agents": "gris", "curriculum": "azul", "raiz": "gris"}
MARCA = re.compile(r"<!-- figura:inicio -->.*?<!-- figura:fin -->\n*", re.S)


def sin_simbolos(t: str) -> str:
    t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", t)
    t = re.sub(r"[`*_]|<[^>]+>", "", t)
    t = "".join(c for c in t if unicodedata.category(c) not in {"So", "Sk", "Cf", "Mn"} and ord(c) < 0x2E80 or c.isalnum())
    return re.sub(r"\s+", " ", t).strip()


def envolver(texto: str, ancho: int, lineas: int) -> list:
    palabras, salida, actual = texto.split(), [], ""
    for p in palabras:
        if len(actual) + len(p) + (1 if actual else 0) <= ancho:
            actual = f"{actual} {p}".strip()
        else:
            salida.append(actual)
            actual = p
    if actual:
        salida.append(actual)
    if len(salida) > lineas:
        salida = salida[:lineas]
        salida[-1] = salida[-1][: max(ancho - 1, 1)].rstrip() + "…"
    return salida


def t(x, y, s, tam=16, color="#1f2937", ancla="middle", peso="normal") -> str:
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{tam}" fill="{color}" text-anchor="{ancla}" font-weight="{peso}">{escape(s)}</text>'


def caja(x, y, w, h, color, relleno=True) -> str:
    fondo, trazo = PALETA[color]
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="12" fill="{fondo if relleno else "#ffffff"}" stroke="{trazo}" stroke-width="2.5"/>'


def flecha(x1, y1, x2, y2, color) -> str:
    trazo = PALETA[color][1]
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2 - 8:.1f}" y2="{y2:.1f}" stroke="{trazo}" stroke-width="2.5"/>'
            f'<polygon points="{x2:.1f},{y2:.1f} {x2 - 10:.1f},{y2 - 6:.1f} {x2 - 10:.1f},{y2 + 6:.1f}" fill="{trazo}"/>')


def svg(titulo: str, desc: str, ancho: int, alto: int, cuerpo: list) -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {ancho} {alto}" font-family="sans-serif" role="img">'
            f'<title>{escape(titulo)}</title><desc>{escape(desc)}</desc>'
            f'<rect width="{ancho}" height="{alto}" fill="#ffffff"/>' + "".join(cuerpo) + "</svg>\n")


def cadena(items: list, color: str, y0: float, ancho_total=960, por_fila=4, alto_caja=104, tam=14, cab=None) -> tuple:
    """Cajas numeradas unidas por flechas, en filas. items = [(rótulo_pequeño, texto)]. Devuelve (partes, alto usado)."""
    partes, margen, sep = [], 24, 34
    n = len(items)
    filas = [items[i:i + por_fila] for i in range(0, n, por_fila)]
    w = (ancho_total - 2 * margen - sep * (por_fila - 1)) / por_fila
    y = y0
    for fila in filas:
        for j, (peque, texto) in enumerate(fila):
            x = margen + j * (w + sep)
            partes.append(caja(x, y, w, alto_caja, color))
            partes.append(t(x + w / 2, y + 26, peque, 14, PALETA[color][1], peso="bold"))
            for k, linea in enumerate(envolver(texto, int(w / (tam * 0.55)), 3)):
                partes.append(t(x + w / 2, y + 52 + k * (tam + 6), linea, tam))
            if j < len(fila) - 1:
                partes.append(flecha(x + w + 3, y + alto_caja / 2, x + w + sep - 3, y + alto_caja / 2, color))
        y += alto_caja + 26
    return partes, y - y0


def figura_bloque(num: int, titulo: str, clases: list, grupo: str, tipo: str, color: str) -> str:
    items = [(c["id"], c["title"]) for c in clases]
    horas = sum(c["hours"] for c in clases)
    cuerpo = [t(480, 40, f"Bloque {num:02d} · {titulo}", 24, "#1f2937", peso="bold"),
              t(480, 66, f"{grupo} · {len(clases)} clases · {horas} horas sugeridas", 15, PALETA[color][1])]
    partes, alto = cadena(items, color, 92, por_fila=min(4, max(len(items), 1)) if len(items) <= 4 else 4)
    cuerpo += partes
    cuerpo.append(t(480, 92 + alto + 8, "Las clases se hacen en este orden; cada una tiene su solución y su diagrama", 14, "#6b7280"))
    return svg(f"Bloque {num:02d}: {titulo}", f"Las {len(clases)} clases del bloque, en orden: " + "; ".join(f"{i} {x}" for i, x in items),
               960, int(92 + alto + 30), cuerpo)


def figura_autoeval(num: int, titulo: str, preguntas: list, color: str) -> str:
    """preguntas = [(n, id_clase)] en orden."""
    por_clase = {}
    for n, cid in preguntas:
        por_clase.setdefault(cid, []).append(n)
    ids = list(por_clase)
    cols = len(ids)
    w = min(200.0, (960 - 48 - 20 * (cols - 1)) / cols)
    cuerpo = [t(480, 40, f"Autoevaluación · Bloque {num:02d}", 24, "#1f2937", peso="bold"),
              t(480, 66, f"{titulo}: diez preguntas y la clase que repasar si fallas", 15, PALETA[color][1])]
    x0 = (960 - (cols * w + 20 * (cols - 1))) / 2
    for j, cid in enumerate(ids):
        x = x0 + j * (w + 20)
        cuerpo.append(caja(x, 92, w, 172, color))
        cuerpo.append(t(x + w / 2, 120, cid, 17, PALETA[color][1], peso="bold"))
        for k, n in enumerate(por_clase[cid]):
            cx = x + w / 2 + (k - (len(por_clase[cid]) - 1) / 2) * 44
            cuerpo.append(f'<circle cx="{cx:.1f}" cy="180" r="18" fill="#ffffff" stroke="{PALETA[color][1]}" stroke-width="2.5"/>')
            cuerpo.append(t(cx, 186, str(n), 16, peso="bold"))
        cuerpo.append(t(x + w / 2, 240, f"{len(por_clase[cid])} pregunta" + ("s" if len(por_clase[cid]) != 1 else ""), 14, "#6b7280"))
    bandas = [("9–10", "Buen dominio: repasa lo que fallaste", "verde"), ("6–8", "Relee las clases de tus fallos", "naranja"), ("0–5", "Vuelve al README y recorre las clases", "rojo")]
    for j, (r, tx, c) in enumerate(bandas):
        x = 24 + j * 308
        cuerpo.append(caja(x, 292, 296, 70, c))
        cuerpo.append(t(x + 148, 320, f"{r} aciertos", 17, PALETA[c][1], peso="bold"))
        cuerpo.append(t(x + 148, 346, tx, 13.5))
    return svg(f"Autoevaluación del bloque {num:02d}", f"Diez preguntas repartidas entre las clases {', '.join(ids)}, y tres tramos de resultado.", 960, 384, cuerpo)


def figura_pagina(titulo: str, resumen: str, secciones: list, color: str, etiqueta: str) -> str:
    cuerpo = [caja(24, 20, 912, 110, color), f'<rect x="24" y="20" width="12" height="110" rx="6" fill="{PALETA[color][1]}"/>',
              t(56, 50, etiqueta, 14, PALETA[color][1], "start", "bold")]
    for k, l in enumerate(envolver(titulo, 52, 2)):
        cuerpo.append(t(56, 82 + k * 30, l, 26, "#1f2937", "start", "bold"))
    alto = 150
    if resumen:
        for k, l in enumerate(envolver(resumen, 118, 2)):
            cuerpo.append(t(36, 158 + k * 21, l, 15, "#4b5563", "start"))
        alto = 158 + 21 * len(envolver(resumen, 118, 2)) + 14
    if secciones:
        items = [(f"{i}", s) for i, s in enumerate(secciones[:8], 1)]
        partes, usado = cadena(items, color, alto, por_fila=4, alto_caja=92, tam=14)
        cuerpo += partes
        alto += usado + 6
    return svg(titulo or etiqueta, f"{etiqueta}. Secciones: " + "; ".join(secciones[:8]) if secciones else etiqueta, 960, int(alto), cuerpo)


def analizar(md: str) -> tuple:
    cuerpo = MARCA.sub("", md)
    cuerpo = re.sub(r"```.*?```", "", cuerpo, flags=re.S)
    h1 = re.search(r"^# (.+)$", cuerpo, re.M)
    titulo = sin_simbolos(h1[1]) if h1 else ""
    resto = cuerpo[h1.end():] if h1 else cuerpo
    resto = re.sub(r"<!--.*?-->", "", resto, flags=re.S)
    resumen = ""
    for p in re.split(r"\n\s*\n", resto):
        s = p.strip()
        if s and not re.match(r"(#|\||>|!\[|\[!\[|[-*] |\d+\. |<|---|\[[^\]]+\]\([^)]*\)( ·|$))", s) and len(s) > 40:
            resumen = sin_simbolos(s)
            break
    secciones = [sin_simbolos(m) for m in re.findall(r"^## (.+)$", cuerpo, re.M)]
    secciones = [s for s in secciones if s and not re.match(r"(Fuentes|Referencias|Registro|Licencia)", s, re.I)]
    return titulo, resumen, secciones


def tiene_figura(md: str) -> bool:
    return bool(re.search(r"!\[[^\]]*\]\([^)]+\.svg\)|<img[^>]+\.svg|```mermaid", MARCA.sub("", md)))


def insertar(md: str, ruta_rel: str, destino_svg: str, alt: str) -> str:
    enlace = os.path.relpath(destino_svg, os.path.dirname(ruta_rel)).replace(os.sep, "/")
    bloque = f"<!-- figura:inicio -->\n![{alt}]({enlace})\n<!-- figura:fin -->\n\n"
    md = MARCA.sub("", md)
    if "<!-- cabecera:fin -->" in md:
        return md.replace("<!-- cabecera:fin -->\n", "<!-- cabecera:fin -->\n\n" + bloque, 1) if "<!-- cabecera:fin -->\n" in md else md
    m = re.search(r"^# .+\n", md, re.M)
    return md[: m.end()] + "\n" + bloque + md[m.end():].lstrip("\n") if m else bloque + md


def a_procesar() -> list:
    todos = subprocess.check_output(["git", "ls-files", "-co", "--exclude-standard"], cwd=RAIZ, text=True).splitlines()
    return [f for f in todos if f.endswith(".md") and f not in EXCLUIDOS and f not in EXCLUIR_PLANTILLAS
            and not f.startswith(EXCLUIR_PREFIJOS) and not f.startswith(("dist/", "node_modules/"))]


def color_de_bloque(num: int, grupos: dict) -> tuple:
    for g in grupos["grupos"]:
        if num in g["bloques"]:
            return g["titulo"], g["tipo"], PALETA_COLOR(g["titulo"])
    return "", "etapa", "azul"


def PALETA_COLOR(titulo: str) -> str:
    for emoji, c in COLOR_GRUPO.items():
        if titulo.startswith(emoji):
            return c
    return "azul"


def main(probar: Path | None = None) -> None:
    catalogo = json.loads((RAIZ / "curriculum/catalog.json").read_text(encoding="utf-8"))
    grupos = json.loads((RAIZ / "curriculum/grupos.json").read_text(encoding="utf-8"))
    por_bloque = {}
    for c in catalogo:
        por_bloque.setdefault(c["block"], []).append(c)
    hechos = 0
    for f in a_procesar():
        p = RAIZ / f
        md = p.read_text(encoding="utf-8")
        partes = f.split("/")
        nombre = partes[-1]
        solucion = re.fullmatch(r"(B\d\dC\d\d)\.md", nombre) and partes[0] == "solutions"
        if solucion:
            cid = nombre[:-3]
            destino = f"assets/diagramas/clases/{cid}.svg"
            if not (RAIZ / destino).is_file() or tiene_figura(md):
                continue
            nuevo = insertar(md, f, destino, f"Diagrama de la clase {cid}, con el que se corrige esta solución")
        elif tiene_figura(md):
            continue
        else:
            bloque = re.fullmatch(r"curriculum/(\d\d)-[^/]+/(README|AUTOEVALUACION)\.md", f)
            if bloque:
                num, tipo_pag = int(bloque[1]), bloque[2]
                gtit, gtipo, color = color_de_bloque(num, grupos)
                gnombre = sin_simbolos(gtit) if gtit else ""
                if tipo_pag == "README":
                    destino = f"assets/diagramas/bloques/B{num:02d}.svg"
                    contenido = figura_bloque(num, por_bloque[num][0]["block_title"], por_bloque[num], gnombre, gtipo, color)
                    alt = f"Las clases del bloque {num:02d}, en orden"
                else:
                    preguntas = [(int(n), cid) for n, cid in re.findall(r"^## (\d+)\..*?Repasa: \[(B\d\dC\d\d)", md, re.S | re.M)] or \
                        [(i + 1, cid) for i, cid in enumerate(re.findall(r"Repasa: \[(B\d\dC\d\d)", md))]
                    destino = f"assets/diagramas/autoevaluaciones/B{num:02d}.svg"
                    contenido = figura_autoeval(num, por_bloque[num][0]["block_title"], preguntas, color)
                    alt = f"Qué clase repasar según la pregunta que falles, bloque {num:02d}"
            else:
                titulo, resumen, secciones = analizar(md)
                clave = partes[0] if len(partes) > 1 else "raiz"
                color = COLOR_CARPETA.get(clave, "gris")
                etiqueta = {"docs": "Documentación", "practicas": "Práctica con datos reales", "templates": "Plantilla",
                            "proyectos": "Proyecto de cierre", "caso": "El caso completo", "agents": "Agentes",
                            "curriculum": "Programa", "raiz": "Repositorio"}.get(clave, "Repositorio")
                destino = "assets/diagramas/paginas/" + "--".join(partes).removesuffix(".md").lower() + ".svg"
                contenido = figura_pagina(titulo or nombre, resumen, secciones, color, etiqueta)
                alt = f"Mapa de la página: {titulo or nombre}"
            nuevo = insertar(md, f, destino, alt)
        if probar:
            (probar / Path(destino).name).write_text(contenido if not solucion else "", encoding="utf-8") if not solucion else None
            hechos += 1
            continue
        if not solucion:
            (RAIZ / destino).parent.mkdir(parents=True, exist_ok=True)
            (RAIZ / destino).write_text(contenido, encoding="utf-8")
        if nuevo != md:
            p.write_text(nuevo, encoding="utf-8")
        hechos += 1
    print(f"{hechos} páginas con figura")


if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "--probar":
        d = Path(sys.argv[2]); d.mkdir(parents=True, exist_ok=True)
        main(d)
    else:
        main()
