"""Data and services shared by the Unix workspace renderers."""

from functools import lru_cache
import json
import os
from pathlib import Path
import shutil
import subprocess

from yhwh_shaddai import RUNTIME


DEFAULTS = Path(__file__).parent / "defaults"
VALUES = json.loads((DEFAULTS / "workspace.json").read_text())
PANELS = json.loads((DEFAULTS / "panels.json").read_text())
SETTINGS = json.loads((DEFAULTS / "settings.json").read_text())
UNIX_BASICS = json.loads((DEFAULTS / "unix-basics.json").read_text())


def runtime_root():
    return Path(os.environ.get("YHWH_RUNTIME_ROOT") or RUNTIME)


@lru_cache(maxsize=1)
def runtime():
    node = shutil.which(os.environ.get("YHWH_NODE") or "node")
    if not node:
        return None
    script = runtime_root() / "src/tools/shaddai.cjs"
    if not script.is_file():
        if directory := os.environ.get("YHWH_EL_SOURCE"):
            script = Path(directory) / "src/tools/shaddai.cjs"
        elif launcher := shutil.which("yhwh-el"):
            try:
                result = subprocess.run([launcher, "--runtime-root"], capture_output=True, text=True,
                                        check=True, timeout=120)
                script = Path(result.stdout.strip()) / "src/tools/shaddai.cjs"
            except (OSError, subprocess.SubprocessError):
                return None
    return (node, str(script)) if script.is_file() else None


def call(command, *args, cwd=None, data=None, env=None):
    result = subprocess.run([*command, *map(str, args)], cwd=cwd, input=data,
                            stdin=subprocess.DEVNULL if data is None else None, capture_output=True, timeout=30, env=env)
    if result.returncode:
        raise ValueError(result.stderr.decode(errors="replace").strip() or "YHWH workspace service failed.")
    return json.loads(result.stdout)
