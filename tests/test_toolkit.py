import tempfile
import unittest
from pathlib import Path

from admin_toolkit.disk_monitor import get_disk_report
from admin_toolkit.backup_manager import create_backup
from admin_toolkit.log_analyzer import analyze_log

class ToolkitTests(unittest.TestCase):
    def test_disk_report(self):
        report = get_disk_report(["/"], 80)
        self.assertEqual(len(report), 1)
        self.assertIn(report[0]["status"], {"OK", "WARNING"})
        self.assertGreaterEqual(report[0]["used_percent"], 0)

    def test_log_analyzer_counts(self):
        with tempfile.TemporaryDirectory() as folder:
            log = Path(folder) / "test.log"
            log.write_text("INFO started\nWARNING disk\nERROR failed\n", encoding="utf-8")
            result = analyze_log(log)
            self.assertEqual(result["total_lines"], 3)
            self.assertEqual(result["counts"]["INFO"], 1)
            self.assertEqual(result["counts"]["WARNING"], 1)
            self.assertEqual(result["counts"]["ERROR"], 1)

    def test_backup_created(self):
        with tempfile.TemporaryDirectory() as folder:
            base = Path(folder)
            source = base / "source"
            source.mkdir()
            (source / "hello.txt").write_text("hello", encoding="utf-8")
            archive = create_backup(source, base / "backups")
            self.assertTrue(archive.is_file())

if __name__ == "__main__":
    unittest.main()
