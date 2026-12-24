"""The source of truth is the single light SVG and a palette substitution."""
from pathlib import Path
from PIL import Image
import unittest
import re

ROOT = Path(__file__).resolve().parents[1]
ART = ROOT / "plugin/assets"


class Icons(unittest.TestCase):
    def test_palette_only(self):
        self.assertTrue((ROOT/"evaluations/icons.py").is_file(), "Missing single-source theme renderer")
        import icons
        a = (ART/"light.svg").read_bytes()
        b = (ART/"dark.svg").read_bytes()
        self.assertEqual(icons.dark_from(a), b)
        self.assertEqual(re.sub(rb"#[\dA-Fa-f]{6}", b"#", a),
                         re.sub(rb"#[\dA-Fa-f]{6}", b"#", b))
        for old, new in [(b"M30", b"M32"), (b'width="11"', b'width="10"'),
                         (b"128 128", b"127 128")]:
            self.assertIn(old, b)
            with self.assertRaises(ValueError):
                icons.verify(a, b.replace(old, new, 1))

    def test_same_pixel_coverage(self):
        with Image.open(ART / "light.png") as a, Image.open(ART / "dark.png") as b:
            self.assertEqual(a.size, b.size)
            self.assertEqual(a.size, (512, 512))
            self.assertEqual(a.getchannel("A").tobytes(), b.getchannel("A").tobytes())
            self.assertNotEqual(a.convert("RGB").tobytes(), b.convert("RGB").tobytes())
