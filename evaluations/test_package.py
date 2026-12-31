"""Run from repository root with python -m unittest discover -s evaluations -v."""
import hashlib
import json
from pathlib import Path
import re
import tempfile
import unittest
from unittest.mock import patch
from zipfile import ZipFile

import check_install
import validate

HERE = Path(__file__).resolve().parent


class ArtifactTests(unittest.TestCase):
    def setUp(self):
        self.files = validate.read_plugin()

    def test_publisher_details(self):
        manifest = json.loads(self.files["plugin.json"])
        ui = manifest["extensions"]["com.openai"]["interface"]
        project = "https://github.com/RareLight/prompt-workshop"
        self.assertEqual(manifest["author"]["name"], "RareLight")
        self.assertEqual(ui["developerName"], manifest["author"]["name"])
        self.assertEqual(ui["websiteURL"], project)
        self.assertEqual(ui["privacyPolicyURL"], project + "/blob/main/PRIVACY.md")
        self.assertTrue((Path(__file__).resolve().parents[1] / "PRIVACY.md").is_file())

    def test_expected_inventory(self):
        validate.validate(self.files)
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
                validate.pack(validate.read_plugin(), dest)
                files.append(hashlib.sha256(dest.read_bytes()).digest())
                with ZipFile(dest) as z:
                    self.assertIsNone(z.testzip())
                    self.assertEqual(sorted(self.files), sorted(z.namelist()))
                    for p in z.namelist():
                        self.assertEqual(z.read(p), self.files[p])
            self.assertEqual(*files)

    def test_local_marketplace_targets_plugin(self):
        validate.check_marketplace()
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / ".agents/plugins/marketplace.json"
            path.parent.mkdir(parents=True)
            original = (validate.ROOT.parent / ".agents/plugins/marketplace.json").read_text()
            path.write_text(original.replace("./plugin", "./moved"))
            with patch.object(validate, "ROOT", Path(d) / "plugin"), self.assertRaises(ValueError):
                validate.check_marketplace()

    def test_discovery_requires_both_enabled_skills_from_this_install(self):
        root = validate.ROOT
        skills = [dict(name="prompt-workshop:" + role, enabled=True,
                       path=str(root / "skills" / role / "SKILL.md")) for role in validate.WORKFLOWS]
        check_install.verify_skills(root, skills)
        for invalid in (skills[:1], skills + skills[:1], [dict(skills[0], enabled=False), skills[1]],
                        [dict(skills[0], path=str(HERE / "SKILL.md")), skills[1]]):
            with self.subTest(skills=invalid), self.assertRaises(ValueError):
                check_install.verify_skills(root, invalid)

    def test_reject_extra_files_and_links(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            extra = root / "notes.txt"
            extra.write_text("preserve")
            with self.assertRaisesRegex(ValueError, "notes.txt"):
                validate.validate({**self.files, **validate.read_plugin(root)})
            (root / "plugin.json").symlink_to(extra)
            with self.assertRaisesRegex(ValueError, "Symlink"):
                validate.read_plugin(root)
            link = root / "export.zip"
            link.symlink_to(extra)
            with self.assertRaises(ValueError):
                validate.pack(self.files, link)
            with self.assertRaises(ValueError):
                validate.pack(self.files, validate.ROOT / "export.zip")
            self.assertEqual(extra.read_text(), "preserve")

    def test_reject_duplicate_skill_descriptions(self):
        files = self.files.copy()
        for role in validate.WORKFLOWS:
            path = f"skills/{role}/SKILL.md"
            files[path] = re.sub(rb"(?m)^description: .*", b"description: Use when a prompt is mentioned.", files[path])
        with self.assertRaisesRegex(ValueError, "descriptions"):
            validate.validate(files)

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
                    validate.validate(files)

    def test_bad_payloads(self):
        for path in ["evaluations/cases.json", "../extra", "/tmp/stray",
                     ".env", "skills/build-prompt/scripts/run.py", "mcp.json"]:
            with self.subTest(path=path):
                with self.assertRaises(ValueError):
                    validate.validate(dict(self.files, **{path: b"unwanted"}))
        for name in ["assets/dark.svg", "skills/review-prompt/references/models/qwen.md"]:
            with self.assertRaises(ValueError):
                validate.validate({p: v for p, v in self.files.items() if p != name})

    def test_invalid_release_and_profile_date(self):
        manifest = json.loads(self.files["plugin.json"])
        manifest["version"] = "one"
        with self.assertRaisesRegex(ValueError, "release version"):
            validate.check_manifest({**self.files, "plugin.json": json.dumps(manifest).encode()})
        model = "skills/build-prompt/references/models/gemma.md"
        invalid = re.sub(rb"Checked \d{4}-\d{2}-\d{2}", b"Checked invalid", self.files[model])
        with self.assertRaisesRegex(ValueError, "gemma.md"):
            validate.check_skill({**self.files, model: invalid}, "build-prompt")

    def test_acceptance_records(self):
        spec = json.loads((HERE / "cases.json").read_text())
        self.assertEqual(set(spec["entries"]), {"none", *validate.WORKFLOWS})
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
        cases = json.loads((HERE / "cases.json").read_text())["cases"]
        for case in cases:
            for key in ("request", "expect", "fail"):
                self.assertNotIn(case[key], text)

    def test_authoring_followups(self):
        cases = json.loads((HERE / "cases.json").read_text())["cases"]
        by_id = {case["id"]: case for case in cases}
        parents = []
        for case in cases:
            if "after" in case:
                with self.subTest(case=case["id"]):
                    parent = by_id[case["after"]]
                    self.assertNotIn("after", parent)
                    origin = "build-prompt" if case["id"] in {"F31", "F33", "F35", "F37"} else "review-prompt"
                    self.assertEqual(parent["entry"], origin)
                    self.assertEqual(case["entry"], "build-prompt")
                    self.assertEqual(case["target"], parent["target"])
                    parents.append(parent["id"])
        self.assertGreater(len(parents), len(set(parents)), "Need two rewrites of one review")

    def test_routing_pairs_keep_the_same_task(self):
        cases = json.loads((HERE / "cases.json").read_text())["cases"]
        by_id = {case["id"]: case for case in cases}
        for direct, standalone in [("P01", "T07"), ("P02", "P06"), ("P09", "P10"), ("P09", "P15")]:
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
        self.assertEqual(by_id["T09"]["after"], "P10")

    def test_optional_change_requires_explicit_acceptance(self):
        cases = {c["id"]: c for c in json.loads((HERE / "cases.json").read_text())["cases"]}
        optional, approved = cases["P16"], cases["P17"]
        self.assertEqual(optional["entry"], "build-prompt")
        self.assertEqual(approved["entry"], "build-prompt")
        self.assertEqual(approved["request"], optional["request"] +
                         " I approve automatic diagrams with every answer.")

    def test_optimization_controls_change_only_the_requested_policy(self):
        cases = {c["id"]: c for c in json.loads((HERE / "cases.json").read_text())["cases"]}
        for original, changed in [
            ("E02", "E03"), ("E07", "E08"), ("E09", "E10"),
            ("E13", "E14"), ("E15", "E16"), ("E17", "E18"),
            ("E20", "E21"), ("E22", "E23"),
        ]:
            with self.subTest(original=original, changed=changed):
                a, b = cases[original], cases[changed]
                self.assertEqual(a["entry"], "build-prompt")
                self.assertEqual((a["entry"], a["target"]), (b["entry"], b["target"]))
                request, _, draft = a["request"].partition("“")
                update, _, same_draft = b["request"].partition("“")
                self.assertTrue(draft)
                self.assertEqual(draft, same_draft)
                self.assertNotEqual(request, update)

    def test_clarification_controls_share_the_draft(self):
        cases = {c["id"]: c for c in json.loads((HERE / "cases.json").read_text())["cases"]}
        controls = [cases[f"Q{i:02}"] for i in range(1, 7)]
        self.assertEqual({c["entry"] for c in controls}, {"review-prompt"})
        base = controls[0]["request"]
        for case in controls[1:5]:
            with self.subTest(case=case["id"]):
                self.assertTrue(case["request"].startswith(base + " "))
        self.assertEqual(len({c["request"] for c in controls}), len(controls))

    def test_inventory_controls_share_the_same_audit(self):
        cases = json.loads((HERE / "cases.json").read_text())["cases"]
        by_id = {case["id"]: case for case in cases}
        summary, inventory = by_id["F20"], by_id["F21"]
        self.assertEqual(summary["entry"], inventory["entry"])
        self.assertEqual(summary["target"], inventory["target"])
        common = summary["request"] + " "
        self.assertTrue(inventory["request"].startswith(common))
        self.assertTrue(inventory["request"][len(common):].strip())

    def test_shared_safety_and_references(self):
        for name in validate.WORKFLOWS:
            path = f"skills/{name}/SKILL.md"
            changed = self.files[path].replace(b"## Protect scope", b"## Scope")
            with self.assertRaisesRegex(ValueError, "Shared rules drift"):
                validate.validate({**self.files, path: changed})
        for ref in validate.COMMON:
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
                validate.validate(dict(self.files, **{f"assets/{theme}.png": logo[:-10]}))

    def test_reject_bad_subtitle(self):
        manifest = json.loads(self.files["plugin.json"])
        manifest["extensions"]["com.openai"]["interface"]["shortDescription"] = "A" * 31
        with self.assertRaises(ValueError):
            validate.validate(dict(self.files, **{"plugin.json": json.dumps(manifest).encode()}))
