# Created and owned by Shoukhin.
import unittest,json,copy,tempfile
from pathlib import Path
from core import run
E=json.loads(Path(__file__).with_name("example.json").read_text())
class Tests(unittest.TestCase):
    def test_eligible(self):
        self.assertEqual(run(E)["eligible"][0]["id"],"demo-a")
    def test_stale(self):
        self.assertIn("stale",run(E)["rejected"][0]["reasons"])
    def test_denied(self):
        d=copy.deepcopy(E);d["entries"][0]["authorized"]=False;self.assertEqual(run(d)["eligible"],[])
    def test_conflict(self):
        d=copy.deepcopy(E);d["entries"].append(dict(d["entries"][0],id="other",authorized=False));self.assertEqual(run(d)["eligible"],[])
    def test_dedup(self):
        d=copy.deepcopy(E);d["entries"].append(dict(d["entries"][0],id="other",origin="https://alpha.example.test:443/"));self.assertEqual(len(run(d)["eligible"]),1)
    def test_newer(self):
        d=copy.deepcopy(E);d["entries"].append(dict(d["entries"][0],id="other",verified_at=96,authorized=False));self.assertEqual(run(d)["eligible"],[])
    def test_invalid_url(self):
        d=copy.deepcopy(E);d["entries"][0]["origin"]="http://alpha.example.test";self.assertRaises(ValueError,run,d)
    def test_capacity(self):
        self.assertEqual(run(dict(E,min_mbps=3000))["eligible"],[])
