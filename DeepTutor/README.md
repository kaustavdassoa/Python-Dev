# DeepTutor: Agentic Learning & Research Suite for Google Antigravity

[![Python Version](https://img.shields.io/badge/Python-3.12+-blue.svg)](https://www.python.org/)
[![Platform](https://img.shields.io/badge/Platform-Google%20Antigravity-4285F4.svg)](https://github.com/HKUDS/DeepTutor)
[![Tests](https://img.shields.io/badge/Tests-14%2F14%20Passing-brightgreen.svg)]()
[![License](https://img.shields.io/badge/License-Apache%202.0-orange.svg)](LICENSE)

An agent-native lifelong personalized tutoring and deep academic research suite, reverse-engineered and ported from the open-source **[HKUDS/DeepTutor](https://github.com/HKUDS/DeepTutor)** project into modular **Google Antigravity Agent Skills**.

---

## Table of Contents
- [Overview](#overview)
- [Key Features](#key-features)
- [Architecture & Skill Suite](#architecture--skill-suite)
- [Pilot Skill: `tutor-deep-researcher`](#pilot-skill-tutor-deep-researcher)
- [Directory Layout](#directory-layout)
- [Prerequisites](#prerequisites)
- [Getting Started](#getting-started)
- [CLI Reference](#cli-reference)
- [Testing & Quality Assurance](#testing--quality-assurance)
- [Antigravity Agent Usage](#antigravity-agent-usage)
- [Implementation Roadmap](#implementation-roadmap)
- [Troubleshooting](#troubleshooting)
- [License & Acknowledgments](#license--acknowledgments)

---

## Overview

Traditional AI tutoring and research tools often rely on static chat wrappers or monolithic web applications that overload context windows and fail to maintain structured mathematical and citation rigor. 

**DeepTutor on Antigravity** transforms the capabilities of HKUDS/DeepTutor into composable, single-responsibility **Google Antigravity Skills**. Built around the **`Plan -> Execute -> Verify -> Iterate`** loop, it leverages:
- **Context-Isolated Sub-Agents** to parallelize literature scouting without flooding the primary session.
- **Deterministic Standard-Library CLI Tools** for zero-dependency API querying and linting.
- **Multi-Resolution Workspace Storage** (`.deeptutor/`) for persistent learner profiles and concept dependency DAGs.
- **Publication-Grade Markdown Artifacts** featuring KaTeX equations, comparative synthesis matrices, and traceable citation footnotes.

---

## Key Features

* **Multi-Agent Academic Deep Research**: Decomposes complex STEM and AI queries across 4 orthogonal dimensions (*Mechanisms*, *Architectures*, *Benchmarks*, and *Frontiers*), scouting literature in parallel.
* **Deterministic arXiv API Pipeline**: Zero-dependency CLI tool ([`fetch_arxiv.py`](file:///e:/GitHub/DeepTutor/.antigravity/skills/tutor-deep-researcher/scripts/fetch_arxiv.py)) that queries official arXiv Atom feeds, normalizes metadata, and supports offline test mocks.
* **Automated Citation & LaTeX Linter**: Dedicated quality-assurance tool ([`validate_citations.py`](file:///e:/GitHub/DeepTutor/.antigravity/skills/tutor-deep-researcher/scripts/validate_citations.py)) verifying footnote pairs, arXiv links, and unclosed `$$` math delimiters before user delivery.
* **Production-Grade Test Suite**: Comprehensive `unittest` test suite with 100% pass rates covering mocked network retries, XML parsing, and CLI parameter handling.
* **Zero Bloat / Zero Daemon**: Operates entirely within the Antigravity workspace environment without requiring Docker, background servers, or heavyweight microservices.

---

## Architecture & Skill Suite

DeepTutor's capabilities are decoupled into 5 modular Antigravity Skills:

```mermaid
flowchart TD
    subgraph Antigravity_Workspace["Google Antigravity Workspace Environment"]
        Orchestrator["Primary Agent Orchestrator"]
        
        subgraph Skill_Suite["Modular Skill Suite (.antigravity/skills/)"]
            S1["tutor-deep-researcher (PILOT IMPLEMENTED)<br>Academic Survey & Literature Mining"]
            S2["tutor-rag-ingest<br>PyMuPDF4LLM + Hybrid FAISS/LightRAG"]
            S3["tutor-socratic-solver<br>Scaffolded Problem Solving & Prover Sub-Agent"]
            S4["tutor-assessment-engine<br>Bloom-Calibrated Quiz Synthesis & Grading"]
            S5["tutor-memory-tracker<br>L1/L2/L3 Multi-Resolution Student Profile"]
        end
        
        subgraph SubAgents["Parallel Sub-Agents"]
            SA1["Research Scout 1<br>(Theory & Mechanisms)"]
            SA2["Research Scout 2<br>(Empirical Benchmarks)"]
            SA3["Research Scout 3<br>(Edge Cases & Frontiers)"]
        end
        
        subgraph Artifacts["Persistent Artifacts"]
            Art1["Research Surveys & Reports (.md)"]
            Art2["Generative UI Quiz Cards (.html)"]
            Art3["Derivation Graphs & Proofs (KaTeX/Mermaid)"]
        end
    end

    Orchestrator --> S1
    Orchestrator --> S2
    Orchestrator --> S3
    Orchestrator --> S4
    Orchestrator --> S5
    
    S1 --> SA1
    S1 --> SA2
    S1 --> SA3
    
    SA1 --> Art1
    SA2 --> Art1
    SA3 --> Art1
```

---

## Pilot Skill: `tutor-deep-researcher`

The pilot skill [`tutor-deep-researcher`](file:///e:/GitHub/DeepTutor/.antigravity/skills/tutor-deep-researcher/SKILL.md) replicates DeepTutor’s 4-stage research loop:

1. **Stage 1: 4-Axis Decomposition**  
   Reads [`references/decomposition_taxonomy.md`](file:///e:/GitHub/DeepTutor/.antigravity/skills/tutor-deep-researcher/references/decomposition_taxonomy.md) to partition queries into *Theoretical Foundations*, *Architectural Mechanics*, *Empirical Benchmarks*, and *Failure Modes*.
2. **Stage 2: Parallel Literature Scouting**  
   Spawns parallel `research` subagents to search arXiv and academic sources without polluting orchestrator context.
3. **Stage 3: Cross-Examination Matrix**  
   Correlates claims, checks token efficiency vs accuracy, and compiles comparative Markdown tables.
4. **Stage 4: Artifact Generation & Validation**  
   Emits a publication-grade report into `<conversation-id>/research_report_<topic>.md` following [`references/academic_report_template.md`](file:///e:/GitHub/DeepTutor/.antigravity/skills/tutor-deep-researcher/references/academic_report_template.md), then runs [`validate_citations.py`](file:///e:/GitHub/DeepTutor/.antigravity/skills/tutor-deep-researcher/scripts/validate_citations.py) to guarantee zero broken references.

---

## Directory Layout

```text
DeepTutor/
├── .antigravity/
│   └── skills/
│       └── tutor-deep-researcher/
│           ├── SKILL.md                          # Antigravity skill triggers & execution instructions
│           ├── scripts/                          # Operational CLI tools
│           │   ├── fetch_arxiv.py                # arXiv Atom API query client (Zero dependencies)
│           │   └── validate_citations.py         # Citation, footnote & LaTeX validator
│           ├── tests/                            # Production unit test suite
│           │   ├── __init__.py                   # Test discovery package marker
│           │   ├── test_fetch_arxiv.py           # Unit tests for fetch_arxiv.py
│           │   └── test_validate_citations.py    # Unit tests for validate_citations.py
│           ├── references/                       # Specification guidelines & templates
│           │   ├── academic_report_template.md   # Standardized survey structure
│           │   └── decomposition_taxonomy.md     # 4-axis topic decomposition framework
│           └── examples/                         # Golden-standard sample artifacts
│               └── sample_survey_mamba_transformers.md
├── .plan/
│   └── tutor-deep-researcher.md                  # Milestone tracking & implementation roadmap
├── Hybrid_Reasoning_Agents_papers.json           # Sample JSON metadata output
├── Hybrid_Reasoning_Agents_papers_DirectHit.json # Direct arXiv match output
└── README.md                                     # Project documentation
```

---

## Prerequisites

- **Operating System**: Windows, Linux, or macOS
- **Python**: `Python 3.12+`
- **Environment**: Conda environment named **`pyEnv3.12`**
  ```powershell
  # Conda environment path
  C:\Users\Dell\.conda\envs\pyEnv3.12\python.exe
  ```
- **Dependencies**: None for the core pilot! All CLI tools and test suites are built exclusively with Python's standard library (`urllib`, `xml.etree.ElementTree`, `json`, `argparse`, `unittest`, `re`, `pathlib`).

---

## Getting Started

### 1. Verify Your Python Environment
Ensure `pyEnv3.12` is accessible:
```powershell
& "C:\Users\Dell\.conda\envs\pyEnv3.12\python.exe" --version
# Expected: Python 3.12.x
```

### 2. Run the Full Unit Test Suite
Verify that all 14 unit tests pass cleanly:
```powershell
& "C:\Users\Dell\.conda\envs\pyEnv3.12\python.exe" -m unittest discover -s .antigravity/skills/tutor-deep-researcher/tests/ -p "test_*.py" -v
```

### 3. Fetch Research Papers from arXiv
Fetch papers matching an exact title:
```powershell
& "C:\Users\Dell\.conda\envs\pyEnv3.12\python.exe" .antigravity/skills/tutor-deep-researcher/scripts/fetch_arxiv.py --query 'ti:"Hybrid Reasoning Agents"' --max-results 2
```

### 4. Validate a Research Report
Validate the structural and citation integrity of any Markdown report:
```powershell
& "C:\Users\Dell\.conda\envs\pyEnv3.12\python.exe" .antigravity/skills/tutor-deep-researcher/scripts/validate_citations.py .antigravity/skills/tutor-deep-researcher/examples/sample_survey_mamba_transformers.md
```

---

## CLI Reference

### `fetch_arxiv.py`
Queries the official arXiv Atom XML API and outputs structured JSON metadata.

```text
usage: fetch_arxiv.py [-h] [--query QUERY] [--id-list ID_LIST]
                      [--max-results MAX_RESULTS]
                      [--sort-by {relevance,lastUpdatedDate,submittedDate}]
                      [--sort-order {ascending,descending}] [--mock]
                      [--output OUTPUT]
```

#### Options:
| Flag | Short | Type | Description |
| :--- | :--- | :--- | :--- |
| `--query` | `-q` | `string` | Search query. Supports field prefixes (`ti:`, `au:`, `abs:`, `cat:`, `all:`) and boolean operators (`AND`, `OR`, `ANDNOT`). |
| `--id-list` | `-i` | `string` | Comma-separated list of arXiv IDs (e.g. `2312.00752,2610.18861`). |
| `--max-results` | `-m` | `int` | Maximum papers to retrieve (default: `5`). |
| `--sort-by` | | `string` | Sorting field: `relevance`, `lastUpdatedDate`, or `submittedDate`. |
| `--sort-order`| | `string` | Sort order: `ascending` or `descending` (default: `descending`). |
| `--mock` | | `flag` | Returns offline mock data for sandboxed environments and unit tests. |
| `--output` | `-o` | `filepath`| Path to save JSON output. If omitted, prints to `stdout`. |

#### Query Syntax Examples:
* **Exact Title Match**: `--query 'ti:"FlashAttention"'`
* **Author + Category**: `--query 'au:"Albert Gu" AND cat:cs.LG'`
* **Direct ID Lookup**: `--id-list "2610.18861"`
* **Exclude Terms**: `--query 'ti:transformer ANDNOT ti:vision'`

---

### `validate_citations.py`
Validates that markdown documents adhere to rigorous academic citation standards and have valid LaTeX blocks.

```text
usage: validate_citations.py [-h] [--strict] file
```

#### Options:
| Argument / Flag | Description |
| :--- | :--- |
| `file` | Path to the `.md` file to analyze. |
| `--strict` | Treats warnings (such as orphaned footnote definitions) as fatal errors, returning exit code `1`. |

#### Quality Checks Performed:
1. **Footnote Pairing**: Ensures every `[^n]` callout in text has a matching `[^n]:` definition at the bottom.
2. **Orphan Footnotes**: Identifies bibliography entries that are never cited in text.
3. **arXiv Link Validation**: Verifies that references use valid `https://arxiv.org/abs/...` links.
4. **LaTeX Block Math**: Checks that block math `$$` delimiters are properly closed.
5. **Code Fences**: Checks that markdown ```` ``` ```` fences are properly paired.

---

## Testing & Quality Assurance

All test files are isolated in the [`tests/`](file:///e:/GitHub/DeepTutor/.antigravity/skills/tutor-deep-researcher/tests/) directory and run under standard Python `unittest`.

### Run Test Suite
```powershell
& "C:\Users\Dell\.conda\envs\pyEnv3.12\python.exe" -m unittest discover -s .antigravity/skills/tutor-deep-researcher/tests/ -p "test_*.py" -v
```

### Test Coverage Breakdown:
| Test File | Test Case | Description |
| :--- | :--- | :--- |
| `test_fetch_arxiv.py` | `TestTextCleaning` | Tests normalization of mixed newlines, tabs, and Unicode spaces. |
| `test_fetch_arxiv.py` | `TestParseEntry` | Verifies XML extraction for complete and partial arXiv Atom entries. |
| `test_fetch_arxiv.py` | `TestFetchArxiv` | Mocks `urllib.request.urlopen` to test successful response parsing. |
| `test_fetch_arxiv.py` | `TestFetchArxivRetries`| Simulates network drops to assert exponential backoff and retry behavior. |
| `test_fetch_arxiv.py` | `TestCLIExecution` | Asserts CLI flags (`--mock`, `--output`, missing arguments). |
| `test_validate_citations.py` | `test_valid_document` | Asserts that a correctly cited document passes with zero errors. |
| `test_validate_citations.py` | `test_missing_footnote`| Catches unanchored footnote references. |
| `test_validate_citations.py` | `test_unclosed_latex` | Catches unpaired `$$` math delimiters. |
| `test_validate_citations.py` | `test_unclosed_fence` | Catches unclosed ```` ``` ```` code blocks. |

---

## Antigravity Agent Usage

When interacting with an Antigravity AI Agent in this workspace, the agent automatically discovers the skill via `.antigravity/skills/tutor-deep-researcher/SKILL.md`.

### Trigger Prompts:
You can trigger the skill by asking:
> *"Perform a deep academic literature review on **Selective State Spaces vs Linear Attention** using the `tutor-deep-researcher` skill."*

> *"Conduct a state-of-the-art survey on **Hybrid Reasoning Agents** (arXiv:2610.18861), compile a comparative matrix, and validate the report."*

### Agent Delegation Contract:
1. The primary agent reads [`references/decomposition_taxonomy.md`](file:///e:/GitHub/DeepTutor/.antigravity/skills/tutor-deep-researcher/references/decomposition_taxonomy.md) to decompose the topic.
2. It launches parallel `research` subagents via `invoke_subagent`.
3. Subagents collect verified paper metadata using `fetch_arxiv.py` and web search.
4. The primary agent writes the synthesized report to `<conversation-id>/research_report_<topic>.md`.
5. It runs `validate_citations.py --strict` to verify citation validity before presenting findings to you.

---

## Implementation Roadmap

- [x] **Phase 1: Architecture Blueprint & Deconstruction Plan**
- [x] **Phase 2: Pilot Skill Scaffolding (`tutor-deep-researcher`)**
  - [x] Deterministic arXiv API client (`scripts/fetch_arxiv.py`)
  - [x] Citation & LaTeX linter (`scripts/validate_citations.py`)
  - [x] Reference templates & decomposition taxonomy
  - [x] Golden standard sample survey (`examples/sample_survey_mamba_transformers.md`)
  - [x] Dedicated unit test suite with 100% pass rate (`tests/`)
  - [x] Windows UTF-8 console output hardening
- [ ] **Phase 3: `tutor-rag-ingest`**
  - [ ] `PyMuPDF4LLM` & `LiteParse` document parsing CLI
  - [ ] FAISS vector index & LightRAG graph builder
- [ ] **Phase 4: `tutor-socratic-solver`**
  - [ ] Multi-tier scaffolding hint framework
  - [ ] Formal prover sub-agent verification loop
- [ ] **Phase 5: `tutor-assessment-engine`**
  - [ ] Bloom's Taxonomy calibrated quiz generator
  - [ ] Generative UI interactive HTML cards & rubric grading CLI
- [ ] **Phase 6: `tutor-memory-tracker`**
  - [ ] L1 traces, L2 misconception logs, L3 student mastery profiles
  - [ ] State synchronization scripts

---

## Troubleshooting

### 1. `getaddrinfo failed` in Sandboxed Mode
* **Cause**: By default, commands inside the standard Antigravity sandbox cannot initiate direct outbound network socket connections to external domains (`export.arxiv.org`).
* **Fix**: Run commands with bypass sandbox approval, or pass the `--mock` flag during offline automated testing.

### 2. `'charmap' codec can't encode character '\u0394'`
* **Cause**: Windows command prompt/PowerShell historically defaults to `cp1252` encoding, failing on Greek mathematical letters (e.g. $\Delta_t$ in Mamba papers).
* **Fix**: Already fixed in `fetch_arxiv.py` via `sys.stdout.reconfigure(encoding='utf-8', errors='replace')`.

### 3. Missing Footnote Definitions
* **Cause**: `validate_citations.py` detected a footnote callout `[^n]` with no corresponding `[^n]:` definition.
* **Fix**: Ensure every citation cited in the body has a corresponding bibliographic entry in the `# References` section.

---

## License & Acknowledgments

* **Original System**: [HKUDS/DeepTutor](https://github.com/HKUDS/DeepTutor) by the University of Hong Kong Data Intelligence Lab (HKUDS).
* **License**: Apache 2.0.

