#!/usr/bin/env python3
"""Generate MkDocs content from repository study materials."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import re
import shutil


REPO_ROOT = Path(__file__).resolve().parents[2]
WEBSITE_ROOT = Path(__file__).resolve().parents[1]
DOCS_ROOT = WEBSITE_ROOT / "docs"
MKDOCS_CONFIG_PATH = WEBSITE_ROOT / "mkdocs.yml"

MARKDOWN_SOURCE_DIRS = [
    "Unit1_Introduction",
    "Unit2_Sorting_Divide_Conquer",
    "Unit3_Greedy_Dynamic",
    "Unit4_Graph_Algorithms",
    "Unit5_String_NP",
    "Glossary",
    "Exercise",
    "Questions_Answers",
]

UNIT_NOTE_FILES = [
    "Unit1_Introduction/Unit_1_notes.md",
    "Unit2_Sorting_Divide_Conquer/Unit_2_notes.md",
    "Unit3_Greedy_Dynamic/Unit_3_notes.md",
    "Unit4_Graph_Algorithms/Unit_4_notes.md",
    "Unit5_String_NP/Unit_5_notes.md",
]

PRACTICE_ORDER = {
    "Very_Short_Answer_Questions.md": 0,
    "Short_Answer_Questions.md": 1,
    "Long_Answer_Questions.md": 2,
    "Case_Study_Based_Questions.md": 3,
}

TOKEN_TITLE_OVERRIDES = {
    "bfs": "BFS",
    "dfs": "DFS",
    "dp": "DP",
    "fa": "FA",
    "kmp": "KMP",
    "lcs": "LCS",
    "mst": "MST",
    "np": "NP",
}


@dataclass(frozen=True)
class CodeUnit:
    folder: str
    label: str
    slug: str


CODE_UNITS = [
    CodeUnit("Unit2_Sorting_Divide_Conquer", "Unit 2 - Sorting, Searching and Divide-and-Conquer", "unit-2"),
    CodeUnit("Unit3_Greedy_Dynamic", "Unit 3 - Greedy and Dynamic Programming", "unit-3"),
    CodeUnit("Unit4_Graph_Algorithms", "Unit 4 - Graph Algorithms", "unit-4"),
    CodeUnit("Unit5_String_NP", "Unit 5 - String Matching and NP-Completeness", "unit-5"),
]


def slugify(value: str) -> str:
    value = value.strip().lower()
    value = re.sub(r"[^a-z0-9]+", "-", value)
    return value.strip("-")


def prettify_name(stem: str) -> str:
    parts = stem.split("_")
    pretty_parts: list[str] = []
    for part in parts:
        lower = part.lower()
        if lower in TOKEN_TITLE_OVERRIDES:
            pretty_parts.append(TOKEN_TITLE_OVERRIDES[lower])
        else:
            pretty_parts.append(lower.capitalize())
    return " ".join(pretty_parts)


def markdown_title(path: Path) -> str:
    text = path.read_text(encoding="utf-8")
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("# "):
            return stripped[2:].strip()
    return prettify_name(path.stem)


def reset_docs_directory() -> None:
    if DOCS_ROOT.exists():
        shutil.rmtree(DOCS_ROOT)
    DOCS_ROOT.mkdir(parents=True, exist_ok=True)


def copy_markdown_sources() -> None:
    for source_dir in MARKDOWN_SOURCE_DIRS:
        src_root = REPO_ROOT / source_dir
        if not src_root.exists():
            continue
        for src_file in sorted(src_root.rglob("*.md"), key=lambda item: str(item).lower()):
            rel = src_file.relative_to(REPO_ROOT)
            dest = DOCS_ROOT / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src_file, dest)


def collect_unit_notes() -> list[tuple[str, str]]:
    notes: list[tuple[str, str]] = []
    for rel in UNIT_NOTE_FILES:
        source_file = REPO_ROOT / rel
        if source_file.exists():
            notes.append((markdown_title(source_file), rel.replace("\\", "/")))
    return notes


def collect_practice_pages() -> dict[str, list[tuple[str, str]]]:
    practice_root = REPO_ROOT / "Questions_Answers"
    grouped: dict[str, list[tuple[str, str]]] = {}
    if not practice_root.exists():
        return grouped

    for unit_dir in sorted(practice_root.glob("Unit_*"), key=lambda item: item.name.lower()):
        unit_label = unit_dir.name.replace("_", " ")
        pages = sorted(
            unit_dir.glob("*.md"),
            key=lambda item: (PRACTICE_ORDER.get(item.name, 99), item.name.lower()),
        )
        grouped[unit_label] = [
            (markdown_title(page), page.relative_to(REPO_ROOT).as_posix()) for page in pages
        ]
    return grouped


def collect_markdown_pages(directory: str) -> list[tuple[str, str]]:
    folder = REPO_ROOT / directory
    pages: list[tuple[str, str]] = []
    if not folder.exists():
        return pages

    for page in sorted(folder.glob("*.md"), key=lambda item: item.name.lower()):
        pages.append((markdown_title(page), page.relative_to(REPO_ROOT).as_posix()))
    return pages


def generate_code_pages() -> dict[str, list[tuple[str, str]]]:
    code_nav: dict[str, list[tuple[str, str]]] = {}

    for unit in CODE_UNITS:
        source_dir = REPO_ROOT / unit.folder
        if not source_dir.exists():
            continue

        entries: list[tuple[str, str]] = []
        for source_file in sorted(source_dir.glob("*.c"), key=lambda item: item.name.lower()):
            title = prettify_name(source_file.stem)
            page_name = f"{slugify(source_file.stem)}.md"

            page_rel = Path("Code") / unit.slug / page_name
            page_abs = DOCS_ROOT / page_rel
            page_abs.parent.mkdir(parents=True, exist_ok=True)

            download_rel = Path("downloads") / unit.slug / source_file.name
            download_abs = DOCS_ROOT / download_rel
            download_abs.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source_file, download_abs)

            source_text = source_file.read_text(encoding="utf-8").rstrip()
            page_text = (
                f"# {title}\n\n"
                f"**Unit:** {unit.label}\n\n"
                f"**Download C source:** [{source_file.name}](../../downloads/{unit.slug}/{source_file.name})\n\n"
                f"**Original location in repository:** `{unit.folder}/{source_file.name}`\n\n"
                "```c\n"
                f"{source_text}\n"
                "```\n"
            )
            page_abs.write_text(page_text, encoding="utf-8")
            entries.append((title, page_rel.as_posix()))

        code_nav[unit.label] = entries

    return code_nav


def write_home_pages(
    unit_notes: list[tuple[str, str]],
    practice_pages: dict[str, list[tuple[str, str]]],
    glossary_pages: list[tuple[str, str]],
    exercise_pages: list[tuple[str, str]],
    code_pages: dict[str, list[tuple[str, str]]],
) -> None:
    total_md_pages = (
        len(unit_notes)
        + sum(len(items) for items in practice_pages.values())
        + len(glossary_pages)
        + len(exercise_pages)
    )
    total_code_pages = sum(len(items) for items in code_pages.values())

    home = [
        "# Design and Analysis of Algorithms",
        "",
        "This website is generated from the repository content.",
        "",
        "## Quick Navigation",
        "",
        "- [Units Overview](units_overview.md)",
        "- [Practice Bank](practice_overview.md)",
        "- [Glossary](glossary_overview.md)",
        "- [Exercises](exercises_overview.md)",
        "- [Code Index](code_index.md)",
        "",
        "## Content Coverage",
        "",
        f"- Markdown learning pages: {total_md_pages}",
        f"- C code showcase pages: {total_code_pages}",
        "- C source downloads: available from each code page",
    ]
    (DOCS_ROOT / "index.md").write_text("\n".join(home) + "\n", encoding="utf-8")

    units_overview = ["# Units Overview", ""]
    for title, rel in unit_notes:
        units_overview.append(f"- [{title}]({rel})")
    (DOCS_ROOT / "units_overview.md").write_text("\n".join(units_overview) + "\n", encoding="utf-8")

    practice_overview = ["# Practice Bank Overview", ""]
    for unit_label, pages in practice_pages.items():
        practice_overview.append(f"## {unit_label}")
        practice_overview.append("")
        for page_title, rel in pages:
            practice_overview.append(f"- [{page_title}]({rel})")
        practice_overview.append("")
    (DOCS_ROOT / "practice_overview.md").write_text(
        "\n".join(practice_overview).rstrip() + "\n",
        encoding="utf-8",
    )

    glossary_overview = ["# Glossary Overview", ""]
    for title, rel in glossary_pages:
        glossary_overview.append(f"- [{title}]({rel})")
    (DOCS_ROOT / "glossary_overview.md").write_text(
        "\n".join(glossary_overview) + "\n",
        encoding="utf-8",
    )

    exercises_overview = ["# Exercises Overview", ""]
    for title, rel in exercise_pages:
        exercises_overview.append(f"- [{title}]({rel})")
    (DOCS_ROOT / "exercises_overview.md").write_text(
        "\n".join(exercises_overview) + "\n",
        encoding="utf-8",
    )

    code_index = ["# Code Index", ""]
    for unit_label, pages in code_pages.items():
        code_index.append(f"## {unit_label}")
        code_index.append("")
        for page_title, rel in pages:
            code_index.append(f"- [{page_title}]({rel})")
        code_index.append("")
    (DOCS_ROOT / "code_index.md").write_text(
        "\n".join(code_index).rstrip() + "\n",
        encoding="utf-8",
    )


def yaml_quote(text: str) -> str:
    return "'" + text.replace("'", "''") + "'"


def write_mkdocs_config(
    unit_notes: list[tuple[str, str]],
    practice_pages: dict[str, list[tuple[str, str]]],
    glossary_pages: list[tuple[str, str]],
    exercise_pages: list[tuple[str, str]],
    code_pages: dict[str, list[tuple[str, str]]],
) -> None:
    lines: list[str] = [
        "site_name: Design and Analysis of Algorithms",
        "site_description: Structured notes, practice questions, glossary, and C implementations.",
        "docs_dir: docs",
        "theme:",
        "  name: material",
        "  features:",
        "    - navigation.tabs",
        "    - navigation.sections",
        "    - navigation.expand",
        "    - content.code.copy",
        "  palette:",
        "    - media: \"(prefers-color-scheme: light)\"",
        "      scheme: default",
        "      primary: teal",
        "      accent: amber",
        "      toggle:",
        "        icon: material/weather-night",
        "        name: Switch to dark mode",
        "    - media: \"(prefers-color-scheme: dark)\"",
        "      scheme: slate",
        "      primary: teal",
        "      accent: amber",
        "      toggle:",
        "        icon: material/weather-sunny",
        "        name: Switch to light mode",
        "plugins:",
        "  - search",
        "markdown_extensions:",
        "  - admonition",
        "  - tables",
        "  - toc:",
        "      permalink: true",
        "nav:",
        "  - Home: index.md",
        "  - Units:",
        "      - Overview: units_overview.md",
    ]

    for title, rel in unit_notes:
        lines.append(f"      - {yaml_quote(title)}: {rel}")

    lines.extend(
        [
            "  - Practice:",
            "      - Overview: practice_overview.md",
        ]
    )
    for unit_label, pages in practice_pages.items():
        lines.append(f"      - {yaml_quote(unit_label)}:")
        for page_title, rel in pages:
            lines.append(f"          - {yaml_quote(page_title)}: {rel}")

    lines.extend(
        [
            "  - Glossary:",
            "      - Overview: glossary_overview.md",
        ]
    )
    for title, rel in glossary_pages:
        lines.append(f"      - {yaml_quote(title)}: {rel}")

    lines.extend(
        [
            "  - Exercises:",
            "      - Overview: exercises_overview.md",
        ]
    )
    for title, rel in exercise_pages:
        lines.append(f"      - {yaml_quote(title)}: {rel}")

    lines.extend(
        [
            "  - Code:",
            "      - Index: code_index.md",
        ]
    )
    for unit_label, pages in code_pages.items():
        lines.append(f"      - {yaml_quote(unit_label)}:")
        for page_title, rel in pages:
            lines.append(f"          - {yaml_quote(page_title)}: {rel}")

    MKDOCS_CONFIG_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    reset_docs_directory()
    copy_markdown_sources()

    unit_notes = collect_unit_notes()
    practice_pages = collect_practice_pages()
    glossary_pages = collect_markdown_pages("Glossary")
    exercise_pages = collect_markdown_pages("Exercise")
    code_pages = generate_code_pages()

    write_home_pages(unit_notes, practice_pages, glossary_pages, exercise_pages, code_pages)
    write_mkdocs_config(unit_notes, practice_pages, glossary_pages, exercise_pages, code_pages)

    markdown_count = len(list(DOCS_ROOT.rglob("*.md")))
    c_download_count = len(list((DOCS_ROOT / "downloads").rglob("*.c")))
    print(f"Generated {markdown_count} markdown pages and {c_download_count} downloadable C files.")


if __name__ == "__main__":
    main()
