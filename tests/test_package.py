"""Run from repository root with python -m unittest discover -s tests -v."""
import hashlib
import json
from pathlib import Path
import re
import tempfile
import unittest
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]


class ArtifactTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue((ROOT / "build.py").is_file(), "No plugin builder exists yet")
        import build
        self.b = build
        self.files = build.assemble()

    def test_expected_inventory(self):
        self.b.validate(self.files)
        self.assertEqual(len(self.files), 44)
        for role, jobs in [("build", ["diagnose", "draft", "refine", "adapt"]),
                           ("review", ["diagnose", "compare", "tests"])]:
            base = f"skills/{role}-prompt/"
            self.assertIn(base + "SKILL.md", self.files)
            refs = base + "references/"
            self.assertIn(refs + "core.md", self.files)
            for group, names in [
                ("models", ["astra", "sol", "terra", "gemma", "qwen", "portable"]),
                ("checks", ["actions", "external-content", "structured-output", "regression"]),
                ("hosts", ["api", "codex", "chatgpt", "local"]),
                ("workflows", jobs),
            ]:
                for name in names:
                    self.assertIn(f"{refs}{group}/{name}.md", self.files)

    def test_deterministic_clean_archive(self):
        with tempfile.TemporaryDirectory() as d:
            files = []
            for n in range(2):
                dest = Path(d) / f"{n}.zip"
                self.b.pack(self.b.assemble(), dest)
                files.append(hashlib.sha256(dest.read_bytes()).digest())
                with ZipFile(dest) as z:
                    self.assertIsNone(z.testzip())
                    self.assertEqual(sorted(self.files), sorted(z.namelist()))
                    for p in z.namelist():
                        self.assertEqual(z.read(p), self.files[p])
            self.assertEqual(*files)

    def test_release_folder_and_zip_follow_source(self):
        with tempfile.TemporaryDirectory() as d:
            directory = Path(d) / "prompt-workshop"
            archive = self.b.release(Path(d))
            source = directory / "skills/build-prompt/SKILL.md"
            source.write_text("stale generated copy")
            self.b.release(Path(d))
            installed = {p.relative_to(directory).as_posix(): p.read_bytes()
                         for p in directory.rglob("*") if p.is_file()}
            self.assertEqual(installed, self.files)
            with ZipFile(archive) as z:
                self.assertEqual(installed, {p: z.read(p) for p in z.namelist()})
            self.b.validate(installed)

    def test_release_protects_unmanaged_files_and_links(self):
        with tempfile.TemporaryDirectory() as d:
            output = Path(d) / "dist"
            directory = output / "prompt-workshop"
            directory.mkdir(parents=True)
            extra = directory / "notes.txt"
            extra.write_text("preserve")
            with self.assertRaises(ValueError):
                self.b.release(output)
            self.assertEqual(extra.read_text(), "preserve")
            original = extra.rename(Path(d) / "original")
            (directory / "plugin.json").symlink_to(original)
            with self.assertRaises(ValueError):
                self.b.release(output)
            self.assertEqual(original.read_text(), "preserve")

    def test_reject_duplicate_skill_descriptions(self):
        files = self.files.copy()
        for role in self.b.WORKFLOWS:
            path = f"skills/{role}/SKILL.md"
            files[path] = re.sub(rb"(?m)^description: .*", b"description: Use when a prompt is mentioned.", files[path])
        with self.assertRaisesRegex(ValueError, "descriptions"):
            self.b.validate(files)

    def test_negative_fixtures(self):
        sk = "skills/build-prompt/SKILL.md"
        ref = "skills/build-prompt/references/"
        for path, old, new in [
            ("plugin.json", b'prompt-workshop"', b'Bad Name"'),
            ("plugin.json", b'"Productivity"', b'""'),
            (sk, b'name: build-prompt', b'name: other'),
            (sk, b'Use when', b'Always'),
            (sk, b'references/core.md', b'../bad.md'),
            (sk, b'references/core.md', b'references/lost.md'),
            (sk, b'\n# ', b'\nPRIVATE-EXAMPLE-094\n# '),
            (sk, b'\n# ', b'\n{{SHARED}}\n# '),
            (ref + "checks/actions.md", b'\n', b' drift\n'),
            (ref + "workflows/diagnose.md", b'\n', b' drift\n'),
            ("assets/light.svg", b'</svg>', b'<script/></svg>'),
        ]:
            with self.subTest(path=path, old=old, new=new):
                files = self.files.copy()
                self.assertIn(old, files[path])
                files[path] = files[path].replace(old, new, 1)
                with self.assertRaises(ValueError):
                    self.b.validate(files)

    def test_bad_payloads(self):
        for path in ["tests/cases.json", "../extra", "/tmp/stray",
                     ".env", "skills/build-prompt/scripts/run.py", "mcp.json"]:
            with self.subTest(path=path):
                with self.assertRaises(ValueError):
                    self.b.validate(dict(self.files, **{path: b"unwanted"}))
        for name in ["assets/dark.svg", "skills/review-prompt/references/models/qwen.md"]:
            with self.assertRaises(ValueError):
                self.b.validate({p: v for p, v in self.files.items() if p != name})

    def test_invalid_release_and_profile_date(self):
        manifest = json.loads(self.files["plugin.json"])
        manifest["version"] = "one"
        with self.assertRaisesRegex(ValueError, "release version"):
            self.b.check_manifest({**self.files, "plugin.json": json.dumps(manifest).encode()})
        model = "skills/build-prompt/references/models/gemma.md"
        invalid = re.sub(rb"Checked \d{4}-\d{2}-\d{2}", b"Checked invalid", self.files[model])
        with self.assertRaisesRegex(ValueError, "gemma.md"):
            self.b.check_skill({**self.files, model: invalid}, "build-prompt")

    def test_acceptance_records(self):
        spec = json.loads((ROOT / "tests/cases.json").read_text())
        self.assertEqual(set(spec["entries"]), {"none", *self.b.WORKFLOWS})
        cases = spec["cases"]
        self.assertTrue(cases)
        for case in cases:
            with self.subTest(case=case.get("id")):
                for field in ("id", "request", "expect", "fail"):
                    self.assertIsInstance(case[field], str)
                    self.assertTrue(case[field].strip())
                self.assertIn(case["entry"], spec["entries"])
                self.assertIn(case["target"], spec["targets"])
        ids = {case["id"].strip().casefold() for case in cases}
        self.assertEqual(len(ids), len(cases), "Duplicate case ID")
        self.assertEqual({case["entry"] for case in cases}, set(spec["entries"]))

    def test_no_test_content_ships(self):
        text = b"\n".join(v for p,v in self.files.items() if not p.endswith(".png")).decode()
        cases = json.loads((ROOT / "tests/cases.json").read_text())["cases"]
        for case in cases:
            for key in ("request", "expect", "fail"):
                self.assertNotIn(case[key], text)

    def test_review_followups(self):
        cases = json.loads((ROOT / "tests/cases.json").read_text())["cases"]
        by_id = {case["id"]: case for case in cases}
        parents = []
        for case in cases:
            if "after" in case:
                with self.subTest(case=case["id"]):
                    parent = by_id[case["after"]]
                    self.assertNotIn("after", parent)
                    self.assertEqual(parent["entry"], "review-prompt")
                    self.assertEqual(case["entry"], "build-prompt")
                    self.assertEqual(case["target"], parent["target"])
                    parents.append(parent["id"])
        self.assertGreater(len(parents), len(set(parents)), "Need two rewrites of one review")

    def test_routing_pairs_keep_the_same_task(self):
        cases = json.loads((ROOT / "tests/cases.json").read_text())["cases"]
        by_id = {case["id"]: case for case in cases}
        for direct, standalone in [("P01", "T07"), ("P02", "P06")]:
            with self.subTest(direct=direct, standalone=standalone):
                build, review = by_id[direct], by_id[standalone]
                self.assertEqual((build["entry"], review["entry"]), ("build-prompt", "review-prompt"))
                self.assertEqual(build["target"], review["target"])
                # Only the request before the quoted draft should vary between arms.
                front, quote, task = build["request"].partition("“")
                other, marker, comparison = review["request"].partition("“")
                self.assertTrue(quote and marker and task)
                self.assertNotEqual(front, other)
                self.assertEqual(task, comparison)
        self.assertEqual(by_id["T08"]["after"], "T07")

    def test_shared_safety_and_references(self):
        shared = (ROOT / "src/common.md").read_bytes().strip()
        for name in ("build-prompt", "review-prompt"):
            self.assertEqual(self.files[f"skills/{name}/SKILL.md"].count(shared), 1)
        for ref in self.b.COMMON:
            self.assertEqual(self.files[f"skills/build-prompt/references/{ref}"],
                             self.files[f"skills/review-prompt/references/{ref}"])

    def test_icons_are_distinct(self):
        self.assertNotEqual(self.files["assets/light.svg"], self.files["assets/dark.svg"])

    def test_raster_logo_and_vector_composer(self):
        import struct
        interface = json.loads(self.files["plugin.json"])["extensions"]["com.openai"]["interface"]
        for theme, key in [("light", ""), ("dark", "Dark")]:
            self.assertEqual(interface["logo" + key], f"./assets/{theme}.png")
            self.assertEqual(interface["composerIcon" + key], f"./assets/{theme}.svg")
            logo = self.files[f"assets/{theme}.png"]
            self.assertEqual(struct.unpack(">II", logo[16:24]), (512, 512))
            self.assertIn(b'id="bulb"', self.files[f"assets/{theme}.svg"])
            with self.assertRaises(ValueError):
                self.b.validate(dict(self.files, **{f"assets/{theme}.png": logo[:-10]}))

    def test_reject_bad_subtitle(self):
        manifest = json.loads(self.files["plugin.json"])
        manifest["extensions"]["com.openai"]["interface"]["shortDescription"] = "A" * 31
        with self.assertRaises(ValueError):
            self.b.validate(dict(self.files, **{"plugin.json": json.dumps(manifest).encode()}))
