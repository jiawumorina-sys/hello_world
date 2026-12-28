import subprocess
import sys
import unittest
from pathlib import Path


class HelloScriptTests(unittest.TestCase):
    def test_prints_greeting(self):
        script = Path(__file__).resolve().parents[1] / "src" / "hello.py"
        result = subprocess.run(
            [sys.executable, str(script)], capture_output=True, text=True, check=True
        )

        self.assertEqual(result.stdout, "Hello, world!\n")
        self.assertEqual(result.stderr, "")
