import tempfile
import unittest
from pathlib import Path
from scripts.validate_agent_contract import validate

class KhidmaProductContractTests(unittest.TestCase):
    def test_missing_documents_are_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            issues = validate(Path(tmp))
            self.assertTrue(any("README.md" in issue for issue in issues))
            self.assertTrue(any("OPERATING_PLAYBOOK.md" in issue for issue in issues))

if __name__ == "__main__":
    unittest.main()
