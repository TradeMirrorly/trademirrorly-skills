#!/usr/bin/env python3
"""Copy the published skills from trademirrorly.com into skills/, checking each against its SHA-256.

The website is where the text is written. Run this after the site changes, then commit what changed:

    python3 sync.py
"""
import hashlib
import json
import re
import subprocess
from pathlib import Path
from urllib.parse import urljoin

INDEX = "https://trademirrorly.com/.well-known/agent-skills/index.json"
SCHEMA = "https://schemas.agentskills.io/discovery/0.2.0/schema.json"


def fetch(url: str) -> bytes:
    # curl, because some Python installs on macOS have no certificates of their own.
    return subprocess.run(["curl", "-fsS", "--max-time", "30", url], check=True, capture_output=True).stdout


def main() -> None:
    index = json.loads(fetch(INDEX))
    if index.get("$schema") != SCHEMA:
        raise SystemExit(f"The index has a new format ({index.get('$schema')}): update this script first.")
    for skill in index["skills"]:
        name = skill["name"]
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or skill["type"] != "skill-md":
            raise SystemExit(f"Unexpected skill in the index: {name!r}, type {skill['type']!r}")
        text = fetch(urljoin(INDEX, skill["url"]))
        if f"sha256:{hashlib.sha256(text).hexdigest()}" != skill["digest"]:
            raise SystemExit(f"{name}: the file does not match its SHA-256. Nothing was written. Try again in a minute.")
        target = Path(__file__).parent / "skills" / name / "SKILL.md"
        changed = not target.exists() or target.read_bytes() != text
        if changed:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(text)
        print(f"{name}: {'updated' if changed else 'already up to date'}")


if __name__ == "__main__":
    main()
