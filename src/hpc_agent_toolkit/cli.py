"""Human and agent-friendly JSON CLI."""
import argparse
import json

from . import __version__
from .demo import plan, run


def main() -> None:
    parser = argparse.ArgumentParser(prog="hpc-agent", description="Offline HPC research toolkit preview")
    parser.add_argument("--version", action="version", version=__version__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("plan", help="Inspect synthetic task plan (no writes)")
    commands.add_parser("demo", help="Run bounded local synthetic interruption/recovery demo")
    args = parser.parse_args()
    print(json.dumps(plan() if args.command == "plan" else run(), indent=2, sort_keys=True))
