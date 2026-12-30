#!/usr/bin/env python3
"""Compile a film project into scenes, shot lists and prompts, or inspect a folder.

  python3 scripts/film.py compile --project lantern.json --out build/lantern
  python3 scripts/film.py check --project lantern.json --out build/lantern

check and status only read. Every run prints one JSON report, except --help.
Exit 0: compiled or current. Exit 1: needs work. Exit 2: blocked or invalid.
After a compile, files and manifest describe the folder as it now stands, and
source_changed says whether the project differed from the previous manifest.
A null manifest means the run stopped before the folder was examined, and a
null command means the arguments did not parse.
"""
import argparse
import json
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True  # keeps check and status free of cache files

from film_lib import compose, ledger, vocab  # noqa: E402

COMMANDS = ("compile", "check", "status")


class Parser(argparse.ArgumentParser):
    def error(self, message):
        raise ValueError(message)


def parse(argv):
    parser = Parser(prog="film.py", description=__doc__, allow_abbrev=False,
                    formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", choices=COMMANDS)
    parser.add_argument("--project", required=True, metavar="FILE")
    parser.add_argument("--out", required=True, metavar="DIR")
    parser.add_argument("--targets", metavar="FILE")
    parser.add_argument("--target", action="append", metavar="ID")
    parser.add_argument("--repair", action="store_true",
                        help="compile only: replace edited files this tool owns")
    args = parser.parse_args(argv)
    if args.out == "":
        parser.error("--out is empty; name the output folder")
    if args.repair and args.command != "compile":
        parser.error("--repair only applies to compile")
    return args


def run(args, report):
    """Fill the report and return the exit code."""
    project_path = Path(args.project)
    targets_path = Path(args.targets) if args.targets is not None else None
    inputs = [path for path in (project_path, targets_path) if path is not None]
    before = [path.read_bytes() for path in inputs]
    project = vocab.load_project(project_path)
    profiles = vocab.load_targets(targets_path, args.target)
    expected = compose.expect(project, profiles)
    if [path.read_bytes() for path in inputs] != before:
        raise ValueError("an input file changed while it was being read")

    job = (Path(os.path.abspath(args.out)), project, profiles, expected,
           ledger.digest(before[0]), inputs)
    found = ledger.assess(*job)
    report["source_changed"] = found["source_changed"]
    problems = []
    if args.command == "compile":
        try:
            report["written"] = ledger.commit(job, args.repair)
        except ledger.Blocked as error:
            report["written"] = error.written
            problems = [str(error)]
        found = ledger.assess(*job)
    for key in ("files", "obsolete", "manifest"):
        report[key] = found[key]

    problems = problems or ledger.blockers(found, repair=True)
    if problems:
        report.update(result="blocked", message="; ".join(problems))
        return 2
    # A retired file still on disk: a compile still succeeds, a read-only run asks the
    # director to move it. Once it is gone, its manifest record alone keeps the name owned.
    retired = found["obsolete"] and args.command != "compile"
    if (retired or found["manifest"] != "current"
            or set(found["files"].values()) - {"current"}):
        report["result"] = "needs-work"
        return 1
    report["result"] = "compiled" if args.command == "compile" else "pass"
    return 0


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    report = {"command": None, "result": "invalid", "files": {}, "obsolete": [],
              "source_changed": False, "manifest": None}
    try:
        args = parse(argv)
        # Taken from the parse, so an option value such as --out status never names it.
        report["command"] = args.command
        if args.command == "compile":
            report["written"] = []
        code = run(args, report)
    except (OSError, ledger.Blocked) as error:
        report.update(result="blocked", message=str(error))
        code = 2
    except (ValueError, RecursionError) as error:
        report.update(result="invalid", message=str(error) or type(error).__name__)
        code = 2
    print(json.dumps(report, indent=2))
    return code


if __name__ == "__main__":
    sys.exit(main())
