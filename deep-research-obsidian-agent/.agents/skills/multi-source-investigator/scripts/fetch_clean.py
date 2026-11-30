#!/usr/bin/env python3
"""
fetch_clean.py — Fetch a URL and extract clean readable text.

Zero-external-dependency script using only Python 3 standard library.
Strips scripts, styles, navigation, and HTML tags to produce clean text
suitable for agent consumption.

Usage:
    python3 fetch_clean.py "<url>"
"""

import re
import sys
import urllib.request
import urllib.error
from html.parser import HTMLParser

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------
MAX_OUTPUT_CHARS = 15_000
REQUEST_TIMEOUT = 15  # seconds
USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/131.0.0.0 Safari/537.36"
)

# Tags whose *entire content* (including children) should be discarded.
STRIP_TAGS = frozenset({"script", "style", "nav", "footer", "header", "noscript", "svg", "iframe"})

# Block-level tags that should insert a newline when they close.
BLOCK_TAGS = frozenset({
    "p", "div", "section", "article", "aside", "main",
    "h1", "h2", "h3", "h4", "h5", "h6",
    "li", "tr", "blockquote", "pre", "figure", "figcaption",
    "dt", "dd", "details", "summary",
})


# ---------------------------------------------------------------------------
# HTML → Plain-text parser
# ---------------------------------------------------------------------------
class HTMLTextExtractor(HTMLParser):
    """Custom HTMLParser that extracts visible text, skipping stripped tags."""

    def __init__(self):
        super().__init__()
        self._pieces: list[str] = []
        self._skip_depth: int = 0  # > 0 means inside a stripped tag

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        tag_lower = tag.lower()
        if tag_lower in STRIP_TAGS:
            self._skip_depth += 1
        if self._skip_depth == 0 and tag_lower in BLOCK_TAGS:
            self._pieces.append("\n")

    def handle_endtag(self, tag: str) -> None:
        tag_lower = tag.lower()
        if tag_lower in STRIP_TAGS and self._skip_depth > 0:
            self._skip_depth -= 1
        if self._skip_depth == 0 and tag_lower in BLOCK_TAGS:
            self._pieces.append("\n")

    def handle_data(self, data: str) -> None:
        if self._skip_depth == 0:
            self._pieces.append(data)

    def handle_entityref(self, name: str) -> None:
        if self._skip_depth == 0:
            from html import unescape
            self._pieces.append(unescape(f"&{name};"))

    def handle_charref(self, name: str) -> None:
        if self._skip_depth == 0:
            from html import unescape
            self._pieces.append(unescape(f"&#{name};"))

    def get_text(self) -> str:
        raw = "".join(self._pieces)
        # Normalize whitespace: collapse runs of spaces/tabs on each line,
        # then collapse multiple blank lines into at most two newlines.
        lines = [" ".join(line.split()) for line in raw.splitlines()]
        text = "\n".join(lines)
        text = re.sub(r"\n{3,}", "\n\n", text).strip()
        return text


# ---------------------------------------------------------------------------
# Fetch + extract pipeline
# ---------------------------------------------------------------------------
def fetch_and_clean(url: str) -> str:
    """Fetch *url* and return clean plain text."""
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=REQUEST_TIMEOUT) as resp:
        # Determine encoding from Content-Type header, default to utf-8.
        content_type = resp.headers.get("Content-Type", "")
        charset = "utf-8"
        for part in content_type.split(";"):
            part = part.strip()
            if part.lower().startswith("charset="):
                charset = part.split("=", 1)[1].strip().strip('"')
                break
        raw_bytes = resp.read()

    html_text = raw_bytes.decode(charset, errors="replace")

    parser = HTMLTextExtractor()
    parser.feed(html_text)
    clean = parser.get_text()

    # Cap output length.
    if len(clean) > MAX_OUTPUT_CHARS:
        clean = clean[:MAX_OUTPUT_CHARS] + "\n\n[... output truncated at ~15,000 characters ...]"

    return clean


# ---------------------------------------------------------------------------
# CLI entry point
# ---------------------------------------------------------------------------
def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python3 fetch_clean.py <url>", file=sys.stderr)
        sys.exit(1)

    url = sys.argv[1]
    try:
        text = fetch_and_clean(url)
        print(text)
    except urllib.error.HTTPError as exc:
        print(f"HTTP Error {exc.code}: {exc.reason} — {url}", file=sys.stderr)
        sys.exit(1)
    except urllib.error.URLError as exc:
        print(f"URL Error: {exc.reason} — {url}", file=sys.stderr)
        sys.exit(1)
    except Exception as exc:
        print(f"Error: {exc} — {url}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
