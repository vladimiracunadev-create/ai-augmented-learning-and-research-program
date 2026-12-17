"""Cada página .md lleva una figura SVG (o un diagrama mermaid), salvo las excepciones declaradas."""
import importlib.util
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("generar_figuras", ROOT / "scripts" / "generar_figuras.py")
gf = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gf)


class FigurasTest(unittest.TestCase):
    def test_cada_pagina_tiene_figura(self):
        hay = re.compile(r"!\[[^\]]*\]\([^)]+\.svg\)|<img[^>]+\.svg|```mermaid")
        sin = [f for f in gf.a_procesar() if not hay.search((ROOT / f).read_text(encoding="utf-8"))]
        self.assertEqual(sin, [], "páginas sin figura; corre scripts/generar_figuras.py")

    def test_las_figuras_apuntan_a_archivos_que_existen(self):
        malas = []
        for f in gf.a_procesar():
            for m in re.findall(r"!\[[^\]]*\]\(([^)\s]+\.svg)\)", (ROOT / f).read_text(encoding="utf-8")):
                if not m.startswith("http") and not (ROOT / f).parent.joinpath(m).resolve().is_file():
                    malas.append((f, m))
        self.assertEqual(malas, [])

    def test_repetir_el_generador_no_duplica(self):
        md = "# Título\n\n<!-- cabecera:fin -->\n\nTexto.\n"
        una = gf.insertar(md, "docs/X.md", "assets/diagramas/paginas/docs/X.svg", "alt")
        dos = gf.insertar(una, "docs/X.md", "assets/diagramas/paginas/docs/X.svg", "alt")
        self.assertEqual(una.count("<!-- figura:inicio -->"), 1)
        self.assertEqual(dos.count("<!-- figura:inicio -->"), 1)

    def test_las_excepciones_son_solo_las_declaradas(self):
        self.assertEqual(gf.EXCLUIDOS, {"AGENTS.md", "PROMPT-MAESTRO.md"})
        self.assertEqual(len(gf.EXCLUIR_PLANTILLAS), 10)


if __name__ == "__main__":
    unittest.main()
