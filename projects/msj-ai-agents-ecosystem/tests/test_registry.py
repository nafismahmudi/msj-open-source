from pathlib import Path

import pytest

from msj_agents.models import AgentManifest
from msj_agents.registry import load_registry


EXAMPLE = Path(__file__).parents[1] / "examples" / "agents.yaml"


def test_load_example_registry():
    agents = load_registry(EXAMPLE)
    assert len(agents) == 1
    assert agents[0].id == "msj.example.knowledge-assistant"
    assert agents[0].permissions == ("documents.read",)


def test_manifest_requires_core_fields():
    with pytest.raises(ValueError, match="Missing required"):
        AgentManifest.from_mapping({"id": "incomplete"})


def test_registry_rejects_duplicate_ids(tmp_path):
    path = tmp_path / "duplicate.yaml"
    path.write_text(
        "agents:\n"
        "  - {id: same, name: One, description: First, version: '1', entrypoint: a:b}\n"
        "  - {id: same, name: Two, description: Second, version: '1', entrypoint: c:d}\n",
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="unique"):
        load_registry(path)
