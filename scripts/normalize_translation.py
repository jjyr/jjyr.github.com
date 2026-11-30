# /// script
# dependencies = ["pyyaml>=6"]
# ///
"""Normalize punctuation in translated prose before publishing it."""

import re
import sys


# Keep literal Markdown content and link targets byte-for-byte.
_PROTECTED = re.compile(
    r"^ {0,3}(?P<marker>(?P<char>[`~])(?P=char){2,})[^\n]*\n"
    r".*?(?:^ {0,3}(?P=marker)(?P=char)*[ \t]*$|\Z)"
    r"|^(?: {4}|\t)[^\n]*"
    r"|(?P<ticks>`+)(?!`).*?(?<!`)(?P=ticks)(?!`)"
    r"|\]\((?:\\.|[^()\\]|\((?:\\.|[^()\\])*\))*\)"
    r"|^ {0,3}\[[^\]\n]+\]:[^\n]*"
    r"|<[^>\n]+>"
    r"|https?://[^\s<>]+",
    re.MULTILINE | re.DOTALL,
)


def normalize_translation(text: str) -> str:
    if "—" not in text:
        return text

    parts = []
    start = 0
    for literal in _PROTECTED.finditer(text):
        parts.append(text[start:literal.start()].replace("—", "-"))
        parts.append(literal.group())
        start = literal.end()
    parts.append(text[start:].replace("—", "-"))
    return "".join(parts)


def normalize_post(path):
    from post_files import Post

    post = Post(path)
    for field in ("title", "description"):
        if post.fields.get(field):
            post.set(field, normalize_translation(post.fields[field]))
    post.body = normalize_translation(post.body)
    post.save()


if __name__ == "__main__":
    import argparse
    from pathlib import Path
    from changed_files import changed

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="*", type=Path)
    parser.add_argument("--since", help="process changed English articles since this Git revision")
    parser.add_argument("--force", action="store_true", help="ignore change selection")
    args = parser.parse_args()
    if not args.files and not args.since and not args.force:
        sys.stdout.write(normalize_translation(sys.stdin.read()))
    else:
        if args.force:
            paths = args.files or Path("content/posts").rglob("*.en.md")
        elif args.files and not args.since:
            paths = args.files
        else:
            paths = changed(args.since or "HEAD", "content/posts")
            if args.files:
                paths = set(paths).intersection(args.files)
        for path in sorted(paths):
            if path.name.endswith(".en.md") and not path.name.startswith("_index."):
                normalize_post(path)
