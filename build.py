"""Validate Prompt Workshop and build a portable plugin folder and matching ZIP."""
import argparse
from datetime import date
import hashlib
from io import BytesIO
import json
from pathlib import Path, PurePosixPath
import re
import tempfile
from xml.etree import ElementTree
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

from jsonschema import Draft202012Validator
from PIL import Image
import yaml

import icons

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"
WORKFLOWS = {"build-prompt": ("draft", "refine", "adapt"),
             "review-prompt": ("compare", "tests")}
SHARED = {
    "workflows": ("diagnose",),
    "checks": ("actions", "external-content", "structured-output", "regression"),
    "hosts": ("api", "chatgpt", "codex", "local"),
    "models": ("astra", "sol", "terra", "gemma", "qwen", "portable"),
}
COMMON = ["core.md"] + [f"{group}/{key}.md" for group, keys in SHARED.items() for key in keys]
ART = ["assets/" + name + ext for name in ("light", "dark") for ext in (".svg", ".png")]
SCHEMA = Draft202012Validator(json.loads((ROOT / "tests/manifest.schema.json").read_bytes()))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read(name):
    path = SRC / name
    require(path.resolve().is_relative_to(SRC.resolve()), f"Path outside source: {name}")
    require(not any(p.is_symlink() for p in [path, *path.parents] if p.is_relative_to(SRC)),
            f"Symlink in source: {name}")
    return path.read_bytes()


def assemble():
    """Copy only the explicit inventory. Common source is never looked up at runtime."""
    files = {path: read(path) for path in ["plugin.json", *ART]}
    common = read("common.md").strip()
    for role, workflows in WORKFLOWS.items():
        prefix = f"skills/{role}/"
        template = read(f"{role}/SKILL.md")
        require(template.count(b"{{SHARED}}") == 1, f"Missing shared rule slot: {role}")
        files[prefix + "SKILL.md"] = template.replace(b"{{SHARED}}", common)
        for name in COMMON + [f"workflows/{job}.md" for job in workflows]:
            files[prefix + "references/" + name] = read("references/" + name)
    return files


def check_manifest(files):
    manifest = json.loads(files["plugin.json"])
    errors = list(SCHEMA.iter_errors(manifest))
    require(not errors, str(errors[:1]))
    require(manifest["name"] == "prompt-workshop", "Unexpected plugin name")
    require(re.fullmatch(r"(?:0|[1-9]\d*)(?:\.(?:0|[1-9]\d*)){2}", manifest.get("version", "")),
            "Expected a release version")
    ext = manifest.get("extensions", {})
    require(set(ext) == {"com.openai"} and set(ext["com.openai"]) == {"interface"}, "Extensions")
    ui = ext["com.openai"]["interface"]
    for key in ("displayName", "shortDescription", "longDescription", "category"):
        require(isinstance(ui.get(key), str) and ui[key].strip(), f"Missing {key}")
    require(ui["category"] == "Productivity" and ui["capabilities"] == ["Interactive"], "Listing")
    require(len(ui["shortDescription"]) <= 30, "Subtitle too long")
    prompts = ui["defaultPrompt"]
    require(isinstance(prompts, list) and 1 <= len(prompts) <= 3 and
            all(isinstance(p, str) and p.strip() for p in prompts), "Starter prompts")
    for mode, suffix in (("light", ""), ("dark", "Dark")):
        require(re.fullmatch(r"#[\da-fA-F]{6}", ui["brandColor" + suffix]), "Brand color")
        for key, fmt in (("logo", "png"), ("composerIcon", "svg")):
            require(ui[key + suffix] == f"./assets/{mode}.{fmt}", f"{mode} {key}")


def check_icons(files):
    icons.verify(files["assets/light.svg"], files["assets/dark.svg"])
    for path in ART:
        data = files[path]
        require(0 < len(data) <= 5 * 1024 * 1024, path)
        if path.endswith(".png"):
            try:
                with Image.open(BytesIO(data)) as im:
                    require(im.format == "PNG" and im.size == (512, 512), path)
                    im.verify()
                require(data.endswith(b"\x00\x00\x00\x00IEND\xaeB\x60\x82"), "PNG trailer")
            except (OSError, SyntaxError) as exc:
                raise ValueError(path) from exc
        else:
            svg = ElementTree.fromstring(data)
            require(svg.get("height") == svg.get("width") == "512" and
                    svg.get("viewBox") == "0 0 128 128", "SVG size")
            for node in svg.iter():
                require(node.tag.split("}")[-1] in {"svg", "title", "g", "path", "rect"}, "SVG tag")
                for key, value in node.attrib.items():
                    require(key in {"width", "height", "viewBox", "rx", "fill", "d", "stroke",
                                    "stroke-width", "stroke-linecap", "stroke-linejoin", "x", "y", "id"}
                            and "url(" not in value.lower(), "SVG attribute")


def check_skill(files, name):
    prefix = f"skills/{name}/"
    entry = prefix + "SKILL.md"
    value = files[entry].decode()
    require(value.startswith("---\n") and len(files[entry]) < 20000, "Skill header or size")
    _, metadata, body = value.split("---\n", 2)
    meta = yaml.safe_load(metadata)
    require(set(meta) == {"name", "description"} and meta["name"] == name, "Skill name")
    desc = meta["description"]
    require(isinstance(desc, str) and desc.startswith("Use when ") and
            desc.removeprefix("Use when ").strip() and len(desc) <= 1024, name)
    require(body.count(read("common.md").strip().decode()) == 1, "Shared rules drift")
    visited, pending = set(), [entry]
    while pending:
        path = pending.pop()
        if path in visited:
            continue
        visited.add(path)
        text = files[path].decode()
        require(text.strip() and "{{SHARED}}" not in text and "PRIVATE-EXAMPLE-" not in text, path)
        if "/models/" in path:
            match = re.search(r"Checked (\d{4}-\d{2}-\d{2})", text)
            require(match and date.fromisoformat(match[1]) and "](https://" in text, path)
        for link in re.findall(r"\]\(([^)]+)\)", text):
            if link.startswith("https://"):
                continue
            dest = PurePosixPath(path).parent / link
            require(".." not in dest.parts and str(dest).startswith(prefix)
                    and str(dest) in files, f"Unresolved local link in {path}: {link}")
            pending.append(str(dest))
    require(visited == {p for p in files if p.startswith(prefix)}, "Unreachable references")
    return " ".join(desc.casefold().split())


def validate(files):
    expected = {"plugin.json", *ART}
    for name, jobs in WORKFLOWS.items():
        base = f"skills/{name}/"
        expected.add(base + "SKILL.md")
        expected.update(base + "references/" + n for n in COMMON)
        expected.update(base + "references/workflows/" + j + ".md" for j in jobs)
    require(set(files) == expected, f"Unexpected inventory: {set(files) ^ expected}")
    check_manifest(files)
    check_icons(files)
    descriptions = {check_skill(files, role) for role in WORKFLOWS}
    require(len(descriptions) == len(WORKFLOWS), "Skill descriptions must be distinct")
    for ref in COMMON:
        require(all(files[f"skills/{role}/references/{ref}"] == read("references/" + ref)
                    for role in WORKFLOWS), f"Shared reference differs: {ref}")


def pack(files, destination):
    validate(files)
    destination = Path(destination)
    destination.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(destination, "w") as archive:
        for name, data in sorted(files.items()):
            record = ZipInfo(name, date_time=(2026, 1, 1, 0, 0, 0))
            record.external_attr = 0o100644 << 16
            archive.writestr(record, data, compress_type=ZIP_DEFLATED, compresslevel=9)
    with ZipFile(destination) as archive:
        require(archive.testzip() is None and len(archive.namelist()) == len(files), "Invalid ZIP")
        require({p: archive.read(p) for p in archive.namelist()} == files, "ZIP mismatch")


def release(output):
    """Refresh generated files only. Refuse to mix unrelated content into the plugin."""
    files = assemble()
    folder = output / "prompt-workshop"
    archive = output / "prompt-workshop.zip"
    for path in (output, folder, archive):
        require(not path.is_symlink(), f"Refusing output symlink: {path}")
    directories = {parent for name in files for parent in Path(name).parents}
    for path in folder.rglob("*"):
        rel = path.relative_to(folder)
        require(not path.is_symlink() and
                ((path.is_file() and rel.as_posix() in files) or
                 (path.is_dir() and rel in directories)), f"Unmanaged output: {path}")

    output.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output) as tmp:
        staged = Path(tmp) / archive.name
        pack(files, staged)
        with ZipFile(staged) as z:
            z.extractall(tmp)
        for name in files:
            target = folder / name
            target.parent.mkdir(parents=True, exist_ok=True)
            (Path(tmp) / name).replace(target)
        staged.replace(archive)
    return archive


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, help="Write only a ZIP to this path")
    out = parser.parse_args().out
    if out is None:
        out = release(ROOT / "dist")
    else:
        pack(assemble(), out)
    print(hashlib.sha256(out.read_bytes()).hexdigest(), out)
