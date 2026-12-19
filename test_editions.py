"""Check the three readable editions without a Markdown toolchain."""
from pathlib import Path
import re
import unittest


class Editions(unittest.TestCase):
    def test_parallel_editions(self):
        root = Path(__file__).parent
        reference = None
        for lang in ("en", "ru", "he"):
            with self.subTest(language=lang):
                text = (root / f"{lang}.md").read_text(encoding="utf-8")
                self.assertEqual(re.findall(r"^## (\d+)\.", text, re.M), list("1234567"))
                self.assertEqual(text.count("<figcaption>"), 7)
                self.assertEqual(text.count("<summary>"), 1)
                self.assertEqual(text.count("</details>"), 1)
                images = re.findall(r"!\[[^\]]+\]\(\./(illustrations/[a-z]+\.webp)\)", text)
                self.assertEqual(len(images), 7)
                self.assertEqual(len(set(images)), 7)
                for image in images:
                    self.assertEqual((root / image).read_bytes()[8:12], b"WEBP")
                definitions = re.findall(r"^\[\^(\d+)\]:", text, re.M)
                self.assertEqual(definitions, [str(i) for i in range(1, 18)])
                citations = re.findall(r"\[\^(\d+)\](?!:)", text)
                self.assertEqual(set(citations), set(definitions))
                links = re.findall(r"\]\((https://[^)]+)\)", text)
                self.assertGreater(len(links), 30)
                current = (images, citations, links)
                if reference is None:
                    reference = current
                self.assertEqual(current, reference)
