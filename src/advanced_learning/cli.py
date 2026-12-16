"""CLI sin dependencias externas; mide evidencias declaradas, no otorga grados."""
import argparse
import csv
import json
import math
import re
import statistics
import unicodedata
from . import papers
from pathlib import Path

WEIGHTS = {
    "conceptual": 15, "application": 10, "critical": 15,
    "methods": 15, "originality": 15, "experimentation": 10,
    "reproducibility": 10, "communication": 5, "autonomy": 5,
}
GATES = ("integrity", "external_review", "defense", "original_contribution")
ROLES = ("tutor", "mentor", "bibliographer", "critic", "specialist",
         "experimenter", "verifier", "committee")

def read_catalog(root):
    return json.loads((root / "curriculum/catalog.json").read_text(encoding="utf-8"))

def normalize(s):
    return "".join(c for c in unicodedata.normalize("NFKD", s.casefold())
                   if not unicodedata.combining(c))

def search(root, query):
    terms = re.findall(r"\w+", normalize(query))
    if not terms:
        raise ValueError("Indica términos de búsqueda")
    results = []
    for item in read_catalog(root):
        body = normalize((root / item["path"]).read_text(encoding="utf-8"))
        score = sum(body.count(t) for t in terms)
        if score:
            results.append((score, item["id"], item["title"], item["path"]))
    return sorted(results, key=lambda x: (-x[0], x[1]))

def numeric(value, name):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{name}: se requiere un número")
    if not math.isfinite(value) or not 0 <= value <= 100:
        raise ValueError(f"{name}: fuera de intervalo 0–100")
    return float(value)

def assess(data):
    level = data["level"]
    if level not in ("advanced", "doctoral", "general"):
        raise ValueError("Nivel desconocido")
    scores = data["scores"]
    if set(scores) != set(WEIGHTS):
        raise ValueError("Se requieren los nueve criterios exactos")
    evidence = data["evidence"]
    if not isinstance(evidence, dict) or any(
        not isinstance(evidence.get(k), str) or not evidence[k].strip()
        for k in WEIGHTS
    ):
        raise ValueError("Cada criterio necesita evidencia textual")
    scores = {k: numeric(v, k) for k, v in scores.items()}
    weighted = sum(WEIGHTS[k] * v / 100 for k, v in scores.items())
    pending = []
    if weighted < 80:
        pending.append("puntaje ponderado menor a 80")
    if level in ("advanced", "doctoral"):
        pending.extend(f"{k} menor a 75" for k in ("methods", "reproducibility", "autonomy")
                       if scores[k] < 75)
    gates = data.get("gates", {})
    # Los registros de revisión son declarados; no se verifica autenticidad aquí.
    required = GATES if level == "doctoral" else ("integrity",)
    for k in required:
        record = gates.get(k, {})
        if not isinstance(record, dict) or record.get("confirmed") is not True or not (
            isinstance(record.get("reference"), str) and record["reference"].strip()
        ):
            pending.append(f"evidencia declarada pendiente: {k}")
    if level == "doctoral" and scores["originality"] < 85:
        pending.append("originalidad menor a 85")
    return {"weighted_score": round(weighted, 2), "level": level, "pending": pending,
            "internal_status": "criterios declarados completos" if not pending else "pendiente",
            "disclaimer": "Rúbrica orientativa; no verifica evidencia, no certifica un grado."}

def report(file):
    groups = {}
    with file.open(encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            if row["mode"] not in ("sin_ia", "ia_directa", "ia_socratica"):
                raise ValueError("Modalidad desconocida")
            vals = {k: numeric(float(row[k]), k) for k in ("pre", "assisted", "autonomous", "retention30")}
            hrs = float(row["hours"])
            if not math.isfinite(hrs) or hrs <= 0:
                raise ValueError("Las horas deben ser positivas y finitas")
            vals.update(hours=hrs, gap=vals["assisted"]-vals["autonomous"],
                        gain=vals["autonomous"]-vals["pre"], loss=vals["autonomous"]-vals["retention30"])
            groups.setdefault(row["mode"], []).append(vals)
    if not groups:
        raise ValueError("CSV sin registros")
    result = {}
    for mode, rows in sorted(groups.items()):
        result[mode] = {"n": len(rows), **{
            key: round(statistics.mean(r[key] for r in rows),2) for key in rows[0]
        }, "sd_autonomous": round(statistics.stdev(r["autonomous"] for r in rows),2) if len(rows)>1 else None}
    return {"groups": result, "warning": "Descriptivo; no prueba causalidad. Dataset incluido sintético."}

def plan(root, hours):
    if not math.isfinite(hours) or hours <= 0:
        raise ValueError("Horas semanales deben ser positivas")
    catalog = read_catalog(root)
    total = 0
    entries = []
    for item in catalog:
        start = math.floor(total / hours) + 1
        total += item["hours"]
        end = math.ceil(total / hours)
        entries.append({"id": item["id"], "title": item["title"], "week_start": start, "week_end": end})
    return {"hours_per_week": hours, "total_hours": total, "weeks": math.ceil(total/hours),
            "note": "Estimación inicial; adaptar tras diagnóstico. Incluye clases, no formación doctoral completa.",
            "schedule": entries}

def workflow(root, question, out):
    if not question.strip():
        raise ValueError("Pregunta vacía")
    out.mkdir(parents=True, exist_ok=False)
    for i, role in enumerate(ROLES, 1):
        profile=(root/"agents"/f"{role}.md").read_text(encoding="utf-8")
        (out/f"{i:02d}-{role}.md").write_text(
            f"# Pregunta del investigador\n\n{question}\n\n{profile}\n\n"
            "## Entrega humana revisada\nPendiente. Verifica insumos y revisa antes del siguiente paso.\n",
            encoding="utf-8")
    (out/"status.json").write_text(json.dumps(
        {"question":question,"roles":[{"id":r,"status":"pending"} for r in ROLES],"mode":"manual"},
        ensure_ascii=False, indent=2),encoding="utf-8")
    return {"directory":str(out),"roles":len(ROLES),"mode":"manual: no se invocaron agentes remotos"}

def export(root, out):
    catalog=read_catalog(root)
    out.parent.mkdir(parents=True,exist_ok=True)
    count=0
    with out.open("x", encoding="utf-8") as f:
        for item in catalog:
            body=(root/item["path"]).read_text(encoding="utf-8")
            for i, section in enumerate(re.split(r"\n(?=## )",body)):
                if section.strip():
                    f.write(json.dumps({"id":f"{item['id']}:{i}", "lesson_id":item["id"],
                                       "title":item["title"],"source":item["path"],
                                       "text":section.strip()},ensure_ascii=False)+"\n")
                    count+=1
    return {"chunks":count,"path":str(out),"note":"Fragmentos textuales; vectorización no implementada."}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root", type=Path, default=Path.cwd())
    sub=p.add_subparsers(dest="command",required=True)
    sub.add_parser("curriculum")
    s=sub.add_parser("search"); s.add_argument("query")
    s=sub.add_parser("assess"); s.add_argument("file",type=Path)
    s=sub.add_parser("report"); s.add_argument("file",type=Path)
    s=sub.add_parser("plan"); s.add_argument("--hours",type=float,required=True)
    s=sub.add_parser("workflow"); s.add_argument("question"); s.add_argument("--out",type=Path,required=True)
    s=sub.add_parser("export"); s.add_argument("--out",type=Path,required=True)
    papers.register(sub)
    a=p.parse_args()
    try:
        if a.command=="curriculum":
            c=read_catalog(a.root); output={"blocks":len(set(x["block"] for x in c)), "lessons":len(c),"hours":sum(x["hours"] for x in c),"catalog":c}
        elif a.command=="search": output=search(a.root,a.query)
        elif a.command=="assess": output=assess(json.loads(a.file.read_text(encoding="utf-8")))
        elif a.command=="report": output=report(a.file)
        elif a.command=="plan": output=plan(a.root,a.hours)
        elif a.command=="workflow": output=workflow(a.root,a.question,a.out)
        elif a.command=="export": output=export(a.root,a.out)
        else: output=papers.dispatch(a)
    except (ValueError, KeyError, TypeError, OSError) as e:
        p.exit(2,f"Error: {e}\n")
    print(json.dumps(output,ensure_ascii=False,indent=2))

if __name__=="__main__":
    main()
