"""Load and validate a local YAML agent registry."""

from pathlib import Path
from typing import Any

import yaml

from msj_agents.models import AgentManifest


def load_registry(path: str | Path) -> list[AgentManifest]:
    """Load agent manifests from YAML and reject malformed or duplicate IDs."""
    source = Path(path)
    raw: Any = yaml.safe_load(source.read_text(encoding="utf-8"))
    if not isinstance(raw, dict) or not isinstance(raw.get("agents"), list):
        raise ValueError("Registry must contain an 'agents' list")

    agents = [AgentManifest.from_mapping(item) for item in raw["agents"]]
    ids = [agent.id for agent in agents]
    if len(ids) != len(set(ids)):
        raise ValueError("Agent IDs must be unique")
    return agents
