#!/usr/bin/env python3
"""Small helper CLI for first-time open-source contributions."""

import argparse


def main():
    parser = argparse.ArgumentParser(description="Open-source contribution helpers.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("steps", help="Print a contribution checklist.")

    branch_parser = subparsers.add_parser("branch", help="Print fork sync and branch commands.")
    branch_parser.add_argument("slug", help="Short feature branch name.")

    title_parser = subparsers.add_parser("pr-title", help="Format a Conventional Commits PR title.")
    title_parser.add_argument("summary", nargs="+", help="Summary of the change.")

    args = parser.parse_args()

    if args.command == "steps":
        print("""First contribution checklist:
[ ] Find a project and read its contribution guide
[ ] Check open issues and choose a suitable task
[ ] Fork the repository and clone your fork
[ ] Create a focused branch and make your changes
[ ] Run tests and update documentation as needed
[ ] Commit your changes and open a pull request
[ ] Respond to review feedback""")
    elif args.command == "branch":
        print("git fetch upstream")
        print("git checkout main")
        print("git merge upstream/main")
        print("git push origin main")
        print(f"git checkout -b feature/{args.slug}")
    else:
        print(f"feat: {' '.join(args.summary)}")


if __name__ == "__main__":
    main()
