from meta_audit.core import prisma_audit,effect_audit,heterogeneity,table_validation
def test_prisma(): assert prisma_audit({"identified":1000,"duplicates_removed":200,"automation_ineligible":50,"screened":750,"excluded_title_abstract":700,"full_text_assessed":50,"full_text_excluded":40,"included":10})["passed"]
def test_prisma_fail(): assert not prisma_audit({"identified":10,"screened":9})["passed"]
def test_effect():
    r=effect_audit([{"study":"A","estimate":-0.47,"ci_low":-0.83,"ci_high":-0.10}])[0]; assert r["passed"] and 0.18<r["se_from_ci"]<0.19
def test_heterogeneity():
    r=heterogeneity([{"estimate":0,"se":0.1},{"estimate":1,"se":0.1}]); assert r["k"]==2 and r["I2_percent"]>90
def test_tables():
    assert table_validation([{"rob":"some concerns","grade":"very low","n_intervention":10,"n_control":9}])["passed"]
    assert not table_validation([{"rob":"bad","grade":"tiny"}])["passed"]
