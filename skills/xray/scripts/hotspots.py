#!/usr/bin/env python3
"""Rank files by change frequency and size, and list files that change together.

Read-only: it runs `git log` and `git ls-files`, and reads tracked files.
Usage: hotspots.py <repo> [--since "12 months ago"] [--top 20] [--path apps/web]
"""

import argparse
import itertools
import math
import re
import subprocess
import sys
from bisect import bisect_right
from collections import Counter
from pathlib import Path

CODE_SUFFIXES = {
    ".astro", ".c", ".cc", ".cpp", ".cs", ".css", ".dart", ".ex", ".exs", ".go", ".h", ".hpp",
    ".html", ".java", ".js", ".jsx", ".kt", ".less", ".lua", ".m", ".mjs", ".cjs", ".mm", ".php",
    ".py", ".rb", ".rs", ".scala", ".scss", ".sh", ".sql", ".svelte", ".swift", ".tf", ".ts",
    ".tsx", ".mts", ".cts", ".vue",
}
SKIPPED = re.compile(
    r"(^|/)(node_modules|vendor|third_party|dist|build|coverage|__snapshots__|generated)/"
    r"|\.min\.(js|css)$|\.generated\.|\.d\.ts$"
)
BOT_AUTHOR = re.compile(r"\[bot\]|dependabot|renovate|github-actions", re.IGNORECASE)
COMMIT_MARK = "\x01"


def run_git(repo, *arguments):
    result = subprocess.run(
        ["git", "-C", str(repo), *arguments],
        capture_output=True, text=True, encoding="utf-8", errors="replace",
    )
    if result.returncode != 0:
        sys.exit(f"git failed: {result.stderr.strip()}")
    return result.stdout


def count_lines(file_path):
    """Non-blank lines, or 0 for links and files that can't be read."""
    if file_path.is_symlink():
        return 0
    try:
        with file_path.open(encoding="utf-8", errors="replace") as handle:
            return sum(1 for line in handle if line.strip())
    except OSError:
        return 0


def percentile(sorted_values, value):
    return bisect_right(sorted_values, value) / len(sorted_values)


def read_changed_files(body, current_names):
    """Today's names of the files a commit changed. A pure move is not a change."""
    files = set()
    renames = {}
    for line in body.splitlines():
        status, *names = line.split("\t")
        if not names:
            continue
        current_name = current_names.get(names[-1], names[-1])
        if status.startswith("R"):
            renames[names[0]] = current_name
        if status != "R100":
            files.add(current_name)
    current_names.update(renames)
    return files


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("repo", type=Path)
    parser.add_argument("--since", default="12 months ago")
    parser.add_argument("--top", type=int, default=20)
    parser.add_argument("--path", help="only this folder, relative to the repo root")
    parser.add_argument("--max-commit-files", type=int, default=30,
                        help="ignore larger commits when finding files that change together")
    options = parser.parse_args()

    root = Path(run_git(options.repo, "rev-parse", "--show-toplevel").strip())
    path_filter = ["--", options.path] if options.path else []

    tracked = run_git(root, "ls-files", "-z", *path_filter).split("\0")
    line_counts = {}
    for name in tracked:
        if Path(name).suffix.lower() in CODE_SUFFIXES and not SKIPPED.search(name):
            lines = count_lines(root / name)
            if lines:
                line_counts[name] = lines

    log = run_git(
        root, "-c", "core.quotePath=false", "log", "--no-merges", "-M", "-l0",
        f"--since={options.since}", f"--format={COMMIT_MARK}%an <%ae>", "--name-status",
    )
    current_names = {}  # older path -> today's path; the log runs from newest to oldest
    changes = Counter()
    pairs = Counter()
    commit_count = bot_count = large_count = 0
    for block in log.split(COMMIT_MARK)[1:]:
        author, _, body = block.partition("\n")
        files = read_changed_files(body, current_names)
        if BOT_AUTHOR.search(author):
            bot_count += 1
            continue
        commit_count += 1
        files = sorted(files & line_counts.keys())
        changes.update(files)
        if len(files) > options.max_commit_files:
            large_count += 1
        else:
            pairs.update(itertools.combinations(files, 2))

    print(f"{commit_count} commits since {options.since}; {bot_count} bot commits ignored; "
          f"{large_count} commits with over {options.max_commit_files} code files left out of pairs")
    if not changes:
        print("No code changes found in this period.")
        return

    sorted_changes = sorted(changes.values())
    sorted_lines = sorted(line_counts[name] for name in changes)
    scores = {
        name: math.sqrt(percentile(sorted_changes, count)
                        * percentile(sorted_lines, line_counts[name]))
        for name, count in changes.items()
    }

    print("\nHotspots (often changed and large)")
    print("score  changes  lines  file")
    for name in sorted(scores, key=lambda key: (-scores[key], -changes[key], key))[:options.top]:
        print(f"{scores[name]:5.2f}  {changes[name]:7}  {line_counts[name]:5}  {name}")

    print("\nFiles that change together (share = of the less-changed file's commits)")
    print("share  together  files")
    coupled = [
        (together / min(changes[first], changes[second]), together, first, second)
        for (first, second), together in pairs.items() if together >= 5
    ]
    coupled = [row for row in coupled if row[0] >= 0.5]
    coupled.sort(key=lambda row: (-row[1], -row[0], row[2], row[3]))
    for share, together, first, second in coupled[:options.top]:
        print(f"{share:5.0%}  {together:8}  {first}  <->  {second}")
    if not coupled:
        print("None found with 5 or more shared commits.")


if __name__ == "__main__":
    main()
