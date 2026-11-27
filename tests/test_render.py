"""Smoke tests for the Boox Poke 3 dashboard renderer.

Run from the boox-dashboard folder:  python -m unittest discover -s tests -v
"""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
POKE3_SIZE = (1072, 1448)
SAMPLE_NOW = "2026-11-06T10:30"
WHITE_LEVEL = 255


def render_sample(out_path, extra_env=None):
    import os

    env = {**os.environ, **(extra_env or {})}
    env.pop("DATA_URL", None)
    return subprocess.run(
        [sys.executable, str(ROOT / "render.py"), "--sample", str(ROOT / "sample.json"),
         "--now", SAMPLE_NOW, "--out", str(out_path)],
        cwd=ROOT, env=env, capture_output=True, text=True, check=False,
    )


class RenderSmokeTest(unittest.TestCase):
    def test_default_output_matches_poke3_screen(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "dashboard.png"
            result = render_sample(out)
            self.assertEqual(result.returncode, 0, result.stderr)
            with Image.open(out) as img:
                self.assertEqual(img.size, POKE3_SIZE)
                self.assertEqual(img.mode, "L")

    def test_output_is_not_blank(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "dashboard.png"
            self.assertEqual(render_sample(out).returncode, 0)
            with Image.open(out) as img:
                lowest, _ = img.getextrema()
                self.assertLess(lowest, WHITE_LEVEL)

    def test_size_override_is_respected(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "dashboard.png"
            result = render_sample(out, {"DASH_PW": "800", "DASH_PH": "1100"})
            self.assertEqual(result.returncode, 0, result.stderr)
            with Image.open(out) as img:
                self.assertEqual(img.size, (800, 1100))


class PageSmokeTest(unittest.TestCase):
    def test_page_points_to_relative_image(self):
        html = (ROOT / "page" / "index.html").read_text(encoding="utf-8")
        self.assertIn('IMAGE_URL = "dashboard.png"', html)
        self.assertIn("noindex", html)

    def test_workflow_publishes_page_next_to_image(self):
        workflow = (ROOT / ".github" / "workflows" / "update.yml").read_text(encoding="utf-8")
        self.assertIn("page/index.html", workflow)
        self.assertIn("dashboard.png", workflow)


if __name__ == "__main__":
    unittest.main()
