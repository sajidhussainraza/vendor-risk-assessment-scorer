import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'src'))
import importlib.util
_spec=importlib.util.spec_from_file_location('core', Path(__file__).resolve().parents[1]/'src'/'vendor_risk_assessment_scorer'/'core.py')
core=importlib.util.module_from_spec(_spec); _spec.loader.exec_module(core)
sys.modules['core']=core
from core import analyze, score_vendor
import unittest
class T(unittest.TestCase):
    def test_perfect_vendor(self):
        r=score_vendor({"vendor":"a","data_sensitivity":"low","domains":{"x":100}}); self.assertEqual(r["risk_score"],0); self.assertEqual(r["tier"],"low")
    def test_terrible_vendor(self):
        r=score_vendor({"vendor":"a","data_sensitivity":"critical","domains":{"x":0}}); self.assertEqual(r["risk_score"],100); self.assertEqual(r["tier"],"critical")
    def test_sensitivity_matters(self):
        base={"vendor":"a","domains":{"x":50}}
        self.assertGreater(score_vendor({**base,"data_sensitivity":"critical"})["risk_score"],score_vendor({**base,"data_sensitivity":"low"})["risk_score"])
    def test_weak_domains(self):
        r=score_vendor({"vendor":"a","domains":{"encryption":40,"access":90}}); self.assertEqual(r["weak_domains"],["encryption"])
    def test_cadence(self):
        self.assertEqual(score_vendor({"vendor":"a","domains":{"x":10}})["review_cadence"],"quarterly")
        self.assertEqual(score_vendor({"vendor":"a","domains":{"x":95}})["review_cadence"],"annual")
    def test_bad_domain_value(self):
        with self.assertRaises(ValueError): score_vendor({"vendor":"a","domains":{"x":150}})
    def test_missing_domains(self):
        with self.assertRaises(ValueError): score_vendor({"vendor":"a"})
    def test_sorted(self):
        r=analyze([{"vendor":"good","domains":{"x":95}},{"vendor":"bad","domains":{"x":10}}]); self.assertEqual(r["vendors"][0]["vendor"],"bad")
    def test_remediation_list(self):
        r=analyze([{"vendor":"bad","domains":{"x":10}}]); self.assertEqual(r["needs_remediation_plan"],["bad"])

if __name__=='__main__': unittest.main()
