"""Herramientas locales de apoyo a investigación. No publican ni verifican hechos externos."""
from pathlib import Path
import csv
import hashlib
import json
import math
import shutil

FIELDS=("id","claim","source","locator","status","reviewer_note")
STATUSES={"pending","verified","refuted"}
CHECKS=("human_review","sources_checked","data_permissions","ethics_review_if_required",
        "ai_policy_checked","authorship_confirmed","reproducibility_checked","venue_policy_checked")

def paper_init(root, out, title):
    """Prepare una carpeta nueva; nunca sobreescriba un expediente."""
    if not title.strip():
        raise ValueError("Título vacío")
    out.mkdir(parents=True,exist_ok=False)
    for source, dest in [("PROTOCOL.md","protocol.md"),("MANUSCRIPT.md","manuscript.md"),
                         ("AI-DISCLOSURE.md","ai-disclosure.md"),("LITERATURE.md","literature.md"),
                         ("DEFENSE.md","defense.md")]:
        shutil.copyfile(root/"templates"/source,out/dest)
    (out/"project.json").write_text(json.dumps({"title":title,"status":"draft",
        "warning":"Expediente local. No enviado. Sin DOI asignado."},ensure_ascii=False,indent=2),encoding="utf-8")
    with (out/"claims.csv").open("w",encoding="utf-8",newline="") as f:
        csv.writer(f).writerow(FIELDS)
    (out/"checklist.json").write_text(json.dumps({k:{"confirmed":False,"reference":""} for k in CHECKS},indent=2),encoding="utf-8")
    return {"path":str(out),"status":"draft","next":"Completar protocolo, evidencias y revisión humana."}

def paper_audit(path):
    """Audita completitud declarada; nunca afirma que el contenido de las fuentes sea verdadero."""
    with path.open(encoding="utf-8",newline="") as f:
        reader=csv.DictReader(f)
        if reader.fieldnames!=list(FIELDS):
            raise ValueError("Cabecera de afirmaciones inválida")
        rows=list(reader)
    issues=[]
    seen=set()
    for i,row in enumerate(rows,2):
        if not row["id"].strip() or row["id"] in seen:
            issues.append({"line":i,"issue":"ID ausente o duplicado"})
        seen.add(row["id"])
        if not row["claim"].strip():
            issues.append({"line":i,"issue":"Afirmación vacía"})
        if row["status"] not in STATUSES:
            issues.append({"line":i,"issue":"Estado inválido"})
        if row["status"]!="verified":
            issues.append({"line":i,"issue":f"Afirmación no verificada: {row['status']}"})
        if row["status"]=="verified" and any(not row[k].strip() for k in ("source","locator","reviewer_note")):
            issues.append({"line":i,"issue":"Falta fuente, localizador o nota de revisión"})
    if not rows:
        issues.append({"issue":"Sin afirmaciones registradas"})
    return {"claims":len(rows),"issues":issues,"complete_declared":bool(rows) and not issues,
            "warning":"No comprueba contenido remoto, verdad, autoría ni autenticidad de revisión."}

def paper_checklist(path):
    data=json.loads(path.read_text(encoding="utf-8"))
    pending=[]
    for k in CHECKS:
        v=data.get(k,{})
        if not isinstance(v,dict) or v.get("confirmed") is not True or not isinstance(v.get("reference"),str) or not v["reference"].strip():
            pending.append(k)
    return {"pending":pending,"complete_declared":not pending,
            "warning":"Lista declarativa local. No concede aprobación ética ni autoriza publicación."}

def paper_budget(input_tokens, output_tokens, input_rate, output_rate, other_cost):
    """Tarifas proporcionadas por el usuario por millón de tokens, moneda consistente."""
    values=(input_tokens,output_tokens,input_rate,output_rate,other_cost)
    if any(not math.isfinite(v) or v<0 for v in values):
        raise ValueError("Valores finitos no negativos requeridos")
    a=input_tokens*input_rate/1_000_000
    b=output_tokens*output_rate/1_000_000
    return {"input_cost":round(a,6),"output_cost":round(b,6),"other_cost":other_cost,
            "total":round(a+b+other_cost,6),"note":"Moneda según tarifas ingresadas. Estimación no cotización."}

def paper_metrics(citations):
    """H-index descriptivo a partir de datos suministrados, no recuperados de índices."""
    if any(isinstance(x,bool) or not isinstance(x,int) or x<0 for x in citations):
        raise ValueError("Citas deben ser enteros no negativos")
    ranks=sorted(citations,reverse=True)
    h=sum(1 for i,c in enumerate(ranks,1) if c>=i)
    return {"papers":len(ranks),"total_citations":sum(ranks),"h_index":h,
            "mean_citations":round(sum(ranks)/len(ranks),4) if ranks else None,
            "warning":"Indicadores descriptivos. No miden la calidad científica de una persona."}

def _inventory(folder):
    if not folder.is_dir(): raise ValueError("No es carpeta")
    records={}
    for p in sorted(folder.rglob("*")):
        if p.is_symlink():
            raise ValueError(f"No se aceptan enlaces simbólicos: {p}")
        if p.is_file() and p!=folder/"manifest.json":
            records[p.relative_to(folder).as_posix()]=hashlib.sha256(p.read_bytes()).hexdigest()
    return records

def paper_manifest(folder):
    records=_inventory(folder)
    path=folder/"manifest.json"
    if path.exists():
        raise FileExistsError("Ya existe manifest.json; conserva la versión anterior antes de regenerar.")
    with path.open("x",encoding="utf-8") as f:
        json.dump({"algorithm":"sha256","files":records},f,ensure_ascii=False,indent=2)
    return {"files":len(records),"manifest":str(path)}

def paper_verify(folder):
    path=folder/"manifest.json"
    if path.is_symlink(): raise ValueError("Manifest no puede ser un enlace simbólico")
    old=json.loads(path.read_text(encoding="utf-8"))
    if old.get("algorithm")!="sha256" or not isinstance(old.get("files"),dict):
        raise ValueError("Manifest inválido")
    actual=_inventory(folder);expected=old["files"]
    added=sorted(set(actual)-set(expected))
    removed=sorted(set(expected)-set(actual))
    changed=sorted(k for k in set(actual)&set(expected) if actual[k]!=expected[k])
    return {"verified":not(added or removed or changed),"added":added,"removed":removed,"changed":changed}

def register(sub):
    p=sub.add_parser("paper-init");p.add_argument("title");p.add_argument("--out",type=Path,required=True)
    p=sub.add_parser("paper-audit");p.add_argument("file",type=Path)
    p=sub.add_parser("paper-checklist");p.add_argument("file",type=Path)
    p=sub.add_parser("paper-budget")
    for k in ("input-tokens","output-tokens","input-rate","output-rate","other-cost"):
        p.add_argument("--"+k,type=float,required=True)
    p=sub.add_parser("paper-metrics");p.add_argument("citations",type=int,nargs="*")
    for name in ("paper-manifest","paper-verify"):
        p=sub.add_parser(name);p.add_argument("folder",type=Path)

def dispatch(a):
    if a.command=="paper-init": return paper_init(a.root,a.out,a.title)
    if a.command=="paper-audit": return paper_audit(a.file)
    if a.command=="paper-checklist": return paper_checklist(a.file)
    if a.command=="paper-budget": return paper_budget(a.input_tokens,a.output_tokens,a.input_rate,a.output_rate,a.other_cost)
    if a.command=="paper-metrics": return paper_metrics(a.citations)
    if a.command=="paper-manifest": return paper_manifest(a.folder)
    if a.command=="paper-verify": return paper_verify(a.folder)
    raise ValueError("Comando desconocido")
