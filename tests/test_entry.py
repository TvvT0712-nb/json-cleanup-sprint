"""End-to-end tests for the generated json-cleanup entry program.

Each test runs main.py with ENTRY_OUT pointing at a temporary file,
then executes the generated entry with Node, feeding it a JSON array
on stdin and parsing the JSON array it writes to stdout.
"""

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent


class EntryProgramTest(unittest.TestCase):
    """Behaviour of the Node.js program that main.py generates."""

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.entry_path = Path(cls.tmp.name) / "entry.txt"
        env = dict(os.environ, ENTRY_OUT=str(cls.entry_path))
        subprocess.run(
            [sys.executable, str(REPO_ROOT / "main.py")],
            check=True,
            env=env,
            capture_output=True,
            text=True,
        )

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def run_entry(self, payload):
        """Run the entry with payload on stdin; return parsed stdout."""
        result = subprocess.run(
            ["node", str(self.entry_path)],
            input=payload,
            capture_output=True,
            text=True,
            check=True,
        )
        return json.loads(result.stdout)

    def test_first_record_per_id_wins(self):
        records = [
            {"id": 1, "v": "first"},
            {"id": 2, "v": "keep"},
            {"id": 1, "v": "duplicate"},
            {"id": 2, "v": "also duplicate"},
        ]
        self.assertEqual(
            self.run_entry(json.dumps(records)),
            [{"id": 1, "v": "first"}, {"id": 2, "v": "keep"}],
        )

    def test_survivors_sorted_by_numeric_id(self):
        records = [{"id": 10}, {"id": 2}, {"id": 30}, {"id": 4}]
        self.assertEqual(
            self.run_entry(json.dumps(records)),
            [{"id": 2}, {"id": 4}, {"id": 10}, {"id": 30}],
        )

    def test_empty_array(self):
        self.assertEqual(self.run_entry("[]"), [])

    def test_empty_stdin_is_empty_array(self):
        self.assertEqual(self.run_entry(""), [])

    def test_entry_is_723_characters(self):
        entry = self.entry_path.read_text(encoding="utf-8")
        self.assertEqual(len(entry), 723)


if __name__ == "__main__":
    unittest.main()
