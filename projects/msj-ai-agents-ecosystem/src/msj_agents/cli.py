"""Command-line interface for inspecting the MSJ agent registry."""

import argparse
import sys

from msj_agents.registry import load_registry


def main() -> int:
    parser = argparse.ArgumentParser(prog="msj-agents")
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("list", "validate"):
        command = sub.add_parser(name)
        command.add_argument("registry", help="Path to YAML registry")
    args = parser.parse_args()

    try:
        agents = load_registry(args.registry)
    except (OSError, ValueError) as exc:
        print(f"Registry error: {exc}", file=sys.stderr)
        return 1

    if args.command == "list":
        for agent in agents:
            print(f"{agent.id}\t{agent.name}\t{agent.version}")
    else:
        print(f"Valid registry: {len(agents)} agent(s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
