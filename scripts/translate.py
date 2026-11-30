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
import shutil
import subprocess
import tempfile
from pathlib import Path
from post_files import Post, english

from normalize_translation import normalize_translation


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


def call_agy(prompt: str, agy_path: str, model: str | None = None) -> str:
    cmd = [agy_path, "--disable-slash-commands", "-p", prompt]
    if model:
        cmd.extend(["--model", model])

    with tempfile.TemporaryDirectory() as workspace:
        res = subprocess.run(cmd, capture_output=True, text=True, cwd=workspace)
    if res.returncode != 0:
        raise RuntimeError(f"agy CLI failed with code {res.returncode}:\n{res.stderr}\n{res.stdout}")

    if not res.stdout.strip():
        raise RuntimeError("agy returned an empty response")
    return res.stdout.strip()


def strip_markdown_fence(text: str) -> str:
    text = text.strip()
    # If the LLM wrapped the entire response in ```markdown ... ``` or ``` ... ```
    if text.startswith("```"):
        first_line_end = text.find("\n")
        if first_line_end != -1 and text.endswith("```"):
            inner = text[first_line_end + 1 : -3].strip()
            return inner
    return text


def translate_title(title: str, agy_path: str, model: str | None = None) -> str:
    prompt = (
        "Translate the following blog post title from Chinese to English.\n"
        "Output ONLY the translated title text. Do not include quotes, markdown formatting, or explanations.\n\n"
        f"Title: {title}"
    )
    translated = call_agy(prompt, agy_path, model)
    # Strip any extra quotes or backticks
    translated = translated.strip('"`\' \n\r')
    return translated


def translate_body(body: str, agy_path: str, model: str | None = None) -> str:
    if not body.strip():
        return ""

    prompt = (
        "You are a professional technical translator and writer.\n"
        "Translate the following Markdown content from Chinese to English.\n\n"
        "CRITICAL RULES:\n"
        "1. Translate all Chinese prose, headings, and explanations accurately and idiomatically into English.\n"
        "2. DO NOT translate code blocks (```...```) or inline code (`...`). Keep code and commands completely untouched.\n"
        "3. For Markdown links [text](url), translate the link text, but DO NOT modify the URL.\n"
        "4. DO NOT translate HTML tags, image paths, or markdown formatting.\n"
        "5. Output ONLY the translated Markdown. Do not include any greeting, preamble, commentary, or outer markdown wrapper around the entire document.\n\n"
        "Content:\n"
        f"{body}"
    )
    raw_res = call_agy(prompt, agy_path, model)
    return strip_markdown_fence(raw_res)


def translate_file(path: Path, agy_path=None, model=None, force=False, summary_only=False):
    if path.name.endswith(".en.md"):
        return
    source = Post(path)
    target = english(path)
    new_body = not summary_only and (force or not target.exists())
    if summary_only and not target.exists():
        raise ValueError(f"{target}: translate the article before its description")
    output = Post(target) if target.exists() else Post(path)
    description = (source.fields.get("description") or "").strip()
    translate_description = description and (
        not target.exists() or not (output.fields.get("description") or "").strip()
        or (force and summary_only)
    )
    if not new_body and not translate_description:
        return
    binary = find_agy_binary(agy_path)
    if new_body:
        if not model and not path.name.startswith("_index"):
            raise ValueError("Set BLOG_AI_MODEL or pass --model to credit the translation")
        if source.fields.get("title"):
            title = translate_title(str(source.fields["title"]), binary, model)
            output.set("title", normalize_translation(title))
        body = translate_body(source.body, binary, model)
        output.body = "\n" + normalize_translation(body) + "\n"
        if model:
            output.set("translation_model", model)
    if translate_description:
        prompt = "Translate this Chinese article summary into English. Return only its plain text.\n\n" + description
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
