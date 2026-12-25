"""docker-compose.yml reads the deploy tool's variables under their KEEPER_ names."""

import re
from pathlib import Path

COMPOSE = Path(__file__).resolve().parents[1] / "docker-compose.yml"


def test_compose_reads_keeper_variables_with_the_same_defaults() -> None:
    # covers: A2
    text = COMPOSE.read_text(encoding="utf-8")
    expressions = re.findall(r"\$\{((?:KEEPER|CREW)_[^}]*)\}", text)

    assert expressions == [
        "KEEPER_IMAGE:-telegram-asr-bot:latest",
        "KEEPER_SECRETS:-.",
        "KEEPER_SECRETS:+telegram_platform",
        "KEEPER_SERVICE_DIR:-.",
        "KEEPER_SERVICE_DIR:-.",
    ]
