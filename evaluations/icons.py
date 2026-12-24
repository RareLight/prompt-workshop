"""Generate both logos from plugin/assets/light.svg. Requires Inkscape and Pillow."""
import argparse
import os
from pathlib import Path
import re
import subprocess
import tempfile

from PIL import Image

ART = Path(__file__).resolve().parents[1] / "plugin/assets"
DARK = {b"#006C64": b"#66E6CF", b"#FFFFFF": b"#053C39", b"#9CF5D7": b"#064F4A"}
HEX = re.compile(rb"#[A-Fa-f0-9]{6}\b")


def dark_from(light):
    if set(HEX.findall(light)) != set(DARK):
        raise ValueError("Update the theme map to match the master SVG")
    return HEX.sub(lambda m: DARK[m.group()], light)


def verify(light, dark):
    if dark_from(light) != dark:
        raise ValueError("The SVGs may differ only by their mapped colors")


def render(check=False):
    light = (ART / "light.svg").read_bytes()
    with tempfile.TemporaryDirectory() as tmp:
        for key, data in [("light", light), ("dark", dark_from(light))]:
            source = Path(tmp, key + ".svg")
            target = source.with_suffix(".png")
            source.write_bytes(data)
            subprocess.run(["inkscape", str(source), "--export-width=512",
                            "--export-filename=" + str(target)], check=True,
                           env=dict(os.environ, XDG_CONFIG_HOME=tmp, XDG_CACHE_HOME=tmp))
            if check:
                if data != (ART / source.name).read_bytes():
                    raise ValueError(f"{source.name} differs from the master")
                with Image.open(target) as a, Image.open(ART / target.name) as b:
                    if a.size != b.size or a.convert("RGBA").tobytes() != b.convert("RGBA").tobytes():
                        raise ValueError(f"{target.name} does not match its SVG")
            else:
                if key == "dark":
                    (ART / source.name).write_bytes(data)
                (ART / target.name).write_bytes(target.read_bytes())
    verify(light, (ART / "dark.svg").read_bytes())
    print("SVG palette and PNG renders verified" if check else "Exported both themes")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Compare fresh renders without writing assets")
    render(parser.parse_args().check)
