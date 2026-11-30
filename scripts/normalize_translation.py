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


if __name__ == "__main__":
    sys.stdout.write(normalize_translation(sys.stdin.read()))
