from pathlib import Path
import sys
import unittest
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "web"))
from preparar import REPO, convertir, navegacion, reescribir_enlace


class SitioTest(unittest.TestCase):
    def test_enlace_publicado_no_cambia(self):
        self.assertEqual(reescribir_enlace("../docs/GLOSARIO.md#aprendizaje", "curriculum/INDEX.md"),
                         "../docs/GLOSARIO.md#aprendizaje")

    def test_enlace_fuera_del_sitio_va_a_github(self):
        self.assertEqual(reescribir_enlace("../LICENSE", "docs/README.md"), f"{REPO}/blob/main/LICENSE")

    def test_enlace_a_carpeta_con_indice(self):
        self.assertEqual(reescribir_enlace("docs/", "README.md"), "docs/README.md")

    def test_alerta(self):
        r = convertir("> [!WARNING]\n> Cuidado.\n\nSigue.", "README.md")
        self.assertIn("!!! warning", r)
        self.assertIn("    Cuidado.", r)
        self.assertIn("\nSigue.", r)

    def test_details_procesa_markdown(self):
        self.assertIn('<details markdown="1">', convertir("<details>", "README.md"))

    def test_lista_tras_parrafo(self):
        self.assertEqual(convertir("Texto:\n- uno\n- dos", "README.md"), "Texto:\n\n- uno\n- dos")

    def test_codigo_intacto(self):
        t = "```md\n> [!NOTE]\n[x](../LICENSE)\n```"
        self.assertEqual(convertir(t, "README.md"), t)

    def test_navegacion_incluye_todas_las_clases(self):
        curso = navegacion()[1]["Curso"]
        clases = [p for b in curso[1:] for paginas in b.values() for p in paginas
                  if isinstance(p, dict) and "/B" in next(iter(p.values()))]
        self.assertEqual(len(clases), 195)

    def test_navegacion_incluye_empieza_aqui_una_sola_vez(self):
        nav = navegacion()
        self.assertIn({"Empieza aquí": "docs/EMPIEZA-AQUI.md"}, nav)
        documentacion = next(x["Documentación"] for x in nav if "Documentación" in x)
        self.assertNotIn("docs/EMPIEZA-AQUI.md", documentacion)

    def test_navegacion_incluye_las_practicas(self):
        paginas = next(x["Prácticas"] for x in navegacion() if "Prácticas" in x)
        self.assertEqual(len(paginas), 4)

    def test_navegacion_incluye_las_plantillas(self):
        paginas = next(x["Plantillas"] for x in navegacion() if "Plantillas" in x)
        self.assertEqual(len(paginas), 6)

    def test_cada_plantilla_tiene_su_descarga(self):
        carpeta = ROOT / "templates" / "para-llenar"
        for md in carpeta.glob("[0-9]*.md"):
            extension = ".xlsx" if "presupuesto" in md.stem else ".docx"
            self.assertTrue(md.with_suffix(extension).is_file(), md.name)


if __name__ == "__main__":
    unittest.main()
