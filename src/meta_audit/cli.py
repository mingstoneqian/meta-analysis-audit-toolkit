import argparse, json, sys
from pathlib import Path
from .core import prisma_audit,effect_audit,heterogeneity,table_validation,read_csv,read_json,markdown_report

def main(argv=None):
    p=argparse.ArgumentParser(prog="meta-audit",description="Audit systematic-review and meta-analysis numbers")
    sub=p.add_subparsers(dest="cmd",required=True)
    for name in ("prisma","effects","heterogeneity","tables","report"):
        s=sub.add_parser(name); s.add_argument("input"); s.add_argument("--out"); s.add_argument("--format",choices=["json","markdown"],default="json")
    a=p.parse_args(argv)
    if a.cmd=="prisma": result=prisma_audit(read_json(a.input))
    elif a.cmd=="effects": result=effect_audit(read_csv(a.input))
    elif a.cmd=="heterogeneity": result=heterogeneity(read_csv(a.input))
    elif a.cmd=="tables": result=table_validation(read_csv(a.input))
    else:
        cfg=read_json(a.input); sections={}
        if cfg.get("prisma"): sections["PRISMA reconciliation"]=prisma_audit(cfg["prisma"])
        if cfg.get("effects_csv"): sections["Effect-size checks"]=effect_audit(read_csv(cfg["effects_csv"]))
        if cfg.get("effects_csv"): sections["Heterogeneity"]=heterogeneity(read_csv(cfg["effects_csv"]))
        if cfg.get("tables_csv"): sections["RoB/GRADE validation"]=table_validation(read_csv(cfg["tables_csv"]))
        result=sections
    text=markdown_report("Meta-analysis audit report",result if isinstance(result,dict) else {"Results":result}) if a.format=="markdown" else json.dumps(result,indent=2)
    if a.out: Path(a.out).write_text(text+"\n")
    else: print(text)
    return 0
if __name__=="__main__": sys.exit(main())
