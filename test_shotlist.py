import json
import unittest
from pathlib import Path
from shotlist import compile_brief


class EvidenceTests(unittest.TestCase):
    def setUp(self):
        self.pack = json.loads((Path(__file__).parent / "examples/aeropress-go.json").read_text(encoding="utf-8"))

    def row(self):
        return compile_brief(self.pack)["questions"][0]

    def test_two_distinct_sources(self):
        self.assertEqual(len(self.row()["evidence"]), 2)
        self.assertTrue(self.row()["shot"])

    def test_no_shot_with_only_one_source(self):
        self.pack["evidence"].pop()
        self.assertIsNone(self.row()["shot"])

    def test_same_reddit_thread_cannot_count_twice(self):
        a, b = self.pack["evidence"]
        b["url"] = "https://old.reddit.com/r/AeroPress/comments/hzubc1/comment/a/?utm_source=test"
        self.assertIsNone(self.row()["shot"])

    def test_different_model_does_not_count(self):
        self.pack["evidence"][1]["product_id"] = "aeropress-go-plus"
        self.assertIsNone(self.row()["shot"])

    def test_same_speaker_does_not_count_twice(self):
        a, b = self.pack["evidence"]
        b["speaker_key"] = a["speaker_key"]
        self.assertIsNone(self.row()["shot"])

    def test_repeated_quote_does_not_count_twice(self):
        a, b = self.pack["evidence"]
        b["excerpt"] = a["excerpt"].upper()
        self.assertIsNone(self.row()["shot"])

    def test_requires_https_source(self):
        self.pack["evidence"][1]["url"] = "javascript:bad"
        with self.assertRaises(ValueError):
            self.row()


if __name__ == "__main__":
    unittest.main()
