import argparse, csv, io, json, sys
from pathlib import Path
from .core import *
from .core import read_csv,read_json,markdown_report
def main(argv=None):
    p=argparse.ArgumentParser(prog="meta-audit",description="Audit systematic-review and meta-analysis numbers")
    sub=p.add_subparsers(dest="cmd",required=True)
    for name in ("prisma","prisma2020","effects","heterogeneity","tables","forest","import-check","report"):
        s=sub.add_parser(name); s.add_argument("input"); s.add_argument("--out"); s.add_argument("--format",choices=["json","markdown"],default="json"); s.add_argument("--no-fail",action="store_true",help="Exit 0 even if checks fail")
        if name=="import-check": s.add_argument("--template",choices=["covidence","revman","effects"],default="effects")
    t=sub.add_parser("template"); t.add_argument("kind",choices=["covidence","revman","effects"]); t.add_argument("--out")
    a=p.parse_args(argv)
    if a.cmd=="template":
        buf=io.StringIO(); w=csv.writer(buf); w.writerow(TEMPLATES[a.kind]); text=buf.getvalue().strip()
        if a.out: Path(a.out).write_text(text+"\n")
        else: print(text)
        return 0
    if a.cmd=="prisma": result=prisma_audit(read_json(a.input))
    elif a.cmd=="prisma2020": result=prisma2020_mapping(read_json(a.input))
    elif a.cmd=="effects": result=effect_audit(read_csv(a.input))
    elif a.cmd=="heterogeneity": result=heterogeneity(read_csv(a.input))
    elif a.cmd=="tables": result=table_validation(read_csv(a.input))
    elif a.cmd=="forest": result=forest_audit(read_csv(a.input))
    elif a.cmd=="import-check": result=import_audit(read_csv(a.input),a.template)
    else:
        cfg=read_json(a.input); sections={}
        if cfg.get("prisma"): sections["PRISMA 2020 mapping"]=prisma2020_mapping(cfg["prisma"])
        if cfg.get("effects_csv"):
            rows=read_csv(cfg["effects_csv"]); sections["Effect-size checks"]=effect_audit(rows); sections["Heterogeneity"]=heterogeneity(rows); sections["Forest-plot data"]=forest_audit(rows); sections["RoB/GRADE validation"]=table_validation(rows)
        if cfg.get("tables_csv"): sections["RoB/GRADE validation"]=table_validation(read_csv(cfg["tables_csv"]))
        result=sections
    text=markdown_report("Meta-analysis audit report",result if isinstance(result,dict) else {"Results":result}) if a.format=="markdown" else json.dumps(result,indent=2)
    if a.out: Path(a.out).write_text(text+"\n")
    else: print(text)
    return 0 if a.no_fail or result_passed(result) else 1
if __name__=="__main__": sys.exit(main())
