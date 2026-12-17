"""Regenera las tablas de bloques del README y del índice a partir de catalog.json y grupos.json.

Las etapas A–F (bloques 01–30) llevan proyecto integrador; los talleres se toman cuando se necesitan.
Uso: python3 scripts/actualizar_indices.py
"""
import json
import os
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]


def cargar():
    catalogo = json.loads((RAIZ / "curriculum/catalog.json").read_text(encoding="utf-8"))
    grupos = json.loads((RAIZ / "curriculum/grupos.json").read_text(encoding="utf-8"))
    bloques = {}
    for c in catalogo:
        b = bloques.setdefault(c["block"], {"titulo": c["block_title"], "clases": 0, "horas": 0,
                                            "carpeta": os.path.basename(os.path.dirname(c["path"]))})
        b["clases"] += 1
        b["horas"] += c["hours"]
    return bloques, grupos


def validar(bloques, grupos):
    puestos = [b for g in grupos["grupos"] for b in g["bloques"]]
    assert sorted(puestos) == sorted(bloques), "cada bloque va en un grupo, y solo en uno"
    faltan = [b for b in bloques if str(b) not in grupos["que_se_ve"]]
    assert not faltan, f"falta «qué se ve» de los bloques {faltan}"


def tabla_readme(bloques, grupos):
    filas = ["| # | Bloque | Clases | Qué se ve |", "|:---:|---|:---:|---|"]
    taller = False
    for g in grupos["grupos"]:
        if g["tipo"] == "taller" and not taller:
            filas.append("| | **🛠️ TALLERES** · se toman cuando los necesitas, no después del 30 | | |")
            taller = True
        filas.append(f"| | **{g['titulo']}** | | |")
        for n in g["bloques"]:
            b = bloques[n]
            filas.append(f"| {n:02d} | [{b['titulo']}](curriculum/{b['carpeta']}/README.md) | {b['clases']} | {grupos['que_se_ve'][str(n)]} |")
    return "\n".join(filas)


def tabla_indice(bloques, grupos):
    filas = ["| Bloque | Clases | Horas |", "|---|---:|---:|"]
    taller = False
    for g in grupos["grupos"]:
        if g["tipo"] == "taller" and not taller:
            filas.append("| **🛠️ TALLERES** · se toman cuando los necesitas | | |")
            taller = True
        filas.append(f"| **{g['titulo']}** | | |")
        for n in g["bloques"]:
            b = bloques[n]
            filas.append(f"| [{n:02d} · {b['titulo']}]({b['carpeta']}/README.md) | {b['clases']} | {b['horas']} |")
    return "\n".join(filas)


def reemplazar(ruta, nombre, cuerpo, patron_viejo):
    p = RAIZ / ruta
    t = p.read_text(encoding="utf-8")
    marca = re.compile(rf"<!-- {nombre}:inicio -->.*?<!-- {nombre}:fin -->", re.S)
    nuevo = f"<!-- {nombre}:inicio -->\n{cuerpo}\n<!-- {nombre}:fin -->"
    if marca.search(t):
        t = marca.sub(lambda _: nuevo, t)
    else:
        t, n = re.subn(patron_viejo, lambda _: nuevo, t, count=1, flags=re.M)
        assert n == 1, f"no encontré la tabla vieja en {ruta}"
    p.write_text(t, encoding="utf-8")


def main():
    bloques, grupos = cargar()
    validar(bloques, grupos)
    reemplazar("README.md", "bloques", tabla_readme(bloques, grupos),
               r"^\| # \| Bloque \| Clases \| Qué se ve \|\n(?:\|[^\n]*\n?)+")
    reemplazar("curriculum/INDEX.md", "bloques", tabla_indice(bloques, grupos),
               r"^\| Bloque \| Clases \| Horas \|\n(?:\|[^\n]*\n?)+")
    print(len(bloques), "bloques en", len(grupos["grupos"]), "grupos")


if __name__ == "__main__":
    main()
