import csv
import json
import sys
import tempfile
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"src"))
from advanced_learning.papers import (
    CHECKS,FIELDS,paper_init,paper_audit,paper_checklist,paper_manifest,
    paper_verify,paper_budget,paper_metrics
)

class PapersTest(unittest.TestCase):
    def test_metrics(self):
        self.assertEqual(paper_metrics([12,8,4,3,1])["h_index"],3)
        self.assertEqual(paper_metrics([10,6,5,4,0])["h_index"],4)
        self.assertEqual(paper_metrics([])["h_index"],0)
        with self.assertRaises(ValueError): paper_metrics([-1])
    def test_cost(self):
        self.assertEqual(paper_budget(200000,50000,2,8,0)["total"],.8)
        with self.assertRaises(ValueError): paper_budget(-1,2,3,4,0)
    def test_init_guard(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"study"; paper_init(ROOT,p,"Piloto sintético")
            self.assertTrue((p/"manuscript.md").exists())
            self.assertFalse(paper_checklist(p/"checklist.json")["complete_declared"])
            with self.assertRaises(FileExistsError): paper_init(ROOT,p,"Otra")
    def test_audit(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"claims.csv"
            with p.open("w",newline="",encoding="utf8") as f:
                w=csv.writer(f);w.writerow(FIELDS)
                w.writerow(["A01","Ejemplo","Fuente de prueba","p. 1","verified","Registro de prueba"])
            self.assertTrue(paper_audit(p)["complete_declared"])
            with p.open("a",encoding="utf8") as f: f.write("A02,Otro,,,,\n")
            self.assertFalse(paper_audit(p)["complete_declared"])
    def test_checklist(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"checks.json"
            p.write_text(json.dumps({k:{"confirmed":True,"reference":"fixture"} for k in CHECKS}))
            self.assertTrue(paper_checklist(p)["complete_declared"])
    def test_manifest_tampering(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d);(p/"file.md").write_text("a")
            self.assertEqual(paper_manifest(p)["files"],1)
            self.assertTrue(paper_verify(p)["verified"])
            (p/"file.md").write_text("b")
            self.assertEqual(paper_verify(p)["changed"],["file.md"])
            with self.assertRaises(FileExistsError): paper_manifest(p)
    def test_manifest_added_removed(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d);(p/"a").write_text("a")
            paper_manifest(p); (p/"a").unlink(); (p/"b").write_text("b")
            self.assertEqual(paper_verify(p)["added"],["b"])
            self.assertEqual(paper_verify(p)["removed"],["a"])

if __name__=="__main__": unittest.main()
