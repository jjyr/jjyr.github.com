# /// script
# dependencies = ["pyyaml>=6"]
# ///
"""Fetch data/profile.yaml from the jjyr/jjyr GitHub profile repository."""

import os
import urllib.request
from pathlib import Path

import yaml

DEFAULT_URL = "https://raw.githubusercontent.com/jjyr/jjyr/main/profile.yaml"


def sync_profile(url: str = DEFAULT_URL, dest: Path = Path("data/profile.yaml")) -> None:
    req = urllib.request.Request(url, headers={"User-Agent": "jjyr-blog-sync"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        raw = resp.read().decode("utf-8")
    parsed = yaml.safe_load(raw)
    if not isinstance(parsed, dict) or "name" not in parsed:
        raise SystemExit(f"Invalid profile YAML from {url}")
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists() and dest.read_text(encoding="utf-8") == raw:
        print(f"{dest} is already up to date.")
        return
    dest.write_text(raw, encoding="utf-8")
    print(f"Updated {dest} from {url}")


if __name__ == "__main__":
    sync_profile(os.environ.get("PROFILE_URL", DEFAULT_URL))
