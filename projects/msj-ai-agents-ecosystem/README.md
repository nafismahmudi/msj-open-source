# MSJ AI Agents Ecosystem

**Status:** Active development — Phase 1: architecture and catalog foundation  
**Steward:** Asep Nafis Mahmudi  
**Organization:** MSJ Group

MSJ AI Agents Ecosystem is an independently designed and implemented ecosystem for discovering, documenting, building, validating, and eventually orchestrating AI agents.

It is intended to reach comparable breadth to the research reference `500+ AI Agent Projects & Use Cases`, while keeping MSJ implementations original and separately licensed.

## Important source-scope distinction

The reference repository's README advertises **500+ curated projects and use cases**. Its `agents/` directory is a separate collection of **21 self-contained runnable agent examples** (the source `agents/README.md` index lists 20, while the source tree contains an additional `21-pii-sanitization-agent`). It also includes a three-lesson CrewAI + FastMCP course and a React/Vite atlas website. These are distinct content types; the 500+ figure must not be represented as 500 runnable implementations.

MSJ will preserve this scope distinction in its own catalog:
- curated use-case and project references;
- independently authored agent specifications and implementations;
- framework guides and comparison;
- industry maps;
- courses and tutorials;
- scripts, integrations, and web atlas.

## Current foundation

- Declarative agent manifest model
- Safe YAML registry loader with required-field and duplicate-ID validation
- CLI commands: `list` and `validate`
- Example registry
- Unit tests and GitHub Actions test workflow
- Reference scope and 21-agent source inventory

## Ecosystem structure

```text
projects/msj-ai-agents-ecosystem/
├── catalog/
│   ├── agents/
│   ├── frameworks/
│   ├── industries/
│   └── use-cases/
├── docs/
├── courses/
├── integrations/
├── scripts/
├── src/msj_agents/
├── tests/
└── web/
```

## Delivery roadmap

1. **Phase 1 — Scope, taxonomy, provenance and catalog foundation.**
2. **Phase 2 — Original agent specifications and first runnable agent implementations.**
3. **Phase 3 — Framework adapters and MCP integrations.**
4. **Phase 4 — Original learning paths, tutorials, scripts and reference guides.**
5. **Phase 5 — Web atlas: browse/search/filter by framework, industry, capability and maturity.**
6. **Phase 6 — Quality gates: automated tests, security review, dependency/license inventory, documentation and release process.**
7. **Phase 7 — Expand toward 500+ curated entries, each with provenance and an explicit status.**

## License and authorship

The project-level MIT license applies only to original MSJ-authored material for which the named rights holders have the necessary rights. Third-party dependencies, referenced repositories, datasets, models, trademarks, and assets remain subject to their own terms. See [LICENSE](LICENSE) and [docs/LICENSING.md](docs/LICENSING.md).

## Current limitations

This is not yet a production agent runtime or a completed 500+ catalog. The current executable code is a metadata registry and validator. Agent execution, model/tool adapters, sandboxing, credential management, scheduling, web dashboard, and broad catalog population are future work and must pass separate design and security gates.
