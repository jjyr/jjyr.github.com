# /// script
# dependencies = ["pyyaml>=6", "pillow>=11"]
# ///
"""Prepare committed source in an isolated worktree, validate, commit and push."""

import argparse
import os
import subprocess
import tempfile
from contextlib import contextmanager
from pathlib import Path

from changed_files import changed
from normalize_translation import normalize_post
from optimize_images import optimize
from post_files import english, originals
from summarize import summarize
from sync_profile import sync_profile
from translate import configured_model, translate_file
from validate import validate


def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()


@contextmanager
def snapshot(revision):
    root = Path.cwd()
    with tempfile.TemporaryDirectory() as tmp:
        tree = Path(tmp) / "site"
        git("worktree", "add", "--quiet", "--detach", str(tree), revision)
        try:
            os.chdir(tree)
            yield
        finally:
            os.chdir(root)
            git("worktree", "remove", "--force", str(tree))


def prepare(base):
    try:
        sync_profile()
    except Exception as exc:
        print(f"Warning: failed to sync profile.yaml ({exc}); using local copy.", flush=True)
    model = configured_model()
    changed_content = set(changed(base, "content"))
    post_paths = set(originals())
    for path in sorted(post_paths):
        summarize(path, model)
        stale = path in changed_content and english(path) not in changed_content
        translate_file(path, os.environ.get("BLOG_AGY"), model, force=stale)
    for path in sorted(p for p in Path("content").rglob("*.md")
                       if not p.name.endswith(".en.md") and p not in post_paths):
        stale = path in changed_content and english(path) not in changed_content
        translate_file(path, os.environ.get("BLOG_AGY"), model, force=stale)
    for path in changed(base, "content/posts"):
        if path.name.endswith(".en.md") and not path.name.startswith("_index."):
            normalize_post(path)
    for path in changed(base, "static/images"):
        if path.suffix.lower() in {".png", ".jpg", ".jpeg"}:
            optimize(path)
    os.environ["BLOG_BASE"] = base
    validate()


def empty_tree():
    return subprocess.check_output(["git", "hash-object", "-w", "-t", "tree", "--stdin"],
                                   input=b"").decode().strip()


def publish():
    if git("branch", "--show-current") != "source":
        raise SystemExit("Switch to source before publishing.")
    head = git("rev-parse", "HEAD")
    remote = git("config", "--get", "--default", "origin", "branch.source.remote")
    advertised = git("ls-remote", "--heads", remote, "refs/heads/source")
    if advertised:
        git("fetch", "--no-tags", remote, "refs/heads/source")
        base = git("rev-parse", "FETCH_HEAD")
        subprocess.run(["git", "merge-base", "--is-ancestor", base, head], check=True)
    else:
        base = empty_tree()
    with snapshot(head):
        prepare(base)
        git("add", "--", "content", "static/images", "data/profile.yaml")
        if git("diff", "--cached", "--name-only"):
            git("commit", "-m", "Prepare blog content for publication")
        prepared = git("rev-parse", "HEAD")
        if prepared != head:
            print(f"Prepared {prepared}", flush=True)
    if git("branch", "--show-current") != "source" or git("rev-parse", "HEAD") != head:
        raise SystemExit(f"Source changed during preparation; inspect {prepared} and retry.")
    if prepared != head:
        git("merge", "--ff-only", prepared)
    subprocess.run(["git", "push", remote, f"{prepared}:refs/heads/source"], check=True)


if __name__ == "__main__":
    argparse.ArgumentParser(description=__doc__).parse_args()
    os.chdir(git("rev-parse", "--show-toplevel"))
    publish()
