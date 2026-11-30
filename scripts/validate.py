# /// script
# dependencies = ["pyyaml>=6"]
# ///
"""Validate a publication snapshot, including front matter used by search engines."""

import os
import subprocess
import tempfile
from pathlib import Path

from changed_files import changed
from check_i18n import main as check_pairs
from normalize_translation import normalize_translation
from post_files import Post, originals, english


def validate():
    if check_pairs(Path.cwd()):
        raise SystemExit(1)
    for path in originals():
        for version in (path, english(path)):
            if not (Post(version).fields.get("description") or "").strip():
                raise SystemExit(f"{version}: missing description. Run git publish.")
    for path in changed(os.environ.get("BLOG_BASE", "HEAD"), "content/posts"):
        if path.name.endswith(".en.md") and not path.name.startswith("_index."):
            post = Post(path)
            values = (post.fields.get("title", ""), post.fields.get("description", ""), post.body)
            if any(normalize_translation(value) != value for value in values):
                raise SystemExit(f"{path}: untranslated punctuation. Run git publish.")
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(["hugo", "--minify", "--destination", tmp], check=True)
        if not (Path(tmp) / "CNAME").is_file():
            raise SystemExit("Build is missing CNAME")


if __name__ == "__main__":
    validate()
