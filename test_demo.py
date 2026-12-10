import tempfile, unittest
from pathlib import Path
from demo import audit
class RegisterTests(unittest.TestCase):
 def test_valid_register(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/"r.csv"; p.write_text("claim,source_title,url,source_type,verification_status\\nclaim,title,https://example.org,primary,verified_primary\\n")
   self.assertTrue(audit(p)["ready"])
 def test_missing_field_fails(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/"r.csv"; p.write_text("claim,source_title\\nx,y\\n")
   with self.assertRaises(ValueError): audit(p)
if __name__ == "__main__": unittest.main()
