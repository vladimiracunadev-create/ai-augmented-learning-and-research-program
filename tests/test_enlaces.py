from pathlib import Path
import socket
import sys
import unittest
import urllib.error
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from revisar_enlaces import DUDOSO, OK, ROTO, clasificar, destino, extraer, informe


class EnlacesTest(unittest.TestCase):
    def test_extrae_enlaces_y_autoenlaces(self):
        t = "Ver [a](https://uno.cl/x) y <https://dos.cl/y>."
        self.assertEqual(extraer(t), {"https://uno.cl/x", "https://dos.cl/y"})

    def test_conserva_parentesis_de_un_doi(self):
        u = "https://doi.org/10.1016/S0140-6736(07)61602-X"
        self.assertEqual(extraer(f"[x]({u})"), {u})

    def test_ignora_codigo_e_insignias(self):
        t = "`[a](https://uno.cl)`\n```md\n[b](https://dos.cl)\n```\n![v](https://img.shields.io/badge/x)"
        self.assertEqual(extraer(t), set())

    def test_ignora_estrellas_de_github_pero_no_el_repositorio(self):
        t = "[a](https://github.com/x/y/stargazers) [b](https://github.com/x/y)"
        self.assertEqual(extraer(t), {"https://github.com/x/y"})

    def test_doi_va_al_registro(self):
        self.assertEqual(destino("https://doi.org/10.1000/abc"), "https://doi.org/api/handles/10.1000/abc")

    def test_doi_codificado_no_se_codifica_dos_veces(self):
        self.assertEqual(destino("https://doi.org/10.1000/a%28b%29"), "https://doi.org/api/handles/10.1000/a(b)")

    def test_roto_solo_si_no_existe(self):
        for codigo in (404, 410):
            self.assertEqual(clasificar(codigo)[0], ROTO)
        for codigo in (401, 403, 429, 500, 503):
            self.assertEqual(clasificar(codigo)[0], DUDOSO)
        self.assertEqual(clasificar(200)[0], OK)

    def test_dominio_inexistente_es_roto(self):
        e = urllib.error.URLError(socket.gaierror(socket.EAI_NONAME, "Name or service not known"))
        self.assertEqual(clasificar(error=e)[0], ROTO)

    def test_fallo_temporal_no_es_roto(self):
        for e in (TimeoutError("lento"), urllib.error.URLError(socket.gaierror(socket.EAI_AGAIN, "temporal"))):
            self.assertEqual(clasificar(error=e)[0], DUDOSO)

    def test_informe_dice_en_que_archivo_esta(self):
        u = "https://uno.cl/x"
        texto = informe({u: ["curriculum/a.md"]}, {u: (ROTO, "HTTP 404")})
        self.assertIn("**1 rotos**", texto)
        self.assertIn("`curriculum/a.md`", texto)


if __name__ == "__main__":
    unittest.main()
