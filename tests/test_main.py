import json, subprocess, sys, tempfile, unittest
from pathlib import Path
from main import analyze, parse_json

class ProjectTests(unittest.TestCase):
    def test_result_01(self):
        self.assertEqual(analyze({'samples': [1, -2, 0], 'target_peak': 10}), [5, -10, 0])

    def test_result_02(self):
        self.assertEqual(analyze({'samples': [], 'target_peak': 1}), [])

    def test_result_03(self):
        self.assertEqual(analyze({'samples': [0, 0], 'target_peak': 10}), [0, 0])

    def test_result_04(self):
        self.assertEqual(analyze({'samples': [-32768, 32767], 'target_peak': 32767}), [-32767, 32766])

    def test_result_05(self):
        self.assertEqual(analyze({'samples': [1, -1, 2], 'target_peak': 1}), [1, -1, 1])

    def test_result_06(self):
        self.assertEqual(analyze({'samples': [5], 'target_peak': 0}), [0])

    def test_invalid_01(self):
        with self.assertRaises(ValueError): analyze({'samples': [32768], 'target_peak': 1})

    def test_invalid_02(self):
        with self.assertRaises(ValueError): analyze({'samples': [True], 'target_peak': 1})

    def test_invalid_03(self):
        with self.assertRaises(ValueError): analyze({'samples': [], 'target_peak': 32768})

    def test_invalid_04(self):
        with self.assertRaises(ValueError): analyze({'samples': None, 'target_peak': 1})

    def test_cli_demo(self):
        run=subprocess.run([sys.executable,'main.py','examples/input.json'],capture_output=True,text=True,check=True)
        self.assertEqual(json.loads(run.stdout),json.loads(Path('examples/output.json').read_text()))

    def test_cli_invalid_json(self):
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/'bad.json'; path.write_text('{')
            run=subprocess.run([sys.executable,'main.py',str(path)],capture_output=True,text=True)
            self.assertEqual(run.returncode,2)

    def test_duplicate_json_key(self):
        with self.assertRaises(ValueError): parse_json('{"a":1,"a":2}')
