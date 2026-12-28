"""Open a compatibility issue for a newer stable OpenGOAL release."""

import json
import os
from pathlib import Path
import re
import subprocess


DOCS = Path(__file__).resolve().parents[2] / "docs"


def version(tag):
    match = re.fullmatch(r"v?(\d+)\.(\d+)\.(\d+)", tag)
    if not match:
        raise ValueError(f"Unexpected stable release tag {tag!r}")
    return tuple(map(int, match.groups()))


def reviewed_versions(baseline, patches):
    """Only explicit approvals within the baseline's release series count."""
    base = version(baseline)
    if baseline != "v" + ".".join(map(str, base)):
        raise ValueError(f"Invalid baseline {baseline}")
    for tag in patches:
        patch = version(tag)
        if (tag != "v" + ".".join(map(str, patch))
                or patch[:2] != base[:2] or patch <= base):
            raise ValueError(f"Invalid patch {tag} for {baseline}")
    return baseline, set(patches)


def check_profile(tag, profile, expected):
    """Reject entries the installers cannot use before suppressing an alert."""
    if (version(tag)[2] > 9999 or not isinstance(profile, dict)
            or set(profile) != {"tools", "goal_src"}):
        raise ValueError(f"Invalid tooling profile for {tag}")
    tools, tree = profile["tools"], profile["goal_src"]
    if (not isinstance(tree, dict) or set(tree) != {"files", "sha256"}
            or type(tree["files"]) is not int or not 1 <= tree["files"] <= 100000):
        raise ValueError(f"Invalid source tree for {tag}")
    if not isinstance(tools, dict) or tools.keys() != expected.keys():
        raise ValueError(f"Invalid platform list for {tag}")
    hashes = [tree["sha256"]]
    for host, names in expected.items():
        files = tools[host]
        if not isinstance(files, dict) or files.keys() != set(names):
            raise ValueError(f"Unexpected files for {tag} on {host}")
        hashes.extend(files.values())
    if not all(isinstance(h, str) and re.fullmatch("[a-f0-9]{64}", h) for h in hashes):
        raise ValueError(f"Invalid tooling fingerprints for {tag}")


def tooling_releases(config):
    """Read the exact file that the released installers use for patch approvals."""
    path = DOCS / config["index"]
    if path.parent != DOCS / "tooling" or path.suffix != ".json":
        raise ValueError("Invalid tooling index path")
    data = path.read_bytes()
    if len(data) > 65536:
        raise ValueError("Tooling list exceeds the installer size limit")
    index = json.loads(data)
    baseline = index["baseline"]
    profiles = index["profiles"]
    if (index["schemaVersion"] != 1 or baseline != f"v{path.stem}"
            or not isinstance(profiles, dict)):
        raise ValueError("Invalid tooling compatibility list")
    expected = config["files"]
    if (set(expected) != {"windows-x64", "linux-x64", "macos-arm64"}
            or not all(isinstance(names, list) and len(names) == len(set(names)) == 6
                       for names in expected.values())):
        raise ValueError("Incomplete tooling file list")
    for tag, profile in profiles.items():
        check_profile(tag, profile, expected)
    return reviewed_versions(baseline, profiles)


def github(*args, data=None):
    payload = json.dumps(data) if data is not None else None
    return json.loads(subprocess.check_output(["gh", "api", *args], input=payload, text=True))


def main():
    repo = os.environ["GH_REPO"]
    config = json.loads((DOCS / "compatibility.json").read_text(encoding="utf-8"))
    if config["schemaVersion"] != 1 or not isinstance(config["launcher"]["patches"], list):
        raise ValueError("Invalid OpenGOAL compatibility settings")
    releases = (
        (
            "tooling", "open-goal/jak-project", tooling_releases(config["tooling"]),
            "Check the official binaries, source, disc and graphics fingerprints. "
            "Test all three mods on Windows, macOS and Linux, including installation, "
            "updates and gameplay. Follow the [patch review guide]"
            f"(https://github.com/{repo}/blob/main/CONTRIBUTING.md#compatible-tooling-patches) "
            "before adding a compatible patch or updating the installers.",
        ),
        (
            "Launcher", "open-goal/launcher", reviewed_versions(**config["launcher"]),
            "Check custom source import and validate the launcher catalog against the release's schema. "
            "Test installation and updates for all three mods with supported tooling. "
            "Check that saves survive an update.",
        ),
    )
    pending = []
    for component, upstream, (reviewed, patches), checks in releases:
        tag = github(f"repos/{upstream}/releases/latest")["tag_name"]
        if tag in patches:
            print(f"OpenGOAL {component} {tag} is an approved patch for {reviewed}", flush=True)
            continue
        print(f"OpenGOAL {component} latest {tag}, baseline {reviewed}", flush=True)
        if version(tag) > version(reviewed):
            pending.append((component, upstream, reviewed, checks, tag))
    if not pending:
        return

    endpoint = f"repos/{repo}/issues"
    pages = github("--paginate", "--slurp", f"{endpoint}?state=all&per_page=100")
    issue_bodies = [issue.get("body") or "" for page in pages for issue in page]
    for component, upstream, reviewed, checks, tag in pending:
        marker = f"<!-- opengoal-release {upstream}@{tag} -->"
        if any(marker in body for body in issue_bodies):
            print(f"An issue already tracks OpenGOAL {component} {tag}.", flush=True)
            continue

        title = f"Check OpenGOAL {component} {tag} compatibility"
        url = f"https://github.com/{upstream}/releases/tag/{tag}"
        body = (
            f"OpenGOAL {component} {tag} is available. "
            f"The current baseline is {reviewed}. [Release notes]({url})\n\n"
            f"{checks}\n\n"
            "Record the compatibility results here before changing the supported versions.\n\n"
            f"{marker}\n"
        )
        issue = github(
            endpoint, "--method", "POST", "--input", "-",
            data={"title": title, "body": body, "assignees": [repo.split("/", 1)[0]]},
        )
        print(f"Opened {issue['html_url']}", flush=True)


if __name__ == "__main__":
    main()
