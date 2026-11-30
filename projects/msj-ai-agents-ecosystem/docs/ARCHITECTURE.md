# Architecture

## Current foundation

The current package separates declarative metadata from registry loading and command-line inspection:

1. `models.py` defines the agent manifest contract.
2. `registry.py` loads YAML using safe parsing and validates required fields and unique IDs.
3. `cli.py` exposes local `list` and `validate` commands.

## Trust boundaries

- A manifest is descriptive metadata, not an executable instruction.
- Listing a permission does not grant that permission.
- No agent code is imported or executed by the registry.
- No secrets are read by the current foundation.
- YAML is loaded with `safe_load`.

## Future modules (not implemented)

Model adapters, tool adapters, execution sandbox, approval service, policy engine, scheduler, event log, web API, and dashboard are future design work. Each must have explicit interfaces and security tests before implementation.
