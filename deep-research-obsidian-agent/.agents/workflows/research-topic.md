---
description: >-
  Execute end-to-end multi-source deep research on a topic and output a single
  publication-grade Obsidian note in notes/.
---

# /research-topic

Execute comprehensive, multi-source deep research on the given topic and produce a single, publication-grade Obsidian Markdown note.

## Prerequisites

- Read and follow all rules in `.agents/rules/deep-research-obsidian.md`.

## Steps

### Step 1 — Research Decomposition

Run the **`research-decomposer`** skill on the user's topic.

- Produce a 7-pillar research blueprint.
- Each pillar must have 3–5 targeted research questions and concrete search queries.
- Do NOT proceed to web searches until the blueprint is complete and covers all 7 pillars.

### Step 2 — Multi-Source Investigation

Run the **`multi-source-investigator`** skill across all 7 pillars.

- Execute targeted searches using the queries from Step 1.
- Use `fetch_clean.py` on primary sources that need full-text extraction:
  ```bash
  python3 .agents/skills/multi-source-investigator/scripts/fetch_clean.py "<url>"
  ```
- Complete a **minimum of 2 search passes** (initial pass + gap-check pass).
- Cross-verify key claims across at least 2 independent sources.
- Build the complete numbered citation ledger with URLs, titles, authors, dates, and supported claims.

### Step 3 — Obsidian Note Synthesis

Run the **`obsidian-architect`** skill using the template at `.agents/skills/obsidian-architect/references/obsidian-template.md`.

- Generate `notes/<kebab-case-topic>.md` with:
  - Valid YAML frontmatter (title, dates, tags, aliases, status, sources_count).
  - Executive Summary callout.
  - All 7 pillar sections with substantive content.
  - At least 1 Mermaid diagram.
  - At least 1 comparison table (≥3 rows × ≥3 columns).
  - Inline `[N]` citations mapped to `## References`.
  - `[[Wikilinks]]` for key concepts and entities.

### Step 4 — Quality Audit

Run the **`research-auditor`** skill on `notes/<kebab-case-topic>.md`.

- Verify all 7 checks: pillar completeness, citation integrity, YAML validity, callout syntax, wikilink validity, table formatting, Mermaid syntax.
- Fix any defects directly in the file.
- Confirm all checks pass.

### Step 5 — Completion Summary

Present a concise completion summary to the user:

```
✅ Research complete: <Topic Title>

📄 Output: notes/<kebab-case-topic>.md
📊 Sources: <N> unique references cited
📏 Length: ~<N> words across 7 sections

🔑 Key Takeaways:
1. <Most significant finding>
2. <Second key insight>
3. <Third key insight>
```
