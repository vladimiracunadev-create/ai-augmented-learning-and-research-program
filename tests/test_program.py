import copy
import json
from pathlib import Path
import sys
import tempfile
import unittest
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"src"))
from advanced_learning.cli import assess, export, plan, read_catalog, report, search, workflow

class ProgramTest(unittest.TestCase):
    def setUp(self):
        self.data=json.loads((ROOT/"examples/evaluation.json").read_text(encoding="utf-8"))
    def test_catalog(self):
        c=read_catalog(ROOT)
        self.assertEqual(len(c),209)
        self.assertEqual(len({x["id"] for x in c}),209)
        self.assertEqual(len({x["block"] for x in c}),44)
        for x in c:
            self.assertTrue((ROOT/x["path"]).is_file())
    def test_search(self):
        self.assertTrue(search(ROOT,"hipótesis"))
        self.assertEqual(search(ROOT,"xyzxyzxyz"),[])
    def test_scores(self):
        r=assess(self.data)
        self.assertGreater(r["weighted_score"],80)
        self.assertEqual(r["internal_status"],"pendiente")
        self.assertIn("originalidad menor a 85",r["pending"])
    def test_doctoral_gates(self):
        d=copy.deepcopy(self.data)
        d["scores"]={k:95 for k in d["scores"]}
        self.assertEqual(assess(d)["internal_status"],"pendiente")
        d["gates"]={k:{"confirmed":True,"reference":"fixture sintético"} for k in d["gates"]}
        self.assertEqual(assess(d)["pending"],[])
    def test_invalid_scores(self):
        for bad in [101,-1,True,float("nan")]:
            d=copy.deepcopy(self.data);d["scores"]["methods"]=bad
            with self.assertRaises(ValueError): assess(d)
    def test_missing_evidence(self):
        self.data["evidence"]["methods"]=""
        with self.assertRaises(ValueError): assess(self.data)
    def test_report(self):
        r=report(ROOT/"datasets/synthetic_learning.csv")
        self.assertEqual(r["groups"]["ia_directa"]["n"],3)
        self.assertAlmostEqual(r["groups"]["ia_directa"]["gap"],23.67)
        self.assertEqual(r["groups"]["sin_ia"]["gap"],0)
    def test_plan(self):
        r=plan(ROOT,10)
        self.assertEqual(r["total_hours"],788)
        self.assertEqual(r["weeks"],79)
        with self.assertRaises(ValueError): plan(ROOT,0)
    def test_workflow(self):
        with tempfile.TemporaryDirectory() as d:
            out=Path(d)/"study"
            self.assertEqual(workflow(ROOT,"Pregunta de prueba",out)["roles"],8)
            self.assertEqual(len(list(out.glob("*.md"))),8)
            with self.assertRaises(FileExistsError): workflow(ROOT,"Otra pregunta",out)
    def test_export(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"data.jsonl"
            r=export(ROOT,p)
            rows=[json.loads(x) for x in p.read_text(encoding="utf-8").splitlines()]
            self.assertEqual(len(rows),r["chunks"])
            self.assertEqual(len({row["id"] for row in rows}),len(rows))
            self.assertEqual(len({row["lesson_id"] for row in rows}),209)

    def test_autoevaluaciones(self):
        import re
        files=sorted((ROOT/"curriculum").glob("*/AUTOEVALUACION.md"))
        self.assertEqual(len(files),44)
        for f in files:
            questions=re.split(r"(?m)^## \d+\. ",f.read_text(encoding="utf-8"))[1:]
            self.assertEqual(len(questions),10,f)
            for q in questions:
                self.assertEqual(re.findall(r"(?m)^- \*\*([A-D])\.\*\*",q),list("ABCD"),f)
                self.assertEqual(len(re.findall(r"\*\*Correcta: [A-D]\.\*\*",q)),1,f)

if __name__=="__main__":
    unittest.main()
