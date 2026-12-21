"""Only synthetic documents in temporary directories. No client configuration needed."""
import hashlib
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / 'skills/reader-zero/scripts/reader_view.py'


class ReaderViewTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / 'Sample App'
        self.root.mkdir()

    def run_view(self, *args, status=0):
        result = subprocess.run([sys.executable, '-IB', SCRIPT, *args], cwd=self.root,
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, status, result.stderr)
        self.assertNotIn('Traceback', result.stderr)
        return result

    def write(self, name, data='示例'):
        path = self.root / name
        path.parent.mkdir(exist_ok=True, parents=True)
        path.write_text(data, encoding='utf-8')
        return path

    def test_github_landing_page_and_explicit_path(self):
        self.write('docs/README.md', '手册')
        self.write('examples/README.md', '示例')
        self.assertEqual(self.run_view('.', '--github', '--full').stdout, '手册')
        self.write('Readme.md', '项目')
        self.assertEqual(self.run_view('.', '--github', '--full').stdout, '项目')
        self.write('.github/README.md', '首页')
        self.assertEqual(self.run_view('.', '--github', '--full').stdout, '首页')
        self.assertEqual(Path(self.run_view('.').stdout.strip()).name, 'Readme.md')
        self.assertEqual(self.run_view('docs/README.md', '--github', '--full').stdout, '手册')

    def test_no_silent_choice_or_creation(self):
        self.write('examples/README.md')
        self.run_view('.', status=2)
        self.assertFalse((self.root / 'README.md').exists())
        self.write('README.md', '第一份')
        self.write('README.rst', '第二份')
        result = self.run_view('.', '--full', status=2)
        self.assertEqual(result.stdout, '')
        self.assertIn('README.md', result.stderr)
        self.assertIn('README.rst', result.stderr)

    def test_reader_sees_only_requested_lines(self):
        data = '# 工具\n\n开头\n## 做法\n答案'
        path = self.write('README.zh-CN.md', data)
        result = self.run_view(path, '--lines', '3')
        self.assertEqual(result.stdout, '# 工具\n\n开头\n')
        self.assertIn(hashlib.sha256(path.read_bytes()).hexdigest(), result.stderr)
        self.assertEqual(self.run_view(path, '--full').stdout, data)
        self.assertEqual(path.read_text(encoding='utf-8'), data)
        self.run_view(path, '--lines', '0', status=2)
        self.run_view(path, '--full', '--lines', '2', status=2)

    def test_full_document_must_match_the_opening_sample(self):
        path = self.write('README.md', '同一段开头\n稿件一')
        first = self.run_view(path, '--lines', '1')
        digest = first.stderr.split()[0]
        self.assertEqual(self.run_view(path, '--full', '--expect-sha256', digest).stdout,
                         '同一段开头\n稿件一')
        path.write_text('同一段开头\n稿件二', encoding='utf-8')
        for mode in (['--full'], ['--lines', '1']):
            changed = self.run_view(path, *mode, '--expect-sha256', digest, status=2)
            self.assertEqual(changed.stdout, '')
            self.assertIn('版本', changed.stderr)
            self.assertNotIn('稿件二', changed.stderr)

    def test_expected_digest_cannot_be_ignored_or_abbreviated(self):
        path = self.write('README.md')
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        for args in [['--expect-sha256', digest], ['--full', '--expect-sha256', digest[:8]],
                     ['--lines', '1', '--expect-sha256', 'z' * 64]]:
            with self.subTest(args=args):
                result = self.run_view(path, *args, status=2)
                self.assertEqual(result.stdout, '')

    def test_no_automatic_read_through_symlinks(self):
        outside = self.root.parent / 'README.md'
        outside.write_text('外部文档', encoding='utf-8')
        (self.root / 'README.md').symlink_to(outside)
        (self.root / '.github').symlink_to(self.root.parent, target_is_directory=True)
        for flags in ([], ['--github']):
            result = self.run_view('.', '--full', *flags, status=2)
            self.assertEqual(result.stdout, '')
            self.assertNotIn('外部文档', result.stderr)


if __name__ == '__main__':
    unittest.main()
