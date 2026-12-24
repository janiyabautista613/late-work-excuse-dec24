import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = (
    "Sorry I'm late — I badged into the wrong building, "
    "crushed their standup, and somehow left with two action items."
)


class ExcuseTests(unittest.TestCase):
    def run_entry(self, output_dir: Path) -> str:
        env = dict(os.environ, MAKEFUN_OUTPUT_DIR=str(output_dir))
        subprocess.run(
            [sys.executable, "-P", "-s", str(ROOT / "main.py")],
            check=True,
            env=env,
            cwd=ROOT,
        )
        return (output_dir / "entry.txt").read_text(encoding="utf-8")

    def test_exactly_one_nonempty_line_within_gate(self):
        with tempfile.TemporaryDirectory() as tmp:
            text = self.run_entry(Path(tmp))
        lines = text.splitlines()
        self.assertEqual(len(lines), 1)
        self.assertTrue(lines[0].strip())
        self.assertGreaterEqual(len(text), 1)
        self.assertLessEqual(len(text), 140)
        self.assertEqual(lines[0], EXPECTED)

    def test_deterministic_across_runs(self):
        with tempfile.TemporaryDirectory() as tmp:
            first = self.run_entry(Path(tmp) / "first")
            second = self.run_entry(Path(tmp) / "second")
        self.assertEqual(first, second)


if __name__ == "__main__":
    unittest.main()
