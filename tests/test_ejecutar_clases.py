from pathlib import Path
import sys
import unittest
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from ejecutar_clases import ARCHIVOS, bloques, diferencia, revisar_sql


class EjecutarClasesTest(unittest.TestCase):
    def test_asocia_la_salida_publicada(self):
        b = bloques("```python\nprint(1)\n```\n\nImprime:\n\n```text\n1\n```\n")
        self.assertEqual(b[0].salida, "1\n")

    def test_sin_salida_publicada(self):
        self.assertIsNone(bloques("```python\nprint(1)\n```\n\nTexto.\n")[0].salida)

    def test_salida_lejana_no_se_asocia(self):
        t = "```python\nprint(1)\n```\n" + "a" * 600 + "\n```text\notra cosa\n```\n"
        self.assertIsNone(bloques(t)[0].salida)

    def test_bloque_sangrado_en_una_lista(self):
        b = bloques("3. Paso.\n\n   ```python\n   if True:\n       print(1)\n   ```\n")
        self.assertEqual(b[0].codigo, "if True:\n    print(1)\n")

    def test_salidas_iguales(self):
        self.assertIsNone(diferencia("a  \nb\n", "a\nb"))

    def test_salida_distinta(self):
        self.assertIn("línea 2", diferencia("a\n0,70", "a\n1,10"))

    def test_faltan_lineas(self):
        self.assertIn("2 líneas", diferencia("a\nb", "a"))

    def test_los_archivos_de_apoyo_salen_de_la_clase(self):
        archivos = ARCHIVOS["B37C04", 2]()
        self.assertIn("User-agent", archivos["robots-ejemplo.txt"])
        self.assertIn("<html", archivos["repositorio.html"])

    def test_sql_de_la_clase_y_de_la_solucion(self):
        self.assertEqual(revisar_sql(), [])


if __name__ == "__main__":
    unittest.main()
