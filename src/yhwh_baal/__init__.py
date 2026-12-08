"""Baal uses the framed layout of the native YHWH workspace."""

import os
from pathlib import Path
import shutil
import sys

from yhwh_shaddai import run


def main() -> int:
    return run("baal")


def fonts() -> None:
    bash = shutil.which("bash")
    if not bash:
        sys.exit("shaddai-fonts: install Bash to use the console font browser.")
    helper = Path(__file__).with_name("shaddai-fonts")
    os.execv(bash, [bash, str(helper), *sys.argv[1:]])
