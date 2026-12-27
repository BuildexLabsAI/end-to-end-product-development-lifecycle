"""Examines the structure of the skill folder: stages, modules, templates, paths and link labels.

Run: python3 tests/test_skill_files.py
It reads files only. It does not run the skill, does not judge what the text says and does not open web pages.
"""
import re
import sys
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent / "src" / "idea-to-product"
HEADINGS = ["Methodology", "Research process", "Document templates", "Quality criteria"]
problems = []


def need(condition, message):
    if not condition:
        problems.append(message)


def table_rows(text, heading):
    """The rows of the first table under a heading, without the header row."""
    section = text.split(f"\n## {heading}", 1)[1].split("\n## ", 1)[0]
    table = re.search(r"(?:^\|.*\n)+", section, re.M).group(0).splitlines()
    return [[cell.strip() for cell in row.strip("|").split("|")] for row in table[2:]]


main = (SKILL / "SKILL.md").read_text(encoding="utf-8")
front = re.match(r"---\n(.*?)\n---\n", main, re.S)
need(front, "SKILL.md: no front matter")
need(front and "name: idea-to-product\n" in front.group(1), "SKILL.md: the name is not idea-to-product")
need(front and "description:" in front.group(1), "SKILL.md: no description")

# Every stage is in the table of 20 stages, and in one module with a method, research tasks, a handoff and quality criteria.
stages = table_rows(main, "4. The 20 stages")
need([row[0] for row in stages] == [str(n) for n in range(1, 21)], "SKILL.md: the stages are not 1 to 20")
modules = sorted((SKILL / "modules").glob("*.md"))
need(len(modules) == 6, f"modules/: {len(modules)} files, not 6")
found = []
for path in modules:
    text = path.read_text(encoding="utf-8")
    for heading in HEADINGS:
        need(f"\n## {heading}\n" in text, f"{path.name}: no heading '{heading}'")
    for row in stages:
        if "| " + " | ".join(row) + " |" in text:
            found.append(row[0])
            for part in ("Methodology", "Research process", "Quality criteria"):
                body = text.split(f"\n## {part}\n", 1)[-1].split("\n## ", 1)[0]
                stage = body.split(f"\n### Stage {row[0]} ·", 1)[1:]
                stage = stage[0].split("\n### ", 1)[0] if stage else ""
                need(len(stage.split()) > 20, f"{path.name}: stage {row[0]} has no text under '{part}'")
                if part == "Research process":
                    need("| Research agent | Finds out |\n|---|---|\n| " in stage, f"{path.name}: stage {row[0]} has no research task")
                    need("**Handoff to " in stage, f"{path.name}: stage {row[0]} has no handoff")
need(sorted(found, key=int) == [row[0] for row in stages], "modules/: a stage is missing, or is in two modules")

# Every document has a template, and every template has its document.
documents = [row[0] for row in table_rows(main, "10. The 22 documents")]
need(len(documents) == 22, f"SKILL.md: {len(documents)} documents, not 22")
templates = {p.name for p in (SKILL / "templates").glob("*.md")} | {"ADR/"}
need((SKILL / "templates" / "ADR" / "ADR-TEMPLATE.md").is_file(), "templates/ADR/ADR-TEMPLATE.md: missing")
need(set(documents) == templates, f"documents and templates differ: {sorted(set(documents) ^ templates)}")

# Every template has headings, and the loading table names only templates that exist.
for path in (SKILL / "templates").rglob("*.md"):
    need(path.read_text(encoding="utf-8").count("\n## ") >= 2, f"templates/{path.name}: fewer than two headings")
for row in table_rows(main, "11. What to load when"):
    for target in re.findall(r"`([\w./-]+\.md)`", row[2]):
        need((SKILL / "templates" / target).is_file(), f"SKILL.md: section 11 names {target}, which is no template")

# Every `modules/...` and `templates/...` path in the files exists, and every link label has its address.
for path in sorted(SKILL.rglob("*.md")):
    text = path.read_text(encoding="utf-8")
    name = path.relative_to(SKILL)
    for target in re.findall(r"`((?:modules|templates)/[\w./-]+)`", text):
        need((SKILL / target).exists(), f"{name}: names {target}, which does not exist")
    for label in set(re.findall(r"\]\[([\w-]+)\]", text)):
        need(f"\n[{label}]: http" in text, f"{name}: the link [{label}] has no address")

for problem in problems:
    print("PROBLEM", problem)
print("RESULT: " + ("FAIL" if problems else f"PASS ({len(modules)} modules, {len(stages)} stages, {len(documents)} documents)"))
sys.exit(1 if problems else 0)
