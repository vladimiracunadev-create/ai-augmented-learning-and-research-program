"""Ejecuta el código que publican las clases y comprueba que haga lo que la clase dice.

Uso:
  uv run --no-project --python 3.12 --with-requirements scripts/requisitos-clases.txt python scripts/ejecutar_clases.py
  python scripts/ejecutar_clases.py --r      (solo los ejemplos en R; necesita Rscript)

- Python: corre cada bloque ```python en una carpeta vacía. Si la clase muestra la salida justo
  después, en un bloque ```text, la compara línea por línea.
- Las prácticas de practicas/ se corren igual, con sus datos al lado.
- SQL: corre las consultas de B37C03 y de su solución en SQLite y comprueba los resultados.
- R: corre B37C02 y su solución, y coteja las cifras con la tabla que publica la clase.
"""
import re
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import textwrap
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VALLA = re.compile(r"^([ \t]*)(`{3,})([\w-]*)[^\n]*\n(.*?)^\1\2[ \t]*$", re.S | re.M)
SALIDA = ("", "text", "output", "txt", "console")


@dataclass
class Bloque:
    lenguaje: str
    codigo: str
    linea: int
    salida: object = None


def bloques(texto: str) -> list:
    """Bloques de código del documento; cada uno con la salida publicada a continuación, si la hay."""
    encontrados = list(VALLA.finditer(texto))
    res = []
    for i, m in enumerate(encontrados):
        b = Bloque(m[3], textwrap.dedent(m[4]), texto[:m.start()].count("\n") + 1)
        sig = encontrados[i + 1] if i + 1 < len(encontrados) else None
        if sig and sig[3] in SALIDA and sig.start() - m.end() < 500:
            b.salida = textwrap.dedent(sig[4])
        res.append(b)
    return res


def diferencia(esperada: str, real: str):
    """None si coinciden (sin contar espacios al final); si no, la primera línea distinta."""
    a = [x.rstrip() for x in esperada.strip().splitlines()]
    b = [x.rstrip() for x in real.strip().splitlines()]
    for n, (x, y) in enumerate(zip(a, b), 1):
        if x != y:
            return f"línea {n}\n      la clase dice: {x}\n      el código da:  {y}"
    if len(a) != len(b):
        return f"la clase muestra {len(a)} líneas y el código imprime {len(b)}"
    return None


def clase(ident: str) -> Path:
    return next((ROOT / "curriculum").glob(f"*/{ident}-*.md"))


def solucion(ident: str) -> Path:
    return ROOT / "solutions" / f"{ident}.md"


def _con_texto(ident: str, marca: str) -> str:
    return next(b.codigo for b in bloques(clase(ident).read_text(encoding="utf-8"))
                if b.lenguaje != "python" and marca in b.codigo)


# Bloques que no se pueden correr en frío. La clave es (clase, número de bloque Python).
OMITIR = {("B37C04", 1): "consulta la API de Crossref: depende de internet y de la fecha"}
ARCHIVOS = {
    ("B07C06", 1): lambda: {"notas.txt": "70\n80\n90\n"},
    ("B37C04", 2): lambda: {"robots-ejemplo.txt": _con_texto("B37C04", "User-agent"),
                            "repositorio.html": _con_texto("B37C04", "<html")},
}


def revisar_python() -> list:
    fallas, corridos, comparados = [], 0, 0
    rutas = sorted((ROOT / "curriculum").glob("*/B*.md")) + sorted((ROOT / "practicas").glob("[0-9]*.md"))
    for ruta in rutas:
        ident = ruta.name[:6]
        python = [b for b in bloques(ruta.read_text(encoding="utf-8")) if b.lenguaje == "python"]
        for n, b in enumerate(python, 1):
            donde = f"{ruta.relative_to(ROOT).as_posix()}:{b.linea}"
            if (ident, n) in OMITIR:
                print(f"  omitido   {donde}  ({OMITIR[ident, n]})")
                continue
            with tempfile.TemporaryDirectory() as tmp:
                if ruta.parent.name == "practicas":
                    shutil.copytree(ruta.parent / "datos", Path(tmp, "datos"))
                for nombre, contenido in ARCHIVOS.get((ident, n), dict)().items():
                    Path(tmp, nombre).write_text(contenido, encoding="utf-8")
                try:
                    r = subprocess.run([sys.executable, "-I", "-c", b.codigo], cwd=tmp,
                                       capture_output=True, text=True, timeout=240)
                except subprocess.TimeoutExpired:
                    fallas.append(f"{donde}: pasó de 240 segundos")
                    continue
            corridos += 1
            if r.returncode:
                fallas.append(f"{donde}: el código falla\n      " + r.stderr.strip()[-600:])
            elif b.salida is not None:
                comparados += 1
                d = diferencia(b.salida, r.stdout)
                if d:
                    fallas.append(f"{donde}: la salida no coincide, {d}")
    print(f"Python: {corridos} bloques ejecutados, {comparados} con la salida cotejada")
    return fallas


def revisar_sql() -> list:
    fallas = []
    b = bloques(clase("B37C03").read_text(encoding="utf-8"))
    programa = next(x.codigo for x in b if x.lenguaje == "python")
    esquema = programa.split('executescript("""')[1].split('""")')[0]
    consultas = [x.codigo for x in b if x.lenguaje == "sql"]
    con = sqlite3.connect(":memory:")
    con.executescript(esquema)
    con.execute(consultas[0]).fetchall()
    obtenido = con.execute(consultas[1]).fetchall()
    con.close()
    esperado = [(2025, 3, 3, 5.0), (2026, 3, 2, 4.0)]
    if obtenido != esperado:
        fallas.append(f"B37C03, ejercicio básico: se esperaba {esperado} y dio {obtenido}")

    con = sqlite3.connect(":memory:")
    con.executescript("""
    CREATE TABLE paciente (id INTEGER PRIMARY KEY, sector TEXT);
    CREATE TABLE consulta (id INTEGER PRIMARY KEY, id_paciente INTEGER, fecha TEXT, motivo TEXT);
    INSERT INTO paciente VALUES (1,'norte'), (2,'norte'), (3,'sur'), (4,'sur');
    INSERT INTO consulta (id_paciente, fecha) VALUES
      (2,'2026-03-01'), (2,'2026-04-01'), (2,'2026-05-01'), (3,'2025-06-01'), (4,'2026-07-01');
    """)
    sql = next(x.codigo for x in bloques(solucion("B37C03").read_text(encoding="utf-8")) if x.lenguaje == "sql")
    obtenido = con.execute(sql).fetchall()
    con.close()
    esperado = [("norte", 2, 1, 50.0, 1.5), ("sur", 2, 1, 50.0, 0.5)]
    if obtenido != esperado:
        fallas.append(f"solutions/B37C03.md: se esperaba {esperado} y dio {obtenido}")
    print("SQL: 3 consultas ejecutadas")
    return fallas


COTEJO_R = r'''
g <- function(m) resumen$nota[resumen$modalidad == m, ]
cerca <- function(nombre, real, esperado, tol = 0.001) {
  if (!isTRUE(abs(unname(real) - esperado) <= tol))
    stop(sprintf("%s: la clase dice %s y R da %s", nombre, esperado, format(real, digits = 6)))
}
stopifnot(is.na(mean(datos$nota)))
cerca("media sin NA", mean(datos$nota, na.rm = TRUE), 5.527)
cerca("n presencial", g("presencial")[["n"]], 6, 0)
cerca("media presencial", g("presencial")[["media"]], 5.833)
cerca("DE presencial", g("presencial")[["de"]], 0.413)
cerca("n distancia", g("distancia")[["n"]], 5, 0)
cerca("media distancia", g("distancia")[["media"]], 5.160)
cerca("DE distancia", g("distancia")[["de"]], 0.462)
cerca("diferencia", diff(rev(prueba$estimate)), -0.673)
cerca("t de Welch", prueba$statistic, -2.526)
cerca("grados de libertad", prueba$parameter, 8.20, 0.01)
cerca("valor p", prueba$p.value, 0.035)
cerca("IC inferior", prueba$conf.int[1], -1.285)
cerca("IC superior", prueba$conf.int[2], -0.061)
cat("Las cifras coinciden con la tabla de la clase.\n")
'''


def revisar_r() -> list:
    if not shutil.which("Rscript"):
        return ["no se encontró Rscript"]

    def r(ident, codigo, archivos=None):
        with tempfile.TemporaryDirectory() as tmp:
            for nombre, contenido in (archivos or {}).items():
                Path(tmp, nombre).write_text(contenido, encoding="utf-8")
            Path(tmp, "guion.R").write_text(codigo, encoding="utf-8")
            res = subprocess.run(["Rscript", "guion.R"], cwd=tmp, capture_output=True, text=True, timeout=240)
        print(res.stdout)
        return [f"{ident}: " + res.stderr.strip()[-900:]] if res.returncode else []

    ejemplo = next(x.codigo for x in bloques(clase("B37C02").read_text(encoding="utf-8")) if x.lenguaje == "r")
    sol = next(x.codigo for x in bloques(solucion("B37C02").read_text(encoding="utf-8")) if x.lenguaje == "r")
    csv = "id,carrera,puntaje\n1,A,20\n2,A,30\n3,B,999\n4,B,40\n5,C,25\n6,C,35\n"
    return (r("B37C02", ejemplo + COTEJO_R)
            + r("solutions/B37C02.md", sol, {"bienestar.csv": csv}))


def main(argv: list) -> int:
    fallas = revisar_r() if "--r" in argv else revisar_python() + revisar_sql()
    for f in fallas:
        print(f"\nFALLA  {f}")
    print(f"\n{len(fallas)} fallas" if fallas else "\nTodo en orden")
    return 1 if fallas else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
