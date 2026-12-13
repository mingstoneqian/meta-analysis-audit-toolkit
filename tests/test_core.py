from meta_audit.core import prisma_audit,effect_audit,heterogeneity,table_validation,prisma2020_mapping,forest_audit,import_audit
from meta_audit.cli import main
def test_prisma(): assert prisma_audit({"identified":1000,"duplicates_removed":200,"automation_ineligible":50,"screened":750,"excluded_title_abstract":700,"full_text_assessed":50,"full_text_excluded":40,"included":10})["passed"]
def test_prisma_fail(): assert not prisma_audit({"identified":10,"screened":9})["passed"]
def test_effect():
    r=effect_audit([{"study":"A","estimate":-0.47,"ci_low":-0.83,"ci_high":-0.10}])[0]; assert r["passed"] and 0.18<r["se_from_ci"]<0.19
def test_heterogeneity():
    r=heterogeneity([{"estimate":0,"se":0.1},{"estimate":1,"se":0.1}]); assert r["k"]==2 and r["I2_percent"]>90
def test_tables():
    assert table_validation([{"rob":"some concerns","grade":"very low","n_intervention":10,"n_control":9}])["passed"]
    assert not table_validation([{"rob":"bad","grade":"tiny"}])["passed"]

def test_ratio_log_scale():
    r=effect_audit([{"study":"A","measure":"OR","estimate":0.75,"ci_low":0.55,"ci_high":1.02}])[0]
    assert r["scale"]=="log" and r["passed"] and r["se_log_from_ci"]>0
def test_prisma2020(): assert prisma2020_mapping({"identified":100,"screened":90,"included":5})["missing_fields"]
def test_forest_weights(): assert forest_audit([{"study":"A","estimate":0,"ci_low":-1,"ci_high":1,"weight_percent":100}])["passed"]
def test_import_template(): assert not import_audit([{"study":"A"}],"covidence")["passed"]
def test_cli_exit_code(tmp_path):
    p=tmp_path/"p.json"; p.write_text('{"identified":10,"screened":9}')
    assert main(["prisma",str(p)])==1
    assert main(["prisma",str(p),"--no-fail"])==0
