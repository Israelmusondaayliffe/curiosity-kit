"""Distinguish a new watch from an unchanged replay."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SKILL = Path(__file__).resolve().parents[2] / "skills" / "last30days"


class WatchStatus(unittest.TestCase):
    def test_create_then_unchanged(self):
        example = json.loads((SKILL / "assets" / "watch-state.example.json").read_text())
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            scope = root / "scope.json"
            scope.write_text(json.dumps(example["topics"]["example"]["scope"]))
            args = [sys.executable, str(SKILL / "scripts" / "research_store.py"), "watch",
                    "add", "example", "--scope", str(scope), "--root", str(root)]
            for expected in ("created", "unchanged"):
                result = subprocess.run(args, text=True, capture_output=True, check=True)
                self.assertEqual(json.loads(result.stdout)["status"], expected)


if __name__ == "__main__":
    unittest.main()
