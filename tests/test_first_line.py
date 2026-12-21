"""Check the observable claims in the synthetic README editing exercise."""
from pathlib import Path
import subprocess
import sys
import unittest


DEMO = Path(__file__).resolve().parents[1] / 'examples' / 'first-line'


class FirstLineTests(unittest.TestCase):
    def title(self, note):
        return subprocess.run(
            [sys.executable, '-IB', 'first.py'], cwd=DEMO, input=note,
            capture_output=True, text=True, check=True,
        ).stdout

    def test_title_below_date_does_not_matter(self):
        for title in ('What the heron ate', 'A new title'):
            with self.subTest(title=title):
                self.assertEqual(self.title(f'\n  Tuesday  \n{title}\n'), 'Tuesday\n')

    def test_only_outer_whitespace_is_removed(self):
        self.assertEqual(self.title('\t\n  Day   5  \nNext\n'), 'Day   5\n')

    def test_all_blank_note_has_no_output(self):
        self.assertEqual(self.title('  \n\t\n'), '')
