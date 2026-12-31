"""Create a new post or clipping. Run it through scripts/new-post or scripts/new-clipping."""

import argparse
import json
import os
import re
import shlex
import subprocess
import sys
import unicodedata
from datetime import datetime
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
SECTIONS = {"post": "blog", "clipping": "clippings"}


def slugify(title):
    text = title.lower().replace("đ", "d").replace("'", "").replace("’", "")
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", text).strip("-")


def allowed_categories(section):
    """Read the list the build enforces, so the two can't disagree."""
    config = yaml.safe_load((ROOT / "mkdocs.yml").read_text())
    for plugin in config["plugins"]:
        if isinstance(plugin, dict) and "blog" in plugin:
            options = plugin["blog"] or {}
            if options.get("blog_dir", "blog") == section:
                return options["categories_allowed"]
    sys.exit(f"No blog plugin for '{section}' in mkdocs.yml")


def ask_category(allowed):
    if not sys.stdin.isatty():
        sys.exit(f"Pick a category with -c: {', '.join(allowed)}")
    for number, name in enumerate(allowed, 1):
        print(f"  {number}. {name}")
    while True:
        answer = input("Category: ").strip()
        if answer in allowed:
            return answer
        if answer.isdigit() and 1 <= int(answer) <= len(allowed):
            return allowed[int(answer) - 1]
        print("Type a name or number from the list.")


def main():
    kind = sys.argv[1]
    section = SECTIONS[kind]
    allowed = allowed_categories(section)

    parser = argparse.ArgumentParser(
        prog=f"scripts/new-{kind}", description=f"Create a new {kind} dated now."
    )
    parser.add_argument("title", help="title, in quotes")
    parser.add_argument("-c", "--category", choices=allowed, help="asks if left out")
    parser.add_argument("-d", "--draft", action="store_true", help="keep it off the published site")
    parser.add_argument("-i", "--images", action="store_true", help="make a folder, to keep images beside the text")
    parser.add_argument("-e", "--edit", action="store_true", help="open it in $EDITOR")
    if kind == "clipping":
        parser.add_argument("-u", "--url", help="link to where it came from")
    args = parser.parse_args(sys.argv[2:])

    title = " ".join(args.title.split())
    slug = slugify(title)
    if not slug:
        parser.error("the title needs at least one letter or number")

    now = datetime.now()
    name = f"{now:%Y-%m-%d}-{slug}"
    posts = ROOT / "docs" / section / "posts"
    for existing in (posts / f"{name}.md", posts / name):
        if existing.exists():
            sys.exit(f"Already exists: {existing.relative_to(ROOT)}")

    category = args.category or ask_category(allowed)
    lines = [
        "---",
        f"title: {json.dumps(title, ensure_ascii=False)}",
        f"date: {now:%Y-%m-%d %H:%M:%S}",
        f"categories: [{category}]",
    ]
    if args.draft:
        lines.append("draft: true")
    lines += ["---", ""]
    if kind == "clipping":
        if args.url:
            lines += [f"<{args.url}>", ""]
        lines.append("> ")

    path = posts / name / "index.md" if args.images else posts / f"{name}.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(path.relative_to(ROOT))

    if args.edit:
        subprocess.run([*shlex.split(os.environ.get("EDITOR", "vi")), str(path)])


if __name__ == "__main__":
    main()
