import json
from pathlib import Path
import unittest

import bridges as model


class TestAnalysis(unittest.TestCase):
    def setUp(self):
        self.sample = json.loads(Path(__file__).with_name('example.json').read_text(encoding="utf-8"))

    def test_example(self):
        self.assertEqual(model.analyze(self.sample), json.loads(Path(__file__).with_name("result.json").read_text()))

    def test_isolation(self):
        r = model.analyze(self.sample)
        self.assertEqual(r["A"]["detour_min"],7)
        self.assertEqual(r["E"]["status"],"isolated")

    def test_identity(self):
        self.sample["closed"] = []
        self.assertTrue(all(x["detour_min"]==0 for x in model.analyze(self.sample).values()))


if __name__ == "__main__":
    unittest.main()
