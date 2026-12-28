"""The --film page option (#20). Standard library only; no Chrome: every case
fails fast before any capture, or only reads --help."""
import importlib.util
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

os.environ["CINECODE_VIEWER_WAIT"] = "0"
os.environ["CINECODE_NO_OPEN"] = "1"

ROOT = Path(__file__).resolve().parents[1]
MAKE = ROOT / "scripts" / "make.py"


def project(tmp):
    """A throwaway kit folder: make.py copied in, so PROJECT is the temp dir."""
    scripts = Path(tmp) / "scripts"
    scripts.mkdir()
    shutil.copy2(MAKE, scripts / "make.py")
    return Path(tmp)


def run_make(*args, cwd):
    return subprocess.run([sys.executable, "scripts/make.py", *args], cwd=cwd,
                          capture_output=True, text=True, timeout=60)


class FilmOption(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="cinecode-film-")
        self.addCleanup(self.tmp.cleanup)
        self.root = project(self.tmp.name)

    def test_help_names_film_on_both_parsers(self):
        for args in (["--help"], ["check", "--help"]):
            with self.subTest(args=args):
                result = run_make(*args, cwd=self.root)
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                self.assertIn("--film", result.stdout)

    def test_stills_fails_fast_without_the_page(self):
        # Before the fix, stills() had no existence check and crashed with a raw
        # capture.mjs stack trace; render() already printed FAILED. No Chrome is
        # reached: the guard runs before probe().
        result = run_make("stills", cwd=self.root)
        self.assertEqual(result.returncode, 2, result.stdout + result.stderr)
        self.assertIn("FAILED: no film.html in", result.stdout)

    def test_check_fails_fast_without_the_page(self):
        (self.root / "renders").mkdir()
        (self.root / "renders" / "draft-v1.mp4").write_bytes(b"")
        result = run_make("check", "renders/draft-v1.mp4", cwd=self.root)
        self.assertEqual(result.returncode, 2, result.stdout + result.stderr)
        self.assertIn("FAILED: no film.html in", result.stdout)

    def test_check_names_the_film_flag_gives(self):
        (self.root / "renders").mkdir()
        (self.root / "renders" / "draft-v1.mp4").write_bytes(b"")
        result = run_make("check", "renders/draft-v1.mp4", "--film", "engine/film.html", cwd=self.root)
        self.assertEqual(result.returncode, 2, result.stdout + result.stderr)
        self.assertIn("FAILED: no engine/film.html in", result.stdout)

    def test_music_check_reads_the_page_it_is_given(self):
        # The check's SOUND/MUSIC lines take the film path as an argument: with
        # the page elsewhere they must read that page, not a missing film.html.
        engine = self.root / "engine"
        engine.mkdir()
        page = engine / "film.html"
        page.write_text("function score() { return [60, 64, 67]; }\n", encoding="utf-8")
        spec = importlib.util.spec_from_file_location("make_under_test", self.root / "scripts" / "make.py")
        make = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(make)
        state = "**Music:** none (user)\n"
        self.assertIn("MUSIC NOT CHOSEN", make.music_choice_line(page, None, state))
        self.assertEqual("", make.music_choice_line(self.root / "film.html", None, state))


if __name__ == "__main__":
    unittest.main()
