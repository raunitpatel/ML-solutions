"""Refresh the solution index using the captured TrenTorch curriculum."""

import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
START = "<!-- trentorch-index:start -->"
END = "<!-- trentorch-index:end -->"
SLUG = re.compile(r"[a-z0-9][a-z0-9-]*")


def escape_title(title):
    return re.sub(r"([\\`*_\[\]<>])", r"\\\1", title)


def render_index(curriculum, solved):
    lines = [
        f"{len(solved)} solutions in [TrenTorch curriculum order](https://trentorch.com/modules)."
    ]
    remaining = set(solved)

    for module, chapters in curriculum:
        module_lines = []
        for chapter, exercises in chapters:
            solved_in_chapter = []
            for slug, title in exercises:
                if slug in remaining:
                    solved_in_chapter.append(f"- [{escape_title(title)}]({slug}/)")
                    remaining.remove(slug)
            if solved_in_chapter:
                module_lines.extend(["", f"### {escape_title(chapter)}", "", *solved_in_chapter])
        if module_lines:
            lines.extend(["", f"## {escape_title(module)}", *module_lines])

    if remaining:
        lines.extend(["", "## Other solved exercises", ""])
        for slug in sorted(remaining):
            lines.append(f"- [{slug.replace('-', ' ').title()}]({slug}/)")

    return "\n".join(lines)


def update_readme(root):
    curriculum = json.loads((root / ".github/trentorch-curriculum.json").read_text(encoding="utf-8"))
    solved = {
        folder.name
        for folder in root.iterdir()
        if SLUG.fullmatch(folder.name)
        and folder.is_dir()
        and any(file.is_file() for file in folder.glob("solution.*"))
    }
    readme = root / "README.md"
    original = readme.read_text(encoding="utf-8") if readme.exists() else "# My TrenTorch Solutions\n"
    section = f"{START}\n\n{render_index(curriculum, solved)}\n\n{END}"

    if START in original or END in original:
        if original.count(START) != 1 or original.count(END) != 1 or original.index(START) > original.index(END):
            raise ValueError("README.md has invalid TrenTorch index markers")
        updated = original[:original.index(START)] + section + original[original.index(END) + len(END):]
    else:
        updated = f"{original.rstrip()}\n\n{section}\n"

    if updated != original:
        readme.write_text(updated, encoding="utf-8")


if __name__ == "__main__":
    update_readme(ROOT)
