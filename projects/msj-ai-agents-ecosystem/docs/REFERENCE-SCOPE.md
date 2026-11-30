# Reference Scope and Completeness Map

## Primary reference

- Repository: https://github.com/ashishpatel26/500-AI-Agents-Projects
- Website: https://ashishpatel26.github.io/500-AI-Agents-Projects/
- Owner: Ashish Patel and upstream contributors
- Reference branch inspected: `main`
- Pinned source snapshot inspected: `e48f78ccf182746d4f01e2093fe2ccd884269656`
- Research record: https://github.com/nafismahmudi/msj-github-vault/tree/main/catalog/500-ai-agents-projects

## What the source actually contains

The source README describes a curated collection of 500+ AI agent projects/use cases and provides framework- and industry-oriented navigation.

The repository tree separately contains:
- `agents/`: 21 runnable example directories (01–21); source `agents/README.md` tabulates 01–20 and the tree additionally contains 21 PII Sanitization Agent.
- `crewai_mcp_course/`: 3 lessons for CrewAI with FastMCP server integration.
- `web/`: React + Vite atlas application, with README-driven use-case parsing and agent/course file discovery.
- `scripts/`: star-history generation script.
- `images/`: 3 main diagrams plus star-history SVG.
- root documentation and GitHub workflows: contribution, security, code of conduct, CI and repository maintenance.

**Do not conflate the 500+ curated use-case/project references with the 21 runnable agent examples.** MSJ catalog records will label each item as `reference`, `specification`, `implementation`, `tutorial`, or `integration`.

## Source agent inventory (21 directories)

| # | Upstream example | Framework | Domain |
|---:|---|---|---|
| 01 | Web Research Agent | LangGraph | General research |
| 02 | Code Review Agent | LangChain | Software development |
| 03 | PDF Q&A Agent | LlamaIndex | Research/documents |
| 04 | SQL Query Agent | LangChain | Data |
| 05 | Email Drafting Agent | CrewAI | Communication |
| 06 | News Summarizer Agent | LangChain | Media |
| 07 | GitHub Issue Triager | LangGraph | DevOps |
| 08 | Data Analysis Agent | LangChain | Analytics |
| 09 | Resume Parser Agent | LangChain | Human resources |
| 10 | Meeting Notes Agent | LangChain | Productivity |
| 11 | Stock Research Agent | LangChain | Finance |
| 12 | Travel Planner Agent | CrewAI | Travel |
| 13 | Customer Support Agent | LangGraph | Customer service |
| 14 | Social Media Content Agent | CrewAI | Marketing |
| 15 | Unit Test Generator Agent | LangChain | Software development |
| 16 | Documentation Writer Agent | LangChain | Software development |
| 17 | Recipe Recommendation Agent | LangChain | Food |
| 18 | Job Application Agent | CrewAI | Human resources |
| 19 | Competitive Analysis Agent | LangGraph | Business |
| 20 | Multi-Agent Debate System | LangChain | Research |
| 21 | PII Sanitization Agent | Inspect source metadata/code separately | Privacy/compliance |

This table records upstream examples for coverage planning only. It does not claim that MSJ has implemented these agents.

## Frameworks explicitly compared in the source README

- LangGraph
- CrewAI
- AutoGen
- Agno
- LlamaIndex

Other framework mentions and integrations should be cataloged only after source-level verification.

## Industry/use-case areas explicitly named in source material

Healthcare, finance, education, cybersecurity, retail, customer service, transportation, manufacturing, real estate, agriculture, energy, entertainment, legal, human resources, hospitality/travel, gaming, e-commerce, supply chain, software development, privacy/compliance, data/analytics, communication, productivity, media, and research.

## Course coverage

The source course contains three lessons:
1. Setting up CrewAI with MCP server access.
2. Integrating an MCP server with CrewAI.
3. Advanced CrewAI patterns with MCP server.

MSJ must author its own lessons, examples, exercises, and code. This source outline is a coverage reference, not content to copy.

## Web atlas capabilities observed

The source web app uses React + Vite and parses README tables into use-case records. It discovers agent and course files to present searchable/browsable content. MSJ's atlas target should support:
- browse and search;
- framework and industry filters;
- agent detail pages;
- code/documentation views;
- course/lesson navigation;
- source/provenance labels;
- maturity and verification status.

## Completeness controls

Every MSJ catalog record must have:
- stable ID;
- title and summary authored by MSJ;
- record type;
- domain/industry and framework tags where verified;
- maturity status;
- implementation status;
- provenance note;
- license/dependency review state;
- tests/evidence when marked verified.

A total such as 500+ may only be reported after the actual number of distinct records is computed from the catalog. Planned placeholders do not count as completed entries.
