import os
import re
import shlex
import subprocess
import sys
from pathlib import Path


def test_readme_tool_install(tmp_path):
    readme = (Path(__file__).resolve().parents[1] / "README.md").read_text()
    command = re.search(r'^uv tool install .+$', readme, re.MULTILINE)
    assert command is not None, "README must document a uv tool install command"

    env = os.environ.copy()
    env.update(
        UV_TOOL_DIR=str(tmp_path / "tools"),
        UV_TOOL_BIN_DIR=str(tmp_path / "bin"),
        UV_CACHE_DIR=str(tmp_path / "cache"),
        UV_PYTHON=sys._base_executable,
    )
    subprocess.run(shlex.split(command.group()), env=env, check=True)

    result = subprocess.run(
        [str(tmp_path / "bin" / "cbr2cbz"), "--help"],
        env=env,
        check=True,
        capture_output=True,
        text=True,
    )
    assert "Usage:" in result.stdout
