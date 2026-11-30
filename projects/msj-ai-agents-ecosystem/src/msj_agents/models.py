"""Typed metadata contracts for MSJ agent definitions."""

from dataclasses import dataclass, field
from typing import Any


@dataclass(frozen=True)
class AgentManifest:
    """A declarative description of an agent; it does not grant execution authority."""

    id: str
    name: str
    description: str
    version: str
    entrypoint: str
    capabilities: tuple[str, ...] = ()
    required_env: tuple[str, ...] = ()
    permissions: tuple[str, ...] = ()
    metadata: dict[str, Any] = field(default_factory=dict)

    @classmethod
    def from_mapping(cls, data: dict[str, Any]) -> "AgentManifest":
        required = ("id", "name", "description", "version", "entrypoint")
        missing = [key for key in required if not data.get(key)]
        if missing:
            raise ValueError(f"Missing required manifest fields: {', '.join(missing)}")
        return cls(
            id=str(data["id"]),
            name=str(data["name"]),
            description=str(data["description"]),
            version=str(data["version"]),
            entrypoint=str(data["entrypoint"]),
            capabilities=tuple(data.get("capabilities", ())),
            required_env=tuple(data.get("required_env", ())),
            permissions=tuple(data.get("permissions", ())),
            metadata=dict(data.get("metadata", {})),
        )
