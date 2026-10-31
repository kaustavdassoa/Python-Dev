#!/usr/bin/env python3
"""
tests/test_fetch_arxiv.py: Unit tests for scripts/fetch_arxiv.py
Covers text normalization, Atom XML parsing, mocked network requests,
retry mechanisms, and CLI execution.
Zero external dependencies; uses Python standard library unittest.
"""

import unittest
from unittest.mock import patch, MagicMock
import xml.etree.ElementTree as ET
import json
import subprocess
import sys
import tempfile
from pathlib import Path

# Add scripts directory to sys.path to enable clean imports from tests/
SCRIPTS_DIR = Path(__file__).resolve().parent.parent / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from fetch_arxiv import clean_text, parse_entry, fetch_arxiv, ATOM_NS

SAMPLE_ATOM_XML = b"""<?xml version="1.0" encoding="UTF-8"?>
<feed xmlns="http://www.w3.org/2005/Atom" xmlns:arxiv="http://arxiv.org/schemas/atom">
  <entry>
    <id>http://arxiv.org/abs/2312.00752v2</id>
    <published>2023-12-01T18:00:00Z</published>
    <updated>2024-05-31T18:00:00Z</updated>
    <title>
      Mamba: Linear-Time Sequence Modeling
      with Selective State Spaces
    </title>
    <summary>
      Foundation models suffer from linear memory footprint.
      We introduce Mamba with selective state spaces.
    </summary>
    <author>
      <name>Albert Gu</name>
    </author>
    <author>
      <name>Tri Dao</name>
    </author>
    <arxiv:primary_category term="cs.LG" />
    <category term="cs.LG" />
    <category term="cs.AI" />
    <link title="pdf" href="https://arxiv.org/pdf/2312.00752.pdf" type="application/pdf" />
    <arxiv:doi>10.1234/test.doi</arxiv:doi>
  </entry>
</feed>
"""

class TestTextCleaning(unittest.TestCase):
    def test_clean_text_normalizes_whitespace(self):
        raw = "  Hello \n\n world \t\t from   arXiv!  "
        self.assertEqual(clean_text(raw), "Hello world from arXiv!")

    def test_clean_text_handles_empty(self):
        self.assertEqual(clean_text(""), "")
        self.assertEqual(clean_text(None), "")
        self.assertEqual(clean_text("   \n\t "), "")


class TestParseEntry(unittest.TestCase):
    def setUp(self):
        root = ET.fromstring(SAMPLE_ATOM_XML)
        self.entry_el = root.find('atom:entry', ATOM_NS)

    def test_parse_entry_extracts_all_fields(self):
        data = parse_entry(self.entry_el)
        
        self.assertEqual(data["arxiv_id"], "2312.00752v2")
        self.assertEqual(data["title"], "Mamba: Linear-Time Sequence Modeling with Selective State Spaces")
        self.assertIn("Albert Gu", data["authors"])
        self.assertIn("Tri Dao", data["authors"])
        self.assertEqual(data["primary_category"], "cs.LG")
        self.assertListEqual(data["categories"], ["cs.LG", "cs.AI"])
        self.assertEqual(data["abs_url"], "https://arxiv.org/abs/2312.00752v2")
        self.assertEqual(data["pdf_url"], "https://arxiv.org/pdf/2312.00752.pdf")
        self.assertEqual(data["doi"], "10.1234/test.doi")
        self.assertTrue(data["summary"].startswith("Foundation models suffer"))

    def test_parse_entry_handles_missing_optional_fields(self):
        minimal_xml = b"""<entry xmlns="http://www.w3.org/2005/Atom">
            <id>http://arxiv.org/abs/2401.99999</id>
            <title>Minimal Paper</title>
            <summary>Short summary.</summary>
        </entry>"""
        entry_el = ET.fromstring(minimal_xml)
        data = parse_entry(entry_el)

        self.assertEqual(data["arxiv_id"], "2401.99999")
        self.assertEqual(data["title"], "Minimal Paper")
        self.assertEqual(data["authors"], [])
        self.assertEqual(data["doi"], "")
        self.assertEqual(data["primary_category"], "")
        self.assertEqual(data["pdf_url"], "https://arxiv.org/pdf/2401.99999.pdf")


class TestFetchArxiv(unittest.TestCase):
    @patch('urllib.request.urlopen')
    def test_fetch_arxiv_success(self, mock_urlopen):
        mock_response = MagicMock()
        mock_response.read.return_value = SAMPLE_ATOM_XML
        mock_response.__enter__.return_value = mock_response
        mock_urlopen.return_value = mock_response

        papers = fetch_arxiv(query="mamba", max_results=1)

        self.assertEqual(len(papers), 1)
        self.assertEqual(papers[0]["arxiv_id"], "2312.00752v2")
        self.assertEqual(papers[0]["authors"], ["Albert Gu", "Tri Dao"])

        # Verify URL request format
        called_req = mock_urlopen.call_args[0][0]
        self.assertIn("export.arxiv.org/api/query", called_req.full_url)
        self.assertIn("max_results=1", called_req.full_url)
        self.assertIn("search_query=mamba", called_req.full_url)

    @patch('urllib.request.urlopen')
    @patch('time.sleep')
    def test_fetch_arxiv_retries_on_failure(self, mock_sleep, mock_urlopen):
        # Simulate failure twice, then success
        mock_success = MagicMock()
        mock_success.read.return_value = SAMPLE_ATOM_XML
        mock_success.__enter__.return_value = mock_success

        mock_urlopen.side_effect = [
            IOError("Connection reset"),
            IOError("Timeout"),
            mock_success
        ]

        papers = fetch_arxiv(query="test", max_results=1)

        self.assertEqual(len(papers), 1)
        self.assertEqual(mock_urlopen.call_count, 3)
        self.assertEqual(mock_sleep.call_count, 2)

    @patch('urllib.request.urlopen')
    @patch('time.sleep')
    def test_fetch_arxiv_raises_after_max_retries(self, mock_sleep, mock_urlopen):
        mock_urlopen.side_effect = IOError("Persistent network failure")

        with self.assertRaises(RuntimeError) as ctx:
            fetch_arxiv(query="fail_query", max_results=1)

        self.assertIn("Failed to query arXiv API after 3 attempts", str(ctx.exception))
        self.assertEqual(mock_urlopen.call_count, 3)


class TestCLIExecution(unittest.TestCase):
    def setUp(self):
        self.script_path = SCRIPTS_DIR / "fetch_arxiv.py"

    def test_cli_mock_flag(self):
        res = subprocess.run(
            [sys.executable, str(self.script_path), "--mock"],
            capture_output=True,
            text=True
        )
        self.assertEqual(res.returncode, 0)
        data = json.loads(res.stdout)
        self.assertIsInstance(data, list)
        self.assertGreaterEqual(len(data), 1)
        self.assertIn("arxiv_id", data[0])
        self.assertIn("title", data[0])

    def test_cli_mock_output_to_file(self):
        with tempfile.NamedTemporaryFile(suffix=".json", delete=False) as tmp:
            tmp_path = Path(tmp.name)

        try:
            res = subprocess.run(
                [sys.executable, str(self.script_path), "--mock", "--output", str(tmp_path)],
                capture_output=True,
                text=True
            )
            self.assertEqual(res.returncode, 0)
            self.assertTrue(tmp_path.is_file())
            content = json.loads(tmp_path.read_text(encoding="utf-8"))
            self.assertIsInstance(content, list)
            self.assertGreaterEqual(len(content), 1)
        finally:
            if tmp_path.exists():
                tmp_path.unlink()

    def test_cli_missing_arguments_fails(self):
        res = subprocess.run(
            [sys.executable, str(self.script_path)],
            capture_output=True,
            text=True
        )
        self.assertNotEqual(res.returncode, 0)
        self.assertIn("Error: Must specify either --query", res.stderr)


if __name__ == "__main__":
    unittest.main(verbosity=2)

