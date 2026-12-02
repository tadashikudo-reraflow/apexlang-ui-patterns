#!/usr/bin/env python3
"""Build a CSS variable list for check_repo.py --ut-vars from your own Universal Theme CSS files.

Each source is a local CSS file or an http(s) URL. The output has one variable
name per line, sorted and without duplicates: names the CSS declares (`--name:`)
and names it reads with a fallback (`var(--name, value)`), which are hooks you may
set yourself. Use --declared-only to keep declarations only.
"""
import argparse
import http.client
import re
import sys
import urllib.request
from pathlib import Path

DECLARATION = re.compile(r"(?<![\w-])(--[A-Za-z0-9_-]+)\s*:")
HOOK = re.compile(r"var\(\s*(--[A-Za-z0-9_-]+)\s*,")
COMMENT = re.compile(r"/\*.*?\*/", re.S)

parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
parser.add_argument("sources", nargs="+", help="CSS file paths or http(s) URLs (for example Core.min.css and a theme style)")
parser.add_argument("--declared-only", action="store_true", help="leave out names that are only read with a fallback")
parser.add_argument("-o", "--output", help="write the list to this file instead of standard output")
args = parser.parse_args()


def load(source):
    if re.match(r"https?://", source):
        with urllib.request.urlopen(source, timeout=30) as response:
            return response.read().decode("utf-8")
    return Path(source).expanduser().read_text(encoding="utf-8")


names = set()
for source in args.sources:
    try:
        text = load(source)
    except (OSError, http.client.HTTPException, UnicodeDecodeError, ValueError) as exc:
        print(f"{source}: cannot read ({exc})", file=sys.stderr)
        sys.exit(1)
    text = COMMENT.sub("", text)
    names |= set(DECLARATION.findall(text))
    if not args.declared_only:
        names |= set(HOOK.findall(text))

if not names:
    print("no CSS variables found in the sources", file=sys.stderr)
    sys.exit(1)

lines = ["# CSS variables from: " + " ".join(Path(s).name if not re.match(r"https?://", s) else s for s in args.sources)]
lines += sorted(names)
output = "\n".join(lines) + "\n"
if args.output:
    try:
        Path(args.output).expanduser().write_text(output, encoding="utf-8")
    except OSError as exc:
        print(f"{args.output}: cannot write ({exc.strerror})", file=sys.stderr)
        sys.exit(1)
    print(f"ok: {len(names)} variables -> {args.output}")
else:
    sys.stdout.write(output)
