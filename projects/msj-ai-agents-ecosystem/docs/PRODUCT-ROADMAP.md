# Product Roadmap

## North-star outcome

An MSJ-owned AI agent knowledge and implementation ecosystem with breadth comparable to the research reference, but independently authored code, documentation, UI, and tests.

## Workstreams

### A. Catalog and knowledge base
- [x] Define source-scope distinction: curated 500+ reference entries vs 21 runnable upstream examples.
- [x] Record the 21-directory upstream implementation inventory.
- [ ] Build an original normalized use-case catalog with source provenance.
- [ ] Populate and verify 100 distinct entries.
- [ ] Expand to 250 distinct entries.
- [ ] Expand to 500+ distinct entries; count only complete records.

### B. Agent implementations
- [x] Define manifest and local registry foundation.
- [ ] Define capability, input/output, tool, permission, risk and evaluation contracts.
- [ ] Implement first original agent with tests and deterministic mock mode.
- [ ] Implement initial 20-agent portfolio across multiple domains.
- [ ] Expand implementations based on prioritization and validation.

### C. Frameworks and integrations
- [ ] Framework adapter contract.
- [ ] LangGraph integration.
- [ ] CrewAI integration.
- [ ] AutoGen compatibility research.
- [ ] Agno integration.
- [ ] LlamaIndex integration.
- [ ] MCP tool-server integration.

### D. Learning and developer resources
- [ ] Original framework comparison guide.
- [ ] Original beginner-to-advanced learning paths.
- [ ] Original CrewAI/MCP course with three or more lessons.
- [ ] Agent templates and local development scripts.

### E. Web atlas
- [ ] React/Vite or selected web stack decision.
- [ ] Searchable catalog.
- [ ] Framework, industry, capability, risk and maturity filters.
- [ ] Agent profile and implementation status pages.
- [ ] Course and tutorial navigation.
- [ ] Provenance and license indicators.

### F. Quality, security and release
- [x] Basic manifest validation and unit test workflow.
- [ ] CI coverage for all packages and web application.
- [ ] Dependency pinning and software bill of materials.
- [ ] License compatibility checks.
- [ ] Secret scanning and static analysis.
- [ ] Agent-specific safety and permission tests.
- [ ] Reproducible release process.

## Delivery rules

- A catalog entry is not an implementation.
- A specification is not a tested agent.
- A passing unit test is not a security audit.
- A planned feature is not a delivered feature.
- Every status must be supported by a repository artifact or test result.
