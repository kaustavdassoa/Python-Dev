#!/usr/bin/env python3
"""
tests/test_validate_citations.py: Unit tests for scripts/validate_citations.py
Covers footnote checking, arXiv regex detection, LaTeX delimiter validation,
and markdown structure linter.
"""

import unittest
import tempfile
import sys
from pathlib import Path

# Add scripts directory to sys.path to enable clean imports from tests/
SCRIPTS_DIR = Path(__file__).resolve().parent.parent / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from validate_citations import validate_markdown_file

class TestValidateCitations(unittest.TestCase):
    def test_valid_document_passes(self):
        doc = """# Title
This is a test claim [^1].
And another test claim [^2].

## Citations
[^1]: Author, A. (2024). arXiv:[2312.00752](https://arxiv.org/abs/2312.00752)
[^2]: Author, B. (2024). Some paper.
"""
        with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False, encoding="utf-8") as f:
            f.write(doc)
            f_path = Path(f.name)

        try:
            res = validate_markdown_file(str(f_path))
            self.assertTrue(res["valid"])
            self.assertEqual(len(res["errors"]), 0)
            self.assertEqual(res["stats"]["footnote_references"], 2)
            self.assertEqual(res["stats"]["footnote_definitions"], 2)
            self.assertEqual(res["stats"]["arxiv_citations_detected"], 1)
        finally:
            f_path.unlink()

    def test_missing_footnote_definition_fails(self):
        doc = "This claim [^missing] has no matching definition."
        with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False, encoding="utf-8") as f:
            f.write(doc)
            f_path = Path(f.name)

        try:
            res = validate_markdown_file(str(f_path))
            self.assertFalse(res["valid"])
            self.assertTrue(any("missing" in err for err in res["errors"]))
        finally:
            f_path.unlink()

    def test_unclosed_latex_block_fails(self):
        doc = """# LaTeX Test
$$
x = y + 1
Notice there is no closing double dollar delimiter.
"""
        with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False, encoding="utf-8") as f:
            f.write(doc)
            f_path = Path(f.name)

        try:
            res = validate_markdown_file(str(f_path))
            self.assertFalse(res["valid"])
            self.assertTrue(any("Unclosed LaTeX" in err for err in res["errors"]))
        finally:
            f_path.unlink()

    def test_unclosed_code_fence_fails(self):
        doc = """# Code Test
```python
def foo():
    pass
"""
        with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False, encoding="utf-8") as f:
            f.write(doc)
            f_path = Path(f.name)

        try:
            res = validate_markdown_file(str(f_path))
            self.assertFalse(res["valid"])
            self.assertTrue(any("Unclosed code fence" in err for err in res["errors"]))
        finally:
            f_path.unlink()

if __name__ == "__main__":
    unittest.main(verbosity=2)

