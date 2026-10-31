#!/usr/bin/env python3
"""
validate_citations.py: Verifies citation integrity, footnote alignment,
and arXiv link syntax in generated academic research reports.
Zero third-party dependencies; uses Python standard library only.
"""

import sys
import re
import argparse
from pathlib import Path

def validate_markdown_file(file_path: str) -> dict:
    """Analyze markdown content for citation and footnote integrity."""
    path = Path(file_path)
    if not path.is_file():
        return {
            "valid": False,
            "errors": [f"File not found: {file_path}"],
            "warnings": [],
            "stats": {}
        }

    content = path.read_text(encoding="utf-8")

    errors = []
    warnings = []

    # 1. Match footnote references: [^1], [^foo]
    # Distinguish between definitions `[^name]:` and callouts `[^name]`
    definitions = set(re.findall(r"^\[\^([a-zA-Z0-9_\-]+)\]:", content, re.MULTILINE))
    all_refs = set(re.findall(r"(?<!^)\[\^([a-zA-Z0-9_\-]+)\](?!:)", content))

    # Check for references without definitions
    missing_defs = all_refs - definitions
    if missing_defs:
        for ref in sorted(missing_defs):
            errors.append(f"Footnote reference '[^{ref}]' is used but lacks a matching definition '[^{ref}]:'")

    # Check for orphaned definitions (defined but never referenced in text)
    orphaned_defs = definitions - all_refs
    if orphaned_defs:
        for d in sorted(orphaned_defs):
            warnings.append(f"Footnote definition '[^{d}]:' exists but is never referenced in the body text")

    # 2. Check arXiv link format
    # Standard format: https://arxiv.org/abs/2312.00752 or 2312.00752v1
    arxiv_links = re.findall(r"arxiv\.org/abs/([0-9]{4}\.[0-9]{4,5}(?:v[0-9]+)?)", content, re.IGNORECASE)
    legacy_arxiv_links = re.findall(r"arxiv\.org/abs/([a-zA-Z\-]+/[0-9]{7})", content, re.IGNORECASE)
    total_arxiv = len(arxiv_links) + len(legacy_arxiv_links)

    if not definitions and not all_refs and total_arxiv == 0:
        warnings.append("Document does not contain any detected footnote citations or arXiv references")

    # 3. Check for unclosed KaTeX / LaTeX blocks
    # Block math: $$ ... $$
    double_dollars = len(re.findall(r"\$\$", content))
    if double_dollars % 2 != 0:
        errors.append("Unclosed LaTeX block math delimiter ($$). Odd number of '$$' detected.")

    # 4. Check for unclosed code fences
    fences = len(re.findall(r"^```", content, re.MULTILINE))
    if fences % 2 != 0:
        errors.append("Unclosed code fence block (```). Odd number of code fences detected.")

    is_valid = len(errors) == 0

    return {
        "valid": is_valid,
        "file": str(path.resolve()),
        "errors": errors,
        "warnings": warnings,
        "stats": {
            "footnote_references": len(all_refs),
            "footnote_definitions": len(definitions),
            "arxiv_citations_detected": total_arxiv,
            "total_lines": len(content.splitlines()),
            "character_count": len(content)
        }
    }

def main():
    parser = argparse.ArgumentParser(description="Validate citation and structural integrity of an academic report.")
    parser.add_argument("file", help="Path to markdown report file to inspect")
    parser.add_argument("--strict", action="store_true", help="Treat warnings as errors")
    args = parser.parse_args()

    report = validate_markdown_file(args.file)

    print("=" * 60)
    print(f"Citation & Quality Validation: {Path(args.file).name}")
    print("=" * 60)
    print(f"Status: {'PASSED' if report['valid'] and (not args.strict or not report['warnings']) else 'FAILED'}")
    print(f"Stats: {report['stats'].get('footnote_references', 0)} references, "
          f"{report['stats'].get('footnote_definitions', 0)} definitions, "
          f"{report['stats'].get('arxiv_citations_detected', 0)} arXiv links detected.")
    
    if report["warnings"]:
        print("\nWarnings:")
        for w in report["warnings"]:
            print(f"  [!] {w}")

    if report["errors"]:
        print("\nErrors:")
        for e in report["errors"]:
            print(f"  [x] {e}")

    print("=" * 60)

    if not report["valid"] or (args.strict and report["warnings"]):
        sys.exit(1)
    sys.exit(0)

if __name__ == "__main__":
    main()

