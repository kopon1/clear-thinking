"""Check that every relative link in the Markdown files points to a real file."""
import pathlib
import re
import sys

problems = []
for path in sorted(pathlib.Path(".").rglob("*.md")):
    for target in re.findall(r"\]\(([^)#\s]+)", path.read_text(encoding="utf-8")):
        if "://" not in target and not target.startswith("mailto:") and not (path.parent / target).exists():
            problems.append(f"{path}: {target} does not exist")
print("\n".join(problems) or "All links work")
sys.exit(bool(problems))
