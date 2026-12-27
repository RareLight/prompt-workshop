"""Install the checkout in a disposable Codex profile and verify skill discovery."""
import json
import os
from pathlib import Path
import subprocess
import tempfile
from threading import Timer

import validate


def verify_skills(root, skills):
    expected = {"prompt-workshop:" + role: root / "skills" / role / "SKILL.md"
                for role in validate.WORKFLOWS}
    found = [s for s in skills if s["name"].startswith("prompt-workshop:")]
    paths = {s["name"]: Path(s["path"]).resolve() for s in found if s["enabled"]}
    validate.require(len(found) == len(expected) and paths == expected,
                     "Missing, duplicate, disabled or unexpected Prompt Workshop skill")


def discover(cwd, env):
    with subprocess.Popen(["codex", "app-server"], cwd=cwd, env=env, text=True,
                          stdin=subprocess.PIPE, stdout=subprocess.PIPE) as server:
        def send(method, params, request_id=None):
            message = dict(method=method, params=params)
            if request_id is not None:
                message["id"] = request_id
            server.stdin.write(json.dumps(message) + "\n")
            server.stdin.flush()
            if request_id is not None:
                for line in server.stdout:
                    reply = json.loads(line)
                    if reply.get("id") == request_id:
                        validate.require("result" in reply, f"{method} failed")
                        return reply["result"]
                raise RuntimeError(f"No reply to {method}")

        timeout = Timer(30, server.kill)
        timeout.start()
        try:
            send("initialize", dict(clientInfo=dict(name="workshop-check", version="1")), 1)
            send("initialized", {})
            result = send("skills/list", dict(cwds=[str(cwd)], forceReload=True), 2)
            return [s for entry in result["data"] for s in entry["skills"]]
        finally:
            timeout.cancel()
            server.terminate()


def main():
    source = validate.read_plugin()
    validate.validate(source)
    version = json.loads(source["plugin.json"])["version"]
    with tempfile.TemporaryDirectory() as folder:
        cwd = Path(folder).resolve()
        home = cwd / "profile"
        home.mkdir()
        env = dict(os.environ, CODEX_HOME=str(home))

        def codex(*args):
            return subprocess.check_output(["codex", *args], cwd=cwd, env=env, text=True, timeout=60)

        market = "prompt-workshop-local"
        plugin = "prompt-workshop@" + market
        codex("plugin", "marketplace", "add", str(validate.ROOT.parent))
        codex("plugin", "add", plugin)
        listing = json.loads(codex("plugin", "list", "--marketplace", market, "--json"))
        validate.require(any(item["pluginId"] == plugin and item["version"] == version
                             and item["installed"] and item["enabled"] for item in listing["installed"]),
                         "Expected enabled local installation missing")
        root = home / "plugins/cache" / market / "prompt-workshop" / version
        validate.require(validate.read_plugin(root) == source, "Installed package differs from checkout")
        verify_skills(root, discover(cwd, env))
        print(f"{codex('--version').strip()} discovered both enabled skills in {plugin} {version}. "
              f"All {len(source)} files matched.")


if __name__ == "__main__":
    main()
