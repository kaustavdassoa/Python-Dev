# Deep Research Obsidian Agent

An agentic research framework that transforms any topic into a **single, exhaustive, citation-verified Obsidian Markdown note** saved to `notes/<kebab-case-topic>.md`.

Built around a `.agents/` configuration (rules, workflow, and four specialized skills), the system enforces a strict 4-stage pipeline—decomposition, multi-pass web investigation, Obsidian-native synthesis, and automated quality auditing—so every generated note is substantive, verifiable, and ready for an Obsidian vault.

---

## Key Features

- **7-Pillar Research Blueprint:** Every topic is systematically decomposed across Foundations, History, Architecture, Ecosystem, Comparative Trade-offs, Practical Applications, and Limitations/Future Trajectory before any search begins.
- **Multi-Pass Investigation & Triangulation:** Enforces at least 2 search passes (initial + gap-check), prioritizes primary sources, and cross-checks key claims across independent references.
- **Zero-Dependency Web Extractor:** Includes [`fetch_clean.py`](.agents/skills/multi-source-investigator/scripts/fetch_clean.py) (Python 3 standard library only) to strip HTML boilerplate and extract clean readable text from primary sources.
- **Obsidian-Native Synthesis:** Produces notes with valid YAML frontmatter, `> [!abstract]` / `> [!info]` / `> [!tip]` / `> [!warning]` callouts, `[[Wikilinks]]`, Mermaid diagrams, comparison tables, and numbered inline citations.
- **Mandatory Quality Gate:** Audits every generated note across 7 verification checks (including bidirectional citation integrity) and fixes defects directly before completion.

---

## Architecture

The agent is governed by a central charter in [`.agents/rules/deep-research-obsidian.md`](.agents/rules/deep-research-obsidian.md) and orchestrated end-to-end by the `/research-topic` workflow in [`.agents/workflows/research-topic.md`](.agents/workflows/research-topic.md).

### 4-Stage Pipeline

```mermaid
flowchart TD
    U["User Topic"] --> S1["Stage 1: research-decomposer"]
    S1 -->|"7-Pillar Blueprint & Search Queries"| S2["Stage 2: multi-source-investigator"]
    S2 -->|"Pass 1 Searches + fetch_clean.py"| GC{"Gap-Check Pass 2"}
    GC -->|"Gaps Found"| S2
    GC -->|"Verified Citation Ledger"| S3["Stage 3: obsidian-architect"]
    S3 -->|"Synthesized Note using obsidian-template.md"| S4["Stage 4: research-auditor"]
    S4 -->|"Fails Any of 7 Checks"| FIX["Fix Defects Directly in File"]
    FIX --> S4
    S4 -->|"All 7 Checks PASS"| OUT["notes/<kebab-case-topic>.md"]
```

### Governance & Hard Constraints

Defined in [`.agents/rules/deep-research-obsidian.md`](.agents/rules/deep-research-obsidian.md):

1. **Single-File Output:** Every topic is delivered in one self-contained Markdown file (`notes/<kebab-case-topic>.md`), never split across multiple files.
2. **No Placeholders:** `TODO`, `TBD`, `PLACEHOLDER`, and stub sections are forbidden.
3. **Substance Over Filler:** Prioritizes mechanisms, architectures, benchmarks, version numbers, dates, and case studies over generic prose.
4. **Citation Required:** Every factual claim, statistic, date, or benchmark must map to a numbered entry in `## References`.
5. **Obsidian Compatibility:** Valid YAML frontmatter, Obsidian callouts, Mermaid diagrams, `[[Wikilinks]]`, and Markdown tables.

---

## Repository & Skill Structure

```text
deep-research-obsidian-agent/
├── .agents/
│   ├── rules/
│   │   └── deep-research-obsidian.md          # Agent charter, pipeline rules & hard constraints
│   ├── workflows/
│   │   └── research-topic.md                  # /research-topic end-to-end workflow
│   └── skills/
│       ├── research-decomposer/
│       │   └── SKILL.md                       # Stage 1: 7-pillar blueprint & query generator
│       ├── multi-source-investigator/
│       │   ├── SKILL.md                       # Stage 2: multi-pass search & citation ledger
│       │   └── scripts/
│       │       └── fetch_clean.py             # Stdlib HTML-to-text extractor (15k char cap)
│       ├── obsidian-architect/
│       │   ├── SKILL.md                       # Stage 3: Obsidian formatting & synthesis rules
│       │   └── references/
│       │       └── obsidian-template.md       # Canonical 7-pillar Obsidian note template
│       └── research-auditor/
│           └── SKILL.md                       # Stage 4: 7-point quality gate & auto-fixer
└── notes/
    ├── .gitkeep
    └── model-context-protocol.md              # Example generated research note
```

### Skill Breakdown

| Stage | Skill | Purpose | Key Artifacts & Outputs |
|---|---|---|---|
| **1** | `research-decomposer` | Deconstructs any topic into 7 mandatory pillars with 3–5 non-overlapping questions and concrete search queries per pillar. | Structured 7-pillar blueprint (blocks web search until complete). |
| **2** | `multi-source-investigator` | Runs pillar-by-pillar searches, extracts full text from primary sources, executes a mandatory Pass 2 gap-check, and triangulates claims across $\ge 2$ sources. | Numbered citation ledger (`[1]`, `[2]`, ...) with URL, author/publisher, date, and supported claims. |
| **3** | `obsidian-architect` | Synthesizes the verified findings and citation ledger into a publication-grade Obsidian note using `obsidian-template.md`. | `notes/<kebab-case-topic>.md` with YAML, callouts, Mermaid, tables, wikilinks, and `## References`. |
| **4** | `research-auditor` | Runs 7 strict verification checks (pillar completeness, bidirectional citation integrity, YAML, callouts, wikilinks, tables, Mermaid) and repairs issues in-place. | Passing 7-check Audit Report and finalized note. |

#### Helper Script: `fetch_clean.py`

Located at [`.agents/skills/multi-source-investigator/scripts/fetch_clean.py`](.agents/skills/multi-source-investigator/scripts/fetch_clean.py), this zero-dependency Python 3 script uses `urllib.request` and `html.parser` to fetch a URL, discard `script`, `style`, `nav`, `footer`, `header`, `noscript`, `svg`, and `iframe` tags, normalize whitespace, and return clean text capped at `15,000` characters (`15s` request timeout).

---

## How to Use

### Prerequisites

- **Agentic IDE / CLI** that loads `.agents/rules/`, `.agents/skills/`, and `.agents/workflows/` (e.g., Antigravity).
- **Python 3** (standard library only; no `pip install` required) for `fetch_clean.py`.
- **Obsidian** (optional, recommended) to open `notes/` as a vault or folder and render callouts, Mermaid diagrams, and `[[Wikilinks]]`.

### 1. Run End-to-End Research (`/research-topic`)

Trigger the workflow in your agent chat using the slash command or by asking the agent to research a topic:

```text
/research-topic Distributed Consensus Algorithms (Raft vs Paxos)
```

Or in natural language:

```text
Research "WebAssembly System Interface (WASI)" and generate an Obsidian note.
```

The agent will automatically:
1. Build the 7-pillar blueprint (`research-decomposer`).
2. Run multi-pass web searches and extract primary sources (`multi-source-investigator`).
3. Write `notes/<kebab-case-topic>.md` following `obsidian-template.md` (`obsidian-architect`).
4. Audit and fix any structural, syntax, or citation defects (`research-auditor`).
5. Present a completion summary with output path, source count, word count, and 3 key takeaways.

### 2. Use Individual Skills or Scripts Standalone

Each skill can also be invoked independently for targeted tasks:

- **Plan research only:** Ask the agent to run `research-decomposer` on a topic to get a 7-pillar question and query blueprint.
- **Extract clean text from a URL:** Run `fetch_clean.py` directly from the terminal:
  ```bash
  python3 .agents/skills/multi-source-investigator/scripts/fetch_clean.py "https://example.com/article"
  ```
- **Format existing notes for Obsidian:** Ask the agent to apply `obsidian-architect` using [`.agents/skills/obsidian-architect/references/obsidian-template.md`](.agents/skills/obsidian-architect/references/obsidian-template.md).
- **Audit an existing note:** Ask the agent to run `research-auditor` on any file in `notes/` to verify bidirectional citations, YAML frontmatter, Mermaid syntax, tables, and callouts.

### 3. Customization

- **Note Structure & Styling:** Edit [`.agents/skills/obsidian-architect/references/obsidian-template.md`](.agents/skills/obsidian-architect/references/obsidian-template.md) to change default YAML properties, section headings, or callout patterns.
- **Fetcher Limits:** Adjust `MAX_OUTPUT_CHARS` (default `15_000`) or `REQUEST_TIMEOUT` (default `15`) in [`.agents/skills/multi-source-investigator/scripts/fetch_clean.py`](.agents/skills/multi-source-investigator/scripts/fetch_clean.py).
- **Research Pillars & Rules:** Modify [`.agents/skills/research-decomposer/SKILL.md`](.agents/skills/research-decomposer/SKILL.md) and [`.agents/rules/deep-research-obsidian.md`](.agents/rules/deep-research-obsidian.md) to add domain-specific pillars or constraints.

---

## Example Output

See [`notes/model-context-protocol.md`](notes/model-context-protocol.md) for a complete, audited example generated by this pipeline (YAML frontmatter, executive summary callout, 7 pillar sections, Mermaid diagrams, comparison tables, wikilinks, and 18 numbered references).
