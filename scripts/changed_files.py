"""Select committed, modified and new files since the last published revision."""

import os
import subprocess
from pathlib import Path


def changed(base, folder):
    def names(*args):
        raw = subprocess.check_output(["git", *args, "--", folder])
        return {Path(os.fsdecode(name)) for name in raw.split(b"\0") if name}

    paths = names("diff", "--name-only", "-z", "--diff-filter=ACMRT", base)
    paths.update(names("ls-files", "--others", "--exclude-standard", "-z"))
    return sorted(p for p in paths if p.is_file() and not p.is_symlink())
