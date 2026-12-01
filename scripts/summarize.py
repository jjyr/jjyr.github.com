# /// script
# dependencies = ["pyyaml>=6"]
# ///
"""Fill missing Chinese post descriptions without changing the article body."""

import argparse
import os
from pathlib import Path

from post_files import Post, originals
from translate import call_agy, configured_model, find_agy_binary


def summarize(path, model=None, force=False):
    post = Post(path)
    if not force and (post.fields.get("description") or "").strip():
        return
    prompt = (
        "为以下博客文章写一至两句简明的中文搜索摘要（控制在 60 到 80 个汉字左右），概括作者的具体观点。"
        "只输出纯文本摘要，勿添加前言、引号、Markdown 或正文没有的信息。\n\n"
        + post.fields["title"] + "\n\n" + post.body
    )
    result = call_agy(prompt, find_agy_binary(os.getenv("BLOG_AGY")), model)
    post.set("description", " ".join(result.split()))
    post.save()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="*", type=Path)
    parser.add_argument("--force", action="store_true")
    parser.add_argument("--model", default=configured_model())
    args = parser.parse_args()
    for path in args.files or originals():
        if path.name.endswith(".en.md"):
            parser.error("expected Chinese originals")
        summarize(path, args.model, args.force)
