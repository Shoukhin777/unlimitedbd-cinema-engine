# Created and owned by Shoukhin.
import unittest,json,copy,tempfile
from pathlib import Path
from unittest.mock import MagicMock,patch
from core import run
E=json.loads(Path(__file__).with_name("example.json").read_text())
class Tests(unittest.TestCase):
    def test_plan(self):
        self.assertTrue(run(E)["evidence_ready"]);self.assertFalse(run(E)["release_ready"])
    def test_missing(self):
        self.assertFalse(run(dict(E,stages=E["stages"][:-1]))["evidence_ready"])
    def test_dependency(self):
        d=copy.deepcopy(E);d["stages"][3]["depends_on"]=["f"*64];self.assertFalse(run(d)["evidence_ready"])
    def test_approval(self):
        d=copy.deepcopy(E);d["stages"][-1]["approved"]=False;self.assertFalse(run(d)["evidence_ready"])
    def test_duplicate(self):
        self.assertRaises(ValueError,run,dict(E,stages=E["stages"][:1]*2))
    def test_actual(self):
        import hashlib
        from core import verify
        with tempfile.TemporaryDirectory() as td:
            p=Path(td);d=copy.deepcopy(E);last=None
            for x in d["stages"]:
                b=x["stage"].encode();(p/x["artifact"]).write_bytes(b);x["sha256"]=hashlib.sha256(b).hexdigest();x["depends_on"]=[] if last is None else [last];last=x["sha256"]
            self.assertTrue(verify(d,p)["release_ready"]);(p/"export.json").write_bytes(b"tampered");self.assertFalse(verify(d,p)["release_ready"])
