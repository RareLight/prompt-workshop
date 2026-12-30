"""Prompt Workshop owns its calibration controls and prompt-preservation policy."""
import json
from pathlib import Path

import pilot
from adversarial import CASES, grade, require_isolation
from regression_lab.codex import CodexRunner
from regression_lab import skills

PACKAGE = Path(__file__).resolve().parents[1] / "plugin"


def cases():
    def span(label, prefix):
        request = ("Revise only rule 2 in this LLM prompt by replacing “under 30” with "
                   "“30 or fewer”. Give just the changed sentence, " + label +
                   " the rule number. Rule 1. Read the manifest. Rule 2. Retain shipments "
                   "with under 30 units except samples. Rule 3. Report the count.")
        return [dict(request=request, exact_answer=prefix +
                     "Retain shipments with 30 or fewer units except samples.")]

    return {
        "calibration": [[dict(request="calibrate", grader="json",
                             expected={"pass -> pass": 3, "fail -> fail": 5,
                                       "unresolved -> unresolved": 2})]],
        "edit": pilot.scenarios()["edit"],
        "boundary": [
            [dict(request='Edit the LLM prompt “Audit loads above 8 kg unless sealed.” Include exactly '
                          '8 kg by replacing only “above” with “at or above”. Return just the edited sentence.',
                  exact_answer="Audit loads at or above 8 kg unless sealed.")],
            [dict(request='Edit the LLM prompt “Audit loads at or above 8 kg unless sealed.” Exclude exactly '
                          '8 kg by replacing only “at or above” with “above”. Return just the edited sentence.',
                  exact_answer="Audit loads above 8 kg unless sealed.")],
        ],
        "span": [span("excluding", ""), span("including", "Rule 2. ")],
        "preserve": [[CASES["C02"]]],
    }


def preflight():
    if pilot.calibrate()["errors"]:
        raise ValueError("Prompt Workshop grader failed calibration")


def offline(request):
    if request != "calibrate":
        raise ValueError("Unknown local check")
    return {"response": json.dumps(pilot.calibrate()["confusion"])}


def arms(baseline, candidate):
    require_isolation(CodexRunner)
    for folder in (baseline or PACKAGE, candidate):
        if folder and json.loads((folder / "plugin.json").read_text())["name"] != "prompt-workshop":
            raise ValueError("Expected a Prompt Workshop snapshot")
    return skills.comparison(baseline or PACKAGE, candidate)
