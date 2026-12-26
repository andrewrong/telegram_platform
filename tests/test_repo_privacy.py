"""Privacy rules for the files under version control, and for the example environment file."""

import re
import shutil
import subprocess
from pathlib import Path

import pytest

from src.config.settings import Settings

ROOT = Path(__file__).resolve().parents[1]
CHAT_ID = re.compile(rb"-100([0-9]{9,})")


def test_tracked_files_have_no_hardcoded_chat_ids() -> None:
    # covers: A1
    # A missing or failing git raises here: the scan must never be skipped.
    listing = subprocess.run(
        ["git", "ls-files", "-z"], cwd=ROOT, check=True, capture_output=True
    ).stdout
    names = [name for name in listing.decode("utf-8").split("\0") if name]
    assert names

    hits = [
        f"{name}:{number}"
        for name in names
        for number, line in enumerate((ROOT / name).read_bytes().split(b"\n"), start=1)
        if any(match.group(1).strip(b"0") for match in CHAT_ID.finditer(line))
    ]

    # Report locations only, so a failure never prints an id.
    assert not hits, "hardcoded chat ids at: " + ", ".join(hits)


def test_env_example_copy_loads_without_ingredient_channel(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # covers: A2
    for name in Settings.model_fields:
        monkeypatch.delenv(name, raising=False)
        monkeypatch.delenv(name.upper(), raising=False)
    shutil.copyfile(ROOT / ".env.example", tmp_path / ".env")
    monkeypatch.chdir(tmp_path)

    settings = Settings()

    assert settings.ingredient_analysis_channel_id is None
