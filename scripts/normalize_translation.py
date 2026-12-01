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


_EM_DASH = re.compile(r"([ \t]*)—+([ \t]*)")


def _replace_em_dashes(full_text: str, seg_start: int, seg_end: int) -> str:
    segment = full_text[seg_start:seg_end]
    if "—" not in segment:
        return segment

    def repl(match: re.Match[str]) -> str:
        before_space, after_space = match.group(1), match.group(2)
        abs_start = seg_start + match.start()
        abs_end = seg_start + match.end()
        prev_char = full_text[abs_start - 1] if abs_start > 0 else ""
        next_char = full_text[abs_end] if abs_end < len(full_text) else ""
        trailing = not next_char or next_char in "\r\n)]}\"'.,!?;:"
        left = before_space or ("" if trailing or not prev_char or prev_char in " \t\r\n([{\"'*" else " ")
        right = after_space or ("" if trailing or next_char in " \t" else " ")
        return f"{left}-{right}"

    return _EM_DASH.sub(repl, segment)


def normalize_translation(text: str) -> str:
    if "—" not in text:
        return text

    parts = []
    start = 0
    for literal in _PROTECTED.finditer(text):
        parts.append(_replace_em_dashes(text, start, literal.start()))
        parts.append(literal.group())
        start = literal.end()
    parts.append(_replace_em_dashes(text, start, len(text)))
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
