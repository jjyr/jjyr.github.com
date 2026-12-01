"""Read Hugo YAML front matter and patch individual scalar values in place."""

from __future__ import annotations

import json
import re
import os
import tempfile
from pathlib import Path

import yaml


class Post:
    def __init__(self, path: Path):
        self.path = path
        source = path.read_bytes().decode()
        match = re.match(r"---[ \t]*\r?\n(.*?)^---[ \t]*(?:\r?\n|$)", source, re.S | re.M)
        if not match:
            raise ValueError(f"{path}: expected YAML front matter")
        self.header = match[1]
        self.prefix = source[:match.start(1)]
        self.separator = source[match.end(1):match.end()]
        self.body = source[match.end():]
        self.fields = yaml.safe_load(self.header) or {}

    def raw_scalar(self, key: str) -> str | None:
        node = yaml.compose(self.header)
        for name, old in node.value if node else []:
            if name.value == key:
                return self.header[old.start_mark.index:old.end_mark.index].rstrip("\r\n")
        return None

    def set_raw(self, key: str, scalar: str) -> bool:
        if self.raw_scalar(key) == scalar:
            return False
        newline = "\r\n" if self.prefix.endswith("\r\n") else "\n"
        node = yaml.compose(self.header)
        for name, old in node.value if node else []:
            if name.value == key:
                start, end = old.start_mark.index, old.end_mark.index
                replacement = scalar
                if self.header[start:end].endswith("\n"):
                    replacement += newline
                if start and self.header[start - 1] == ":":
                    replacement = " " + replacement
                self.header = self.header[:start] + replacement + self.header[end:]
                break
        else:
            self.header += f"{key}: {scalar}{newline}"
        self.fields = yaml.safe_load(self.header) or {}
        return True

    def sync_from(self, source: Post, keys: tuple[str, ...] = ("date", "draft")) -> bool:
        changed = False
        for key in keys:
            raw = source.raw_scalar(key)
            if raw is not None and self.set_raw(key, raw):
                changed = True
        return changed

    def set(self, key: str, value: str):
        if self.fields.get(key) == value:
            return
        # JSON strings are valid YAML and safely quote colons, quotes and backslashes.
        self.set_raw(key, json.dumps(value, ensure_ascii=False))

    def save(self, target: Path | None = None):
        target = target or self.path
        data = (self.prefix + self.header + self.separator + self.body).encode()
        if not target.exists() or target.read_bytes() != data:
            with tempfile.NamedTemporaryFile(dir=target.parent, delete=False) as tmp:
                tmp.write(data)
            staged = Path(tmp.name)
            try:
                staged.chmod((target if target.exists() else self.path).stat().st_mode)
                os.replace(staged, target)
            finally:
                staged.unlink(missing_ok=True)


def originals():
    return sorted(p for p in Path("content/posts").rglob("*.md")
                  if p.name != "_index.md" and not p.name.endswith(".en.md"))


def english(path: Path) -> Path:
    return path.with_suffix(".en.md")
