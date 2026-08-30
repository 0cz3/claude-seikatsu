import argparse

from seikatsu.tools.morning import run as morning


def main() -> None:
    parser = argparse.ArgumentParser(prog="sk")
    subparsers = parser.add_subparsers(dest="command", required=True)
    subparsers.add_parser("morning")

    sources_parser = subparsers.add_parser("sources")
    sources_sub = sources_parser.add_subparsers(dest="sources_command", required=True)
    sources_sub.add_parser("check")

    args = parser.parse_args()
    if args.command == "morning":
        morning.main()
    elif args.command == "sources" and args.sources_command == "check":
        morning.check_sources()
