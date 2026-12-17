"""Genera los Word y el Excel de templates/para-llenar/.

Los .docx salen del texto que hay bajo la primera línea `---` de cada .md; el presupuesto se arma aquí.
Uso: uv run --no-project --with pypandoc-binary --with python-docx --with openpyxl python scripts/generar_plantillas.py
"""
from pathlib import Path

import pypandoc
from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side

DESTINO = Path(__file__).resolve().parents[1] / "templates" / "para-llenar"


def bordes(tabla) -> None:
    caja = OxmlElement("w:tblBorders")
    for lado in ("top", "left", "bottom", "right", "insideH", "insideV"):
        e = OxmlElement(f"w:{lado}")
        for k, v in (("val", "single"), ("sz", "4"), ("color", "9CA3AF")):
            e.set(qn(f"w:{k}"), v)
        caja.append(e)
    tabla._tbl.tblPr.append(caja)


def word(md: Path) -> None:
    cuerpo = md.read_text(encoding="utf-8").split("\n---\n", 1)[1]
    salida = md.with_suffix(".docx")
    pypandoc.convert_text(cuerpo, "docx", format="gfm", outputfile=str(salida),
                          extra_args=["--shift-heading-level-by=-1"])
    doc = Document(salida)
    normal = doc.styles["Normal"]
    normal.font.name, normal.font.size = "Calibri", Pt(11)
    for s in doc.sections:
        s.page_width, s.page_height = Cm(21.59), Cm(27.94)  # carta
        s.left_margin = s.right_margin = s.top_margin = s.bottom_margin = Cm(2.2)
    for t in doc.tables:
        bordes(t)
    doc.save(salida)


FINO = Side(style="thin", color="9CA3AF")
CAJA = Border(left=FINO, right=FINO, top=FINO, bottom=FINO)
AZUL = PatternFill("solid", fgColor="1D4ED8")
AMARILLO = PatternFill("solid", fgColor="FEF3C7")
GRIS = PatternFill("solid", fgColor="F3F4F6")
PESOS = '"$"#,##0;-"$"#,##0'
FILAS = range(8, 28)


def hoja_presupuesto(h, lineas, tope, contingencia, titulo) -> None:
    h["A1"] = titulo
    h["A1"].font = Font(bold=True, size=14)
    h["A3"], h["C3"] = "Tope del fondo", tope
    h["A4"], h["C4"] = "Contingencia (%)", contingencia
    h["D3"] = "Llena las celdas amarillas. Si no hay tope, déjalo vacío."
    h["D4"] = "Si las bases no admiten contingencia, pon 0."
    for c in ("C3", "C4"):
        h[c].fill, h[c].border = AMARILLO, CAJA
    h["C3"].number_format = PESOS
    h["C4"].number_format = "0%"
    cabeceras = ["N.º", "Línea de gasto", "¿Para qué?", "Cantidad", "Precio unitario", "Monto",
                 "¿Por qué esa cantidad?", "¿De dónde sale ese precio?"]
    for i, texto in enumerate(cabeceras, 1):
        c = h.cell(row=7, column=i, value=texto)
        c.font, c.fill, c.border = Font(bold=True, color="FFFFFF"), AZUL, CAJA
        c.alignment = Alignment(wrap_text=True, vertical="center")
    for n, f in enumerate(FILAS, 1):
        datos = lineas[n - 1] if n <= len(lineas) else (None,) * 6
        nombre, para, cantidad, precio, por_cantidad, por_precio = datos
        valores = [n, nombre, para, cantidad, precio,
                   f'=IF(COUNT(D{f}:E{f})=2,D{f}*E{f},"")', por_cantidad, por_precio]
        for i, v in enumerate(valores, 1):
            c = h.cell(row=f, column=i, value=v)
            c.border = CAJA
            c.alignment = Alignment(wrap_text=True, vertical="top")
            if i in (2, 3, 4, 5, 7, 8):
                c.fill = AMARILLO
            if i in (5, 6):
                c.number_format = PESOS
    totales = [(29, "Subtotal", "=SUM(F8:F27)"),
               (30, "Contingencia", "=ROUND(F29*C4,0)"),
               (31, "TOTAL QUE PIDES", "=F29+F30"),
               (33, "¿Cabe en el tope?", '=IF(C3="","Sin tope indicado",IF(F31<=C3,"Sí, sobran "&TEXT(C3-F31,"#,##0"),"No: te pasas por "&TEXT(F31-C3,"#,##0")))')]
    for f, nombre, formula in totales:
        h.cell(row=f, column=5, value=nombre).font = Font(bold=True)
        c = h.cell(row=f, column=6, value=formula)
        c.font, c.fill, c.border, c.number_format = Font(bold=True), GRIS, CAJA, PESOS
    for col, ancho in zip("ABCDEFGH", (7, 30, 34, 11, 20, 16, 38, 38)):
        h.column_dimensions[col].width = ancho
    h.freeze_panes = "A8"
    h.page_setup.orientation = "landscape"
    h.sheet_properties.pageSetUpPr.fitToPage = True


def excel() -> None:
    libro = Workbook()
    h = libro.active
    h.title = "Presupuesto"
    hoja_presupuesto(h, [], None, 0, "Presupuesto de mi proyecto")
    a = libro.create_sheet("Aportes")
    a["A1"] = "Lo que aporto yo o mi institución (no se suma a lo que pido)"
    a["A1"].font = Font(bold=True, size=14)
    for i, texto in enumerate(["Aporte", "Quién lo pone", "Cómo se acredita", "Qué se cae si desaparece"], 1):
        c = a.cell(row=3, column=i, value=texto)
        c.font, c.fill, c.border = Font(bold=True, color="FFFFFF"), AZUL, CAJA
    for f in range(4, 19):
        for i in range(1, 5):
            c = a.cell(row=f, column=i)
            c.fill, c.border = AMARILLO, CAJA
    for col in "ABCD":
        a.column_dimensions[col].width = 38
    ejemplo = [
        ("Incentivos", "Participación", 36, 10000, "30 entrevistas + 6 incompletas, que se pagan igual", "Ficticio"),
        ("Transcripción", "Producir el corpus", 30, 25000, "Una por entrevista", "Ficticio"),
        ("Revisión de transcripciones", "Calidad del dato", 60, 9000, "30 entrevistas × 2 horas", "Ficticio"),
        ("Grabadora", "Registrar las entrevistas", 1, 120000, "Un equipo", "Ficticio"),
        ("Respaldo cifrado", "Proteger los audios", 1, 70000, "Un respaldo", "Ficticio"),
        ("Traslados", "Entrevistar en domicilio", 40, 6000, "40 visitas", "Ficticio"),
        ("Anonimización y documentación", "Poder analizar", 25, 9000, "25 horas", "Ficticio"),
        ("Taller de devolución", "Devolver los resultados", 1, 150000, "Un taller", "Ficticio"),
    ]
    hoja_presupuesto(libro.create_sheet("Ejemplo"), ejemplo, 2500000, 0.10,
                     "Ejemplo ficticio, antes de recortar (clase B38C05)")
    libro.save(DESTINO / "05-presupuesto.xlsx")


if __name__ == "__main__":
    for md in sorted(DESTINO.glob("0[1-4]-*.md")):
        word(md)
    excel()
    print(*sorted(p.name for p in DESTINO.iterdir() if p.suffix != ".md"), sep="\n")
