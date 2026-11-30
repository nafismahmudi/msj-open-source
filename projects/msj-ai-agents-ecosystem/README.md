# MSJ AI Agents Ecosystem

**Status:** Foundation / early development  
**Owner:** MSJ Group  
**Project steward:** Asep Nafis Mahmudi

MSJ AI Agents Ecosystem is an original software foundation for defining, cataloging, validating, and eventually orchestrating AI agents under consistent contracts and governance.

This repository is an independently authored foundation. It is not a fork, mirror, or rebranding of the external `500 AI Agents Projects` repository. That project remains a research reference recorded in MSJ GitHub Vault.

## Initial capabilities

- Typed agent manifest and metadata model
- Local YAML/JSON agent registry
- Validation for required metadata and unique agent IDs
- A small Python API and command-line interface
- Tests and contribution guidance

## Repository layout

```text
projects/msj-ai-agents-ecosystem/
├── docs/
├── examples/
├── src/msj_agents/
├── tests/
├── LICENSE
├── pyproject.toml
└── README.md
```

## Quick start

Requires Python 3.11 or newer.

```bash
cd projects/msj-ai-agents-ecosystem
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -e ".[dev]"
msj-agents validate examples/agents.yaml
msj-agents list examples/agents.yaml
pytest
```

## Current scope and limitations

This is a foundation, not a production multi-agent runtime. It does not yet provide model execution, tool permissions, secrets management, sandboxing, scheduling, distributed workers, or a web dashboard. Those capabilities require separate design, implementation, and security review.

## License

Original project files are provided under the MIT License. See [LICENSE](LICENSE). Third-party dependencies retain their own licenses. Copyright and ownership statements apply only to work whose rights are held by the named rights holders.
