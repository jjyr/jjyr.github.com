#!/usr/bin/env python3
# /// script
# requires-python = ">=3.9"
# dependencies = [
#     "pyyaml>=6.0",
# ]
# ///
"""
Translate Chinese Markdown content files into English (.en.md) using the agy CLI.
Translate titles, textual body content, and missing descriptions.
Preserves YAML metadata (dates, drafts, build flags), code blocks, inline code, and URLs.
"""

from __future__ import annotations

import argparse
import os
import re
import shutil
import subprocess
import tempfile
from pathlib import Path
from post_files import Post, english

from normalize_translation import normalize_translation

DEFAULT_TIMEOUT_SECONDS = int(os.getenv("BLOG_AGY_TIMEOUT", "300"))


def find_agy_binary(custom_path: str | None = None) -> str:
    if custom_path:
        return str(Path(custom_path).resolve(strict=True))

    which_agy = shutil.which("agy")
    if which_agy:
        return which_agy

    for candidate in ["/opt/homebrew/bin/agy", "/usr/local/bin/agy"]:
        if os.path.exists(candidate):
            return candidate

    raise RuntimeError("agy binary not found. Please ensure agy CLI is installed and in PATH.")


def configured_model():
    value = subprocess.run(["git", "config", "--get", "blog.model"], text=True, capture_output=True)
    return os.getenv("BLOG_AI_MODEL") or value.stdout.strip() or None


def call_agy(prompt: str, agy_path: str, model: str | None = None, timeout: int = DEFAULT_TIMEOUT_SECONDS) -> str:
    cmd = [agy_path, "--disable-slash-commands", "-p", prompt]
    if model:
        cmd.extend(["--model", model])

    with tempfile.TemporaryDirectory() as workspace:
        try:
            res = subprocess.run(cmd, capture_output=True, text=True, cwd=workspace, timeout=timeout)
        except subprocess.TimeoutExpired as exc:
            raise RuntimeError(f"agy CLI timed out after {timeout}s") from exc
    if res.returncode != 0:
        raise RuntimeError(f"agy CLI failed with code {res.returncode}:\n{res.stderr}\n{res.stdout}")

    if not res.stdout.strip():
        raise RuntimeError("agy returned an empty response")
    return res.stdout.strip()


def strip_markdown_fence(text: str) -> str:
    text = text.strip()
    # Only strip an outer ```markdown / ```md wrapper (or a single wrapping fence with no inner fences).
    lines = text.splitlines()
    if len(lines) >= 2 and lines[0].startswith("```") and lines[-1].strip() == "```":
        lang = lines[0][3:].strip().lower()
        inner_lines = lines[1:-1]
        if lang in ("markdown", "md") or not any(line.lstrip().startswith("```") for line in inner_lines):
            return "\n".join(inner_lines).strip()
    return text


def _extract_tag(raw: str, tag: str) -> str:
    match = re.search(rf"<{tag}>(.*?)</{tag}>", raw, re.DOTALL)
    if not match:
        raise RuntimeError(f"Translation response missing <{tag}>...</{tag}> block:\n{raw[:500]}")
    return match.group(1).strip()


def translate_article(
    title: str | None,
    description: str | None,
    body: str,
    agy_path: str,
    model: str | None = None,
) -> tuple[str | None, str | None, str]:
    sections: list[str] = []
    expected_tags: list[str] = []
    if title:
        sections.append(f"<source_title>\n{title}\n</source_title>")
        expected_tags.append("<translated_title>...</translated_title>")
    if description:
        sections.append(f"<source_description>\n{description}\n</source_description>")
        expected_tags.append("<translated_description>...</translated_description>")
    if body.strip():
        sections.append(f"<source_body>\n{body.strip()}\n</source_body>")
        expected_tags.append("<translated_body>...</translated_body>")

    if not sections:
        return None, None, ""

    prompt = (
        "You are a technical translator.\n"
        "Translate the following Chinese blog post into natural, idiomatic English as a coherent whole "
        "so terminology stays consistent across the title, description, and body.\n\n"
        "RULES:\n"
        "1. Preserve the author's tone, voice, and concise personal-blog style.\n"
        "2. Stay strictly faithful to the original meaning; do not add, omit, or embellish ideas.\n"
        "3. Keep proper nouns, project names, and existing English technical terms as written; if the title is already in English, keep it unchanged.\n"
        "4. For well-known quotes or wordplay, use the standard English wording and preserve the pun.\n"
        "5. DO NOT translate code blocks (```...```) or inline code (`...`). Keep code, ASCII diagrams, and commands untouched.\n"
        "6. For Markdown links [text](url), translate only the link text and never modify the URL, HTML tags, image paths, or Markdown structure.\n"
        "7. Avoid em dashes (—); use commas, parentheses, or spaced hyphens ( - ) instead.\n"
        "8. Keep <translated_description> concise (ideally under 155 characters) for search engine snippets.\n"
        "9. Output ONLY the following XML blocks in order, with no preamble, commentary, or outer code fence:\n"
        + "\n".join(f"   - {tag}" for tag in expected_tags)
        + "\n\n"
        + "\n\n".join(sections)
    )

    raw_res = call_agy(prompt, agy_path, model)
    out_title = None
    out_description = None
    out_body = ""
    if title:
        out_title = _extract_tag(raw_res, "translated_title").strip('"`\' \n\r')
    if description:
        out_description = " ".join(_extract_tag(raw_res, "translated_description").split())
    if body.strip():
        out_body = strip_markdown_fence(_extract_tag(raw_res, "translated_body"))
    return out_title, out_description, out_body


def translate_file(path: Path, agy_path=None, model=None, force=False, summary_only=False):
    if path.name.endswith(".en.md"):
        return
    source = Post(path)
    target = english(path)
    new_body = not summary_only and (force or not target.exists())
    if summary_only and not target.exists():
        raise ValueError(f"{target}: translate the article before its description")
    output = Post(target) if target.exists() else Post(path)
    meta_changed = output.sync_from(source, ("date", "draft"))
    description = (source.fields.get("description") or "").strip()
    translate_description = bool(description) and (
        not target.exists()
        or not (output.fields.get("description") or "").strip()
        or force
    )
    if not new_body and not translate_description:
        if meta_changed:
            output.save(target)
        return
    binary = find_agy_binary(agy_path)
    if new_body:
        if not model and not path.name.startswith("_index"):
            raise ValueError("Set BLOG_AI_MODEL or pass --model to credit the translation")
        src_title = str(source.fields["title"]) if source.fields.get("title") else None
        src_desc = description if translate_description else None
        out_title, out_desc, out_body = translate_article(src_title, src_desc, source.body, binary, model)
        if out_title is not None:
            output.set("title", normalize_translation(out_title))
        if out_desc is not None:
            output.set("description", normalize_translation(out_desc))
        output.body = "\n" + normalize_translation(out_body) + "\n" if out_body else "\n"
        if model:
            output.set("translation_model", model)
    elif translate_description:
        prompt = (
            "Translate this Chinese article summary into concise English (ideally under 155 characters for search snippets). "
            "Use plain text only, without quotes or em dashes (—).\n\n" + description
        )
        summary = " ".join(call_agy(prompt, binary, model).split())
        output.set("description", normalize_translation(summary))
    output.save(target)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="*", type=Path)
    parser.add_argument("--missing", action="store_true", help="Fill missing translations and descriptions")
    parser.add_argument("--summary-only", action="store_true")
    parser.add_argument("--force", action="store_true")
    parser.add_argument("--model", default=configured_model())
    parser.add_argument("--agy-path", default=os.getenv("BLOG_AGY"))
    args = parser.parse_args()
    if not args.files and not args.missing:
        parser.error("supply files or --missing")
    paths = args.files or sorted(p for p in Path("content").rglob("*.md") if not p.name.endswith(".en.md"))
    for path in paths:
        translate_file(path, args.agy_path, args.model, args.force, args.summary_only)


if __name__ == "__main__":
    main()
