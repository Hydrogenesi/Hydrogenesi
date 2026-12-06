#!/usr/bin/env python3

from pathlib import Path
import re
import sys

README = Path("README.md")

if not README.exists():
    print("README.md not found")
    sys.exit(1)

text = README.read_text(encoding="utf-8")
links = re.findall(r"\]\(([^)]+)\)", text)
errors = []

for link in links:
    if link.startswith(("http://", "https://", "#", "mailto:")):
        continue

    target = (README.parent / link.split("#", 1)[0]).resolve()
    if not target.exists():
        errors.append(link)

if errors:
    print("Broken local README links found:")
    for link in sorted(set(errors)):
        print(f"  - {link}")
    sys.exit(1)

print("All local README links resolved successfully.")
