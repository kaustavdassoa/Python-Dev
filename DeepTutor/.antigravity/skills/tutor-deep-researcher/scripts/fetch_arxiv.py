#!/usr/bin/env python3
"""
fetch_arxiv.py: Deterministic CLI tool for querying the official arXiv API.
Zero third-party dependencies; uses Python standard library only.
"""

import sys
import argparse
import json
import urllib.request
import urllib.parse
import xml.etree.ElementTree as ET
import time

ATOM_NS = {'atom': 'http://www.w3.org/2005/Atom', 'arxiv': 'http://arxiv.org/schemas/atom'}

def clean_text(text: str) -> str:
    """Normalize whitespace and strip extraneous newlines."""
    if not text:
        return ""
    return " ".join(text.strip().split())

def parse_entry(entry: ET.Element) -> dict:
    """Parse an individual <entry> element from the arXiv Atom XML response."""
    id_el = entry.find('atom:id', ATOM_NS)
    raw_id = id_el.text.strip() if id_el is not None and id_el.text else ""
    # arXiv IDs in id tag are typically 'http://arxiv.org/abs/2312.00752v2'
    arxiv_id = raw_id.split('/abs/')[-1] if '/abs/' in raw_id else raw_id

    title_el = entry.find('atom:title', ATOM_NS)
    title = clean_text(title_el.text) if title_el is not None and title_el.text else ""

    summary_el = entry.find('atom:summary', ATOM_NS)
    summary = clean_text(summary_el.text) if summary_el is not None and summary_el.text else ""

    published_el = entry.find('atom:published', ATOM_NS)
    published = published_el.text.strip() if published_el is not None and published_el.text else ""

    updated_el = entry.find('atom:updated', ATOM_NS)
    updated = updated_el.text.strip() if updated_el is not None and updated_el.text else ""

    authors = []
    for author_el in entry.findall('atom:author', ATOM_NS):
        name_el = author_el.find('atom:name', ATOM_NS)
        if name_el is not None and name_el.text:
            authors.append(clean_text(name_el.text))

    categories = []
    primary_cat = ""
    prim_el = entry.find('arxiv:primary_category', ATOM_NS)
    if prim_el is not None and 'term' in prim_el.attrib:
        primary_cat = prim_el.attrib['term']

    for cat_el in entry.findall('atom:category', ATOM_NS):
        if 'term' in cat_el.attrib:
            categories.append(cat_el.attrib['term'])

    pdf_url = ""
    for link_el in entry.findall('atom:link', ATOM_NS):
        if link_el.attrib.get('title') == 'pdf':
            pdf_url = link_el.attrib.get('href', '')
            break

    doi_el = entry.find('arxiv:doi', ATOM_NS)
    doi = clean_text(doi_el.text) if doi_el is not None and doi_el.text else ""

    abs_url = f"https://arxiv.org/abs/{arxiv_id}" if arxiv_id else ""

    return {
        "arxiv_id": arxiv_id,
        "title": title,
        "authors": authors,
        "summary": summary,
        "published": published,
        "updated": updated,
        "primary_category": primary_cat,
        "categories": categories,
        "abs_url": abs_url,
        "pdf_url": pdf_url or f"https://arxiv.org/pdf/{arxiv_id}.pdf",
        "doi": doi
    }

def fetch_arxiv(query: str = "", id_list: str = "", max_results: int = 5,
                sort_by: str = "relevance", sort_order: str = "descending") -> list:
    """Execute query against arXiv Atom API and return parsed list of papers."""
    base_url = "http://export.arxiv.org/api/query?"
    params = {
        "max_results": str(max_results),
        "sortBy": sort_by,
        "sortOrder": sort_order
    }
    if query:
        params["search_query"] = query
    if id_list:
        params["id_list"] = id_list

    url = base_url + urllib.parse.urlencode(params)
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "Antigravity-DeepTutor-Client/1.0 (academic research pilot)"}
    )

    max_retries = 3
    last_err = None
    for attempt in range(max_retries):
        try:
            with urllib.request.urlopen(req, timeout=15) as resp:
                xml_data = resp.read()
                root = ET.fromstring(xml_data)
                entries = []
                for entry_el in root.findall('atom:entry', ATOM_NS):
                    entries.append(parse_entry(entry_el))
                return entries
        except Exception as e:
            last_err = e
            time.sleep(1.5 * (attempt + 1))

    raise RuntimeError(f"Failed to query arXiv API after {max_retries} attempts: {last_err}")

def main():
    parser = argparse.ArgumentParser(description="Query arXiv API and output structured paper metadata.")
    parser.add_argument("--query", "-q", default="", help="Search query string (supports 'all:query', 'ti:title', 'au:author')")
    parser.add_argument("--id-list", "-i", default="", help="Comma-separated arXiv IDs (e.g. '2312.00752,1706.03762')")
    parser.add_argument("--max-results", "-m", type=int, default=5, help="Maximum number of papers to fetch (default: 5)")
    parser.add_argument("--sort-by", choices=["relevance", "lastUpdatedDate", "submittedDate"], default="relevance")
    parser.add_argument("--sort-order", choices=["ascending", "descending"], default="descending")
    parser.add_argument("--mock", action="store_true", help="Return offline mock test papers (useful for sandboxed test suites)")
    parser.add_argument("--output", "-o", default="", help="Path to output JSON file. If omitted, prints to stdout.")
    
    args = parser.parse_args()

    if args.mock:
        mock_data = [
            {
                "arxiv_id": "2312.00752v2",
                "title": "Mamba: Linear-Time Sequence Modeling with Selective State Spaces",
                "authors": ["Albert Gu", "Tri Dao"],
                "summary": "Foundation models, now mostly based on the Transformer architecture, suffer from linear memory footprint and quadratic compute during training and inference. We introduce Mamba, a new architecture based on Selective State Spaces...",
                "published": "2023-12-01T18:00:00Z",
                "updated": "2024-05-31T18:00:00Z",
                "primary_category": "cs.LG",
                "categories": ["cs.LG", "cs.AI", "cs.CL"],
                "abs_url": "https://arxiv.org/abs/2312.00752",
                "pdf_url": "https://arxiv.org/pdf/2312.00752.pdf",
                "doi": ""
            },
            {
                "arxiv_id": "2405.21060v1",
                "title": "Transformers are SSMs: Generalized Models and Efficient Algorithms Through Structured State Space Duality",
                "authors": ["Tri Dao", "Albert Gu"],
                "summary": "We establish a theoretical connection between State Space Models (SSMs) and variants of attention (linear and structured attention) through the lens of Structured State Space Duality (SSD)...",
                "published": "2024-05-31T18:00:00Z",
                "updated": "2024-05-31T18:00:00Z",
                "primary_category": "cs.LG",
                "categories": ["cs.LG", "cs.AI"],
                "abs_url": "https://arxiv.org/abs/2405.21060",
                "pdf_url": "https://arxiv.org/pdf/2405.21060.pdf",
                "doi": ""
            }
        ]
        formatted_json = json.dumps(mock_data, indent=2, ensure_ascii=False)
        if args.output:
            with open(args.output, "w", encoding="utf-8") as f:
                f.write(formatted_json)
            print(f"Saved {len(mock_data)} mock papers to {args.output}")
        else:
            print(formatted_json)
        return

    if not args.query and not args.id_list:
        sys.stderr.write("Error: Must specify either --query, --id-list, or --mock\n")
        sys.exit(1)

    try:
        results = fetch_arxiv(
            query=args.query,
            id_list=args.id_list,
            max_results=args.max_results,
            sort_by=args.sort_by,
            sort_order=args.sort_order
        )

        formatted_json = json.dumps(results, indent=2, ensure_ascii=False)
        if args.output:
            with open(args.output, "w", encoding="utf-8") as f:
                f.write(formatted_json)
            print(f"Successfully fetched {len(results)} papers and saved to {args.output}")
        else:
            print(formatted_json)

    except Exception as e:
        sys.stderr.write(f"Execution Error: {e}\n")
        sys.exit(1)

if __name__ == "__main__":
    # Ensure UTF-8 output on Windows consoles to prevent charmap/cp1252 encode errors on Greek math symbols
    if hasattr(sys.stdout, 'reconfigure'):
        try:
            sys.stdout.reconfigure(encoding='utf-8', errors='replace')
        except Exception:
            pass
    main()
