"""Check local image references, reproducible headers, and feed formatting."""
from pathlib import Path
import re
import unittest
import xml.etree.ElementTree as ET

from build_header import THEMES, render
from update_contributions import END, START, format_feed, replace_feed

ROOT = Path(__file__).resolve().parents[1]


class ProfileChecks(unittest.TestCase):
    def test_images(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        for path in re.findall(r'(?:src|srcset)="(assets/[^"]+)"', readme):
            with self.subTest(path=path):
                self.assertTrue((ROOT / path).is_file())
                if path.endswith(".svg"):
                    ET.parse(ROOT / path)
        for theme, palette in THEMES.items():
            self.assertEqual((ROOT / f"assets/header-{theme}.svg").read_text(), render(palette))
            self.assertEqual((ROOT / f"assets/header-{theme}-still.svg").read_text(),
                             render(palette, animate=False))

    def test_feed(self):
        item = {
            "html_url": "https://github.com/scrapy/scrapy/pull/8520",
            "pull_request": {"merged_at": "2026-11-27T13:24:28Z"},
            "user": {"login": "ethancyyiu"},
            "title": "A [link] & <tag> @mention",
        }
        payload = {"incomplete_results": False, "items": [item, item]}
        feed = format_feed(payload, "ethancyyiu")
        self.assertEqual(format_feed(payload, "ethancyyiu", {item["html_url"]}), "")
        self.assertEqual(feed.count("scrapy/scrapy#8520"), 1)
        self.assertIn("A [link] &amp; &lt;tag&gt; &#64;mention", feed)
        readme = f"Intro\n{START}\nold\n{END}\nFooter\n"
        updated = replace_feed(readme, feed)
        self.assertEqual(updated, replace_feed(updated, feed))
        self.assertTrue(updated.startswith("Intro\n"))
        self.assertTrue(updated.endswith("\nFooter\n"))
        with self.assertRaises(ValueError):
            replace_feed(readme + START, feed)
        with self.assertRaises(ValueError):
            format_feed({**payload, "incomplete_results": True}, "ethancyyiu")


if __name__ == "__main__":
    unittest.main()
