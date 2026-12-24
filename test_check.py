import unittest
from pathlib import Path
from check import check

class Check(unittest.TestCase):
    def test_srt(self):
        r = check(Path(__file__).with_name("example.srt").read_text(), "THE first")
        self.assertEqual(r["fast"], [2])
        self.assertEqual(r["hits"], [dict(first=1,last=2,start_ms=1000,end_ms=4000)])

    def test_vtt(self):
        s = "WEBVTT\n\nclip\n01:00.000 --> 01:02.000 align:start\n<i>Привет</i>, мир!"
        self.assertEqual(check(s, "привет мир")["hits"][0]["end_ms"], 62000)

    def test_bad(self):
        for s in ("", "broken", "00:03.000 --> 00:02.000\nOops"):
            with self.assertRaises(ValueError):
                check(s)

if __name__ == "__main__":
    unittest.main()
