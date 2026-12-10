"""Build and validate product indexes and the offline reference catalog."""

import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MARKER = "<!-- Generated reference index. Run python scripts/build_index.py. -->"
LINK = re.compile(r"\]\((?:<)?([^\s)>#]+\.md)(?=[>#)])", re.IGNORECASE)


def metadata(text):
    match = re.match(r'\A---\nname: ([a-z0-9-]+)\ndescription: ("[^\n]+")\n---\n', text)
    if not match:
        raise ValueError("Expected name and a quoted description in frontmatter")
    return match[1], json.loads(match[2])


def build():
    catalog = [
        "# Freetime Agent Skills Catalog",
        "",
        MARKER,
        "",
        "Open a product skill, then choose the reference that matches the task.",
    ]
    outputs = {}
    for skill in sorted((ROOT / "skills").glob("*/SKILL.md")):
        text = skill.read_text(encoding="utf-8")
        name, description = metadata(text)
        if (
            name != skill.parent.name
            or len(name) > 64
            or not 0 < len(description) <= 1024
        ):
            raise ValueError(f"{skill}: invalid skill metadata")
        if text.count(MARKER) != 1:
            raise ValueError(f"{skill}: expected one generated index marker")
        catalog.extend(
            [
                "",
                f"## [{name}]({skill.relative_to(ROOT).as_posix()})",
                "",
                description,
                "",
            ]
        )
        entries = []
        for ref in sorted(
            skill.parent.glob("references/*.md"),
            key=lambda p: (p.stem != "index", p.name),
        ):
            body = ref.read_text(encoding="utf-8")
            topic, summary = metadata(body)
            if topic != ref.stem or not summary:
                raise ValueError(f"{ref}: invalid reference metadata")
            for target in LINK.findall(body):
                if ":" not in target and not (ref.parent / target).is_file():
                    raise ValueError(f"{ref}: missing local target {target}")
            title = (
                "Project overview"
                if topic == "index"
                else topic.replace("-", " ").capitalize()
            )
            entries.append(f"- [{title}](references/{ref.name}) — {summary}")
            catalog.append(
                f"- [{title}]({ref.relative_to(ROOT).as_posix()}) — {summary}"
            )
        if not entries:
            raise ValueError(f"{skill}: no topic references")
        outputs[skill] = (
            text.split(MARKER)[0] + MARKER + "\n\n" + "\n".join(entries) + "\n"
        )
    outputs[ROOT / "CATALOG.md"] = "\n".join(catalog) + "\n"
    return outputs


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check", action="store_true", help="Fail instead of updating stale indexes"
    )
    args = parser.parse_args()
    for path, expected in build().items():
        if args.check:
            if not path.exists() or path.read_text(encoding="utf-8") != expected:
                parser.exit(
                    1,
                    f"Stale index: {path.relative_to(ROOT)}; run python scripts/build_index.py\n",
                )
        else:
            path.write_text(expected, encoding="utf-8", newline="\n")
    print("Skill indexes and catalog are up to date.")


if __name__ == "__main__":
    main()
