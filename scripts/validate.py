#!/usr/bin/env python3
"""
Content Validation Script for Wheel of Heaven

Validates:
- Frontmatter (required fields, correct types)
- Internal links (checks if referenced pages exist)
- Translation coverage (compares against English source)

Usage:
    python scripts/validate.py                    # Run all validations
    python scripts/validate.py --frontmatter      # Only frontmatter
    python scripts/validate.py --links            # Only links
    python scripts/validate.py --coverage         # Only translation coverage
    Requires Python 3.11 or newer, as in the validation workflow.
"""

import argparse
import json
import re
import sys
import tomllib
from collections import defaultdict
from pathlib import Path
from typing import Optional
from urllib.parse import unquote, urljoin, urlsplit

# Content root
CONTENT_ROOT = Path(__file__).parent.parent

# Supported languages
LANGUAGES = ["en", "de", "es", "fr", "he", "ja", "ko", "ru", "zh", "zh-Hant"]

# Sections that should have content
SECTIONS = ["wiki", "timeline", "resources", "essentials", "explainers"]

# Required frontmatter fields by section (for English source)
REQUIRED_FIELDS = {
    "wiki": ["title", "description", "template"],
    "timeline": ["title", "description", "template"],
    "resources": ["title", "description", "template"],
    "essentials": ["title", "description", "template"],
    "explainers": ["title", "description", "template"],
    "_default": ["title"],
}

# Required fields for translations (less strict - can inherit template)
REQUIRED_FIELDS_TRANSLATION = {
    "wiki": ["title", "description"],
    "timeline": ["title", "description"],
    "resources": ["title", "description"],
    "essentials": ["title", "description"],
    "explainers": ["title", "description"],
    "_default": ["title"],
}

# Valid templates by section
VALID_TEMPLATES = {
    "wiki": ["wiki-page.html", "wiki-section.html"],
    "timeline": ["timeline-section.html", "timeline-page.html", "timeline-chronology.html"],
    "resources": ["resources-page.html", "resources-section.html"],
    "essentials": ["essentials-page.html", "essentials-section.html"],
    "explainers": ["explainer-page.html"],
}


class ValidationError:
    def __init__(self, file: Path, message: str, severity: str = "error"):
        self.file = file
        self.message = message
        self.severity = severity  # error, warning, info

    def __str__(self):
        icon = {"error": "❌", "warning": "⚠️", "info": "ℹ️"}.get(self.severity, "•")
        rel_path = self.file.relative_to(CONTENT_ROOT) if self.file else "N/A"
        return f"{icon} [{self.severity.upper()}] {rel_path}: {self.message}"


def parse_frontmatter(content: str) -> tuple[dict, str]:
    """Extract TOML frontmatter from markdown content."""
    normalized = content.lstrip("\ufeff \t\r\n")
    if not normalized.startswith("+++"):
        return {}, content

    parts = normalized.split("+++", 2)
    if len(parts) < 3:
        return {}, content

    # Slugs, explicit paths and aliases (including multiline arrays)
    # determine the public URLs. Parse the same TOML the site builds.
    return tomllib.loads(parts[1]), parts[2].strip()


def get_section(file_path: Path) -> Optional[str]:
    """Get the section name from file path."""
    rel_path = file_path.relative_to(CONTENT_ROOT)
    parts = rel_path.parts

    # Skip language directories
    if parts[0] in LANGUAGES[1:]:  # Non-English
        if len(parts) > 1 and parts[1] in SECTIONS:
            return parts[1]
    elif parts[0] in SECTIONS:
        return parts[0]

    return None


def is_translation(file_path: Path) -> bool:
    """Check if file is a translation (non-English)."""
    rel_path = file_path.relative_to(CONTENT_ROOT)
    parts = rel_path.parts
    return parts[0] in LANGUAGES[1:]


def validate_frontmatter(errors: list[ValidationError]) -> int:
    """Validate frontmatter in all markdown files."""
    count = 0

    for md_file in CONTENT_ROOT.rglob("*.md"):
        if md_file.name == "README.md":
            continue

        content = md_file.read_text(encoding="utf-8")
        try:
            frontmatter, _ = parse_frontmatter(content)
        except tomllib.TOMLDecodeError as exc:
            errors.append(ValidationError(md_file, f"Invalid TOML: {exc}"))
            continue

        if not frontmatter:
            if md_file.name != "_index.md":
                errors.append(ValidationError(md_file, "Missing frontmatter"))
            continue

        section = get_section(md_file)
        is_trans = is_translation(md_file)

        # Use less strict requirements for translations
        if is_trans:
            required = REQUIRED_FIELDS_TRANSLATION.get(section, REQUIRED_FIELDS_TRANSLATION["_default"])
        else:
            required = REQUIRED_FIELDS.get(section, REQUIRED_FIELDS["_default"])

        # Check required fields
        for field in required:
            if field not in frontmatter:
                errors.append(ValidationError(md_file, f"Missing required field: {field}"))

        # Check template validity
        if section and "template" in frontmatter:
            valid = VALID_TEMPLATES.get(section, [])
            if valid and frontmatter["template"] not in valid:
                errors.append(ValidationError(
                    md_file,
                    f"Invalid template '{frontmatter['template']}' for section '{section}'",
                    "warning"
                ))

        # Check description length
        if "description" in frontmatter:
            desc = frontmatter["description"]
            if isinstance(desc, str):
                if len(desc) < 50:
                    errors.append(ValidationError(
                        md_file, f"Description too short ({len(desc)} chars, min 50)", "warning"
                    ))
                elif len(desc) > 300:
                    errors.append(ValidationError(
                        md_file, f"Description too long ({len(desc)} chars, max 300)", "warning"
                    ))

        # Check title
        if "title" in frontmatter:
            title = frontmatter["title"]
            if isinstance(title, str) and len(title) > 70:
                errors.append(ValidationError(
                    md_file, f"Title too long ({len(title)} chars, max 70 for SEO)", "warning"
                ))

        count += 1

    return count


def route(path: str) -> str:
    """Canonical directory address, including the root page."""
    return "/" + path.strip("/") + "/" if path.strip("/") else "/"


def page_route(file: Path, meta: dict) -> str:
    if meta.get("path"):
        return route(meta["path"])
    parts = list(file.relative_to(CONTENT_ROOT).parts)
    filename = parts.pop()
    if filename not in {"_index.md", "index.md"}:
        parts.append(meta.get("slug") or file.stem)
    return route("/".join(parts))


def validate_links(errors: list[ValidationError]) -> int:
    """Resolve Markdown links from published page URLs, as a browser does."""
    pages = set()
    links = []
    count = 0
    pattern = re.compile(r'\[[^\]]+\]\(([^)]+)\)')
    for file in CONTENT_ROOT.rglob("*.md"):
        if file.name == "README.md":
            continue
        try:
            meta, body = parse_frontmatter(file.read_text(encoding="utf-8"))
        except tomllib.TOMLDecodeError as exc:
            if not any(error.file == file for error in errors):
                errors.append(ValidationError(file, f"Invalid TOML: {exc}"))
            continue
        if meta.get("draft") or meta.get("render") is False:
            continue
        base = page_route(file, meta)
        pages.add(base)
        pages.update(route(alias) for alias in meta.get("aliases", []))
        count += 1
        for match in pattern.finditer(body):
            href = match.group(1).strip()
            if href.startswith(("#", "//", "/images/")):
                continue
            try:
                url = urlsplit(urljoin(base, href))
            except ValueError:
                errors.append(ValidationError(file, f"Invalid link: {href}", "warning"))
                continue
            if not url.scheme and not url.netloc:
                links.append((file, href, route(unquote(url.path))))

    for file, href, target in links:
        # The site's /ref/* rewrite opens a passage through the one
        # lookup page. The reader checks the manuscript address itself.
        if re.fullmatch(r"/ref/[^/]+/", target):
            target = "/ref/"
        if target not in pages:
            errors.append(ValidationError(file, f"Broken internal link: {href} ({target})", "warning"))
    return count


def validate_coverage(errors: list[ValidationError]) -> dict:
    """Check translation coverage against English source."""
    coverage = defaultdict(lambda: {"total": 0, "translated": 0, "missing": []})

    # Get English source files (files in section directories, not in language directories)
    english_files = {}
    for section in SECTIONS:
        section_path = CONTENT_ROOT / section
        if section_path.exists():
            for md_file in section_path.rglob("*.md"):
                rel_path = md_file.relative_to(CONTENT_ROOT)
                english_files[str(rel_path)] = md_file

    # Check each language
    for lang in LANGUAGES[1:]:
        lang_path = CONTENT_ROOT / lang

        for en_rel_path, en_file in english_files.items():
            # Expected translation path: de/wiki/elohim.md for wiki/elohim.md
            trans_path = lang_path / en_rel_path

            coverage[lang]["total"] += 1

            if trans_path.exists():
                coverage[lang]["translated"] += 1
            else:
                coverage[lang]["missing"].append(en_rel_path)

    return dict(coverage)


def print_coverage_report(coverage: dict):
    """Print translation coverage report."""
    print("\n📊 Translation Coverage Report")
    print("=" * 50)

    for lang in sorted(coverage.keys()):
        data = coverage[lang]
        total = data["total"]
        translated = data["translated"]
        pct = (translated / total * 100) if total > 0 else 0

        bar_len = 30
        filled = int(bar_len * pct / 100)
        bar = "█" * filled + "░" * (bar_len - filled)

        print(f"{lang:8} [{bar}] {pct:5.1f}% ({translated}/{total})")

    print()


def main():
    parser = argparse.ArgumentParser(description="Validate Wheel of Heaven content")
    parser.add_argument("--frontmatter", action="store_true", help="Only validate frontmatter")
    parser.add_argument("--links", action="store_true", help="Only validate internal links")
    parser.add_argument("--coverage", action="store_true", help="Only check translation coverage")
    parser.add_argument("--json", action="store_true", help="Output as JSON")
    parser.add_argument("--strict", action="store_true", help="Treat warnings as errors")
    args = parser.parse_args()

    # Default to all if none specified
    run_all = not (args.frontmatter or args.links or args.coverage)

    errors: list[ValidationError] = []
    stats = {}

    print("🔍 Validating content...\n")

    # Frontmatter validation
    if run_all or args.frontmatter:
        print("Checking frontmatter...")
        stats["frontmatter_files"] = validate_frontmatter(errors)

    # Link validation
    if run_all or args.links:
        print("Checking internal links...")
        stats["link_files"] = validate_links(errors)

    # Coverage report
    coverage = {}
    if run_all or args.coverage:
        print("Checking translation coverage...")
        coverage = validate_coverage(errors)

    # Output results
    if args.json:
        result = {
            "errors": [{"file": str(e.file), "message": e.message, "severity": e.severity} for e in errors],
            "stats": stats,
            "coverage": coverage
        }
        print(json.dumps(result, indent=2))
    else:
        # Print errors
        error_count = sum(1 for e in errors if e.severity == "error")
        warning_count = sum(1 for e in errors if e.severity == "warning")

        if errors:
            print(f"\n{'='*50}")
            print("Issues Found:")
            print("="*50)
            for error in sorted(errors, key=lambda e: (e.severity != "error", str(e.file))):
                print(error)

        # Print coverage
        if coverage:
            print_coverage_report(coverage)

        # Summary
        print("="*50)
        print(f"Summary: {error_count} errors, {warning_count} warnings")

        if args.strict:
            sys.exit(1 if errors else 0)
        else:
            sys.exit(1 if error_count > 0 else 0)


if __name__ == "__main__":
    main()
