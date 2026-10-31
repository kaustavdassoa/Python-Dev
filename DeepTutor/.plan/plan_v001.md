# HKUDS/DeepTutor to Google Antigravity Agent Skills: Architecture & Reengineering Plan

## Executive Summary
This document defines the production reengineering plan to decouple the monolithic Python/FastAPI + Next.js architecture of **`HKUDS/DeepTutor`** and transition its pedagogical, retrieval, reasoning, and memory capabilities into a native **Google Antigravity Agent Skill Suite**.

Antigravity operates on the **Plan -> Execute -> Verify -> Iterate** paradigm, featuring context-isolated sub-agents, deterministic CLI scripts, Model Context Protocol (MCP) servers, and rich Generative UI Artifacts. By porting DeepTutor into modular, composable skills, we eliminate heavy web/daemon overhead while preserving lifelong personalization, multi-engine retrieval, and multi-agent Socratic guidance.

---

## 1. Capability Deconstruction & Mapping Matrix

| DeepTutor Subsystem (`HKUDS/DeepTutor`) | Core Functionality & Libraries | Target Antigravity Primitive | Implementation Mechanism |
| :--- | :--- | :--- | :--- |
| **`reading/` & `knowledge/`** | Multi-engine RAG (LightRAG, GraphRAG, FAISS, LlamaIndex), PyMuPDF4LLM, LiteParse, chunking & semantic extraction | **Skill: `tutor-rag-ingest`** | Deterministic CLI scripts (`scripts/parse_doc.py`, `scripts/build_index.py`, `scripts/query_index.py`), local SQLite / FAISS vector stores in `.deeptutor/` |
| **`capabilities/deep_solve` & `chat`** | Step-by-step Socratic dialogue, mathematical derivations, symbolic proof verification, tool composition | **Skill: `tutor-socratic-solver`** | Single-turn agent workflow delegating verification to a parallel `solver-prover` subagent; outputs interactive KaTeX + Mermaid artifacts |
| **`capabilities/deep_question`** | Difficulty-calibrated quiz generation, diagnostic assessment, automated rubric grading, misconception classification | **Skill: `tutor-assessment-engine`** | Structured JSON schema generation, CLI grading script (`scripts/grade_submission.py`), Generative UI interactive quiz cards |
| **`capabilities/deep_research`** | Recursive query decomposition, literature synthesis (arXiv, PubMed, web), evidence gathering, citation trees | **Skill: `tutor-deep-researcher`** | Orchestrator decomposing research into sub-tasks executed by parallel `research` subagents; synthesizes report artifacts |
| **`core/memory/` (L1, L2, L3)** | Multi-resolution lifelong memory: L1 traces, L2 extracted facts & weaknesses, L3 deep student mastery profile | **Skill: `tutor-memory-tracker`** | File-backed workspace store (`.deeptutor/memory/*.json`), CLI state updater (`scripts/sync_memory.py`), automated prompt caching integration |
| **`capabilities/visualize` & `math_animator`** | GeoGebra scripts, Manim animations, SVG concept maps, Chart.js charts | **Antigravity Generative UI Artifacts** | Artifact renderers (Mermaid diagrams, HTML5/Canvas/SVG visualizations, KaTeX derivations) created in `<conversation-id>/` |

---

## 2. Modular Antigravity Skill Suite Architecture

Instead of a single unmaintainable monolithic skill, the suite is decoupled into 5 focused, single-responsibility skills placed in `.antigravity/skills/` (workspace-level) or `~/.gemini/config/skills/` (global user-level):

```text
.antigravity/skills/
├── tutor-rag-ingest/
│   ├── SKILL.md                          # Ingestion & hybrid indexing orchestration
│   ├── scripts/
│   │   ├── parse_doc.py                  # PyMuPDF4LLM & LiteParse CLI wrapper
│   │   ├── build_index.py                # FAISS vector + BM25 + LightRAG graph builder
│   │   └── query_rag.py                  # Hybrid dense/sparse/graph retriever CLI
│   ├── references/
│   │   ├── chunking_strategies.md        # Document splitting & table extraction guides
│   │   └── schema_index.json             # Document & chunk metadata schema
│   └── examples/
│       └── ingest_textbook.sh            # Example CLI pipeline invocation
│
├── tutor-socratic-solver/
│   ├── SKILL.md                          # Socratic dialogue, hint progression & derivation
│   ├── references/
│   │   ├── socratic_dialogue_rubric.md   # Pedagogy constraints (never give bare answers)
│   │   └── verification_prompts.md       # Prover sub-agent prompt templates
│   └── examples/
│       └── calculus_derivation.md        # Sample Socratic conversation with proof artifacts
│
├── tutor-assessment-engine/
│   ├── SKILL.md                          # Quiz synthesis, diagnostic test generation & grading
│   ├── scripts/
│   │   ├── grade_submission.py           # Deterministic rubric grader & score calculator
│   │   └── generate_card_html.py         # Compiles quiz into interactive HTML artifact
│   ├── references/
│   │   ├── blooms_taxonomy_levels.json   # Cognitive depth mapping (Remember -> Create)
│   │   └── question_schemas.json         # MCQ, free response, code snippet schemas
│   └── examples/
│       └── quantum_mechanics_quiz.json   # Sample validated assessment output
│
├── tutor-deep-researcher/
│   ├── SKILL.md                          # Multi-agent academic research & synthesis
│   ├── scripts/
│   │   ├── fetch_arxiv.py                # Academic paper metadata & PDF downloader
│   │   └── extract_citations.py          # Citation graph builder
│   ├── references/
│   │   └── academic_report_template.md   # Structure for deep research markdown artifacts
│   └── examples/
│       └── diffusion_models_survey.md    # Example comprehensive literature review
│
└── tutor-memory-tracker/
    ├── SKILL.md                          # Learner profile maintenance & misconception routing
    ├── scripts/
    │   ├── sync_memory.py                # Compresses L1 session traces into L2/L3 states
    │   ├── query_weaknesses.py           # CLI query interface for mastery bottlenecks
    │   └── export_student_report.py      # Produces student mastery dashboard artifact
    ├── references/
    │   ├── learner_profile_schema.json   # Formal JSON schema for profile persistence
    │   └── concept_graph_schema.json     # Node/edge specification for subject taxonomy
    └── examples/
        └── sample_profile.json           # Pre-populated learner profile
```

---

## 3. Core Skill Specifications (`SKILL.md` Blueprints)

### 3.1 Skill: `tutor-rag-ingest`

```markdown
---
name: tutor-rag-ingest
description: Extract, parse, chunk, and index academic textbooks, lecture slides, papers (PDF/EPUB/DOCX) into hybrid dense vector (FAISS) and lightweight knowledge graphs (LightRAG) for tutoring grounding.
---

# Tutor RAG Ingestion Skill

## Purpose
Convert raw educational documents into multi-resolution semantic chunks with hierarchical page index tracking and concept graph relations.

## Execution Checklist

- [ ] **Step 1: Document Discovery & Format Validation**
  - Verify file path and supported formats: `.pdf`, `.docx`, `.epub`, `.txt`, `.md`.
  - Validate write permissions to `.deeptutor/` in the workspace root.

- [ ] **Step 2: Structured Document Parsing**
  - Execute deterministic CLI parser:
    ```powershell
    python .antigravity/skills/tutor-rag-ingest/scripts/parse_doc.py --input "<filepath>" --output-dir ".deeptutor/parsed/"
    ```
  - Inspect output markdown for clean LaTeX preservation, image/diagram captions, and table Markdown structures.

- [ ] **Step 3: Multi-Resolution Chunking & Graph Ingestion**
  - Run hybrid index builder:
    ```powershell
    python .antigravity/skills/tutor-rag-ingest/scripts/build_index.py --parsed-dir ".deeptutor/parsed/" --index-dir ".deeptutor/index/" --chunk-size 600 --overlap 100
    ```
  - Verify that both the vector embeddings (`faiss.index`) and concept entity relations (`concept_graph.json`) are updated.

- [ ] **Step 4: Retrieval Verification**
  - Perform test query retrieval:
    ```powershell
    python .antigravity/skills/tutor-rag-ingest/scripts/query_rag.py --query "core concept definition" --top-k 3
    ```
  - Ensure citation metadata contains `document_name`, `page_number`, and `chunk_id`.
```

---

### 3.2 Skill: `tutor-socratic-solver`

```markdown
---
name: tutor-socratic-solver
description: Guide students through complex mathematical, scientific, and programming problems using Socratic dialogue, progressive scaffolding hints, and formal verification without giving immediate answers.
---

# Socratic Problem Solver

## Pedagogical Principles
1. **Never dump the full final answer directly.**
2. Gauge current student knowledge level before providing hints.
3. Use progressive hint tiers: Tier 1 (Conceptual Intuition) -> Tier 2 (Structural Strategy) -> Tier 3 (Calculative Intermediate Step).
4. Delegate independent mathematical verification to a sub-agent before finalizing hints.

## Workflow

- [ ] **Step 1: Goal & Question Formalization**
  - Extract the target problem statement, boundary conditions, and learner's current partial attempt.
  - Query `.deeptutor/memory/learner_profile.json` using `tutor-memory-tracker` to inspect known misconceptions.

- [ ] **Step 2: Context Grounding (RAG)**
  - Execute `scripts/query_rag.py` to retrieve the course's notation, canonical theorems, and formulas.

- [ ] **Step 3: Verification via Sub-Agent**
  - Launch a `solver-prover` sub-agent using `invoke_subagent` to derive the rigorous solution and verify edge cases:
    ```json
    {
      "TypeName": "self",
      "Role": "Formal Solution Verifier",
      "Prompt": "Solve and rigorously verify the solution to [PROBLEM]. Return: 1) Full step-by-step proof, 2) Potential pitfalls/misconceptions, 3) Correct final value."
    }
    ```

- [ ] **Step 4: Socratic Scaffold Synthesis**
  - Formulate a response that acknowledges the user's progress.
  - Ask targeted reflective questions prompting the student to take the next logical step.
  - Present intermediate visual artifacts (e.g. Mermaid derivation graphs or KaTeX equations) when helpful.
```

---

### 3.3 Skill: `tutor-assessment-engine`

```markdown
---
name: tutor-assessment-engine
description: Generate difficulty-calibrated quizzes (Bloom's Taxonomy), diagnostic assessments, and perform automated rubric-based grading with misconception tracking.
---

# Assessment Engine Skill

## Workflow

- [ ] **Step 1: Target Concept & Difficulty Calibration**
  - Identify target knowledge nodes and desired Bloom level:
    - Level 1: Remember / Recall
    - Level 2: Understand / Explain
    - Level 3: Apply / Calculate
    - Level 4: Analyze / Diagnose
  - Check `.deeptutor/memory/weakness_log.jsonl` for concepts marked as `struggling`.

- [ ] **Step 2: Assessment Generation**
  - Synthesize a structured quiz containing 3-5 questions (MCQ, Short Explanation, Computational).
  - Enforce strict JSON schema validation conforming to `references/question_schemas.json`.

- [ ] **Step 3: Interactive Card Rendering**
  - Compile the assessment into a standalone HTML Generative UI artifact in `<appDataDir>/brain/<conversation-id>/quiz_<timestamp>.html`.
  - Provide interactive radio buttons, input boxes, and a local "Submit for Review" format.

- [ ] **Step 4: Submission Evaluation & Rubric Grading**
  - Upon receiving student answers, invoke:
    ```powershell
    python .antigravity/skills/tutor-assessment-engine/scripts/grade_submission.py --submission "submission.json" --rubric "rubric.json"
    ```
  - Categorize errors: `arithmetic_slip`, `conceptual_gap`, `misread_question`.
  - Trigger `tutor-memory-tracker` to log updated mastery scores.
```

---

### 3.4 Skill: `tutor-deep-researcher`

```markdown
---
name: tutor-deep-researcher
description: Conduct comprehensive academic literature surveys, cross-source topic investigations, and generate structured academic research briefs with verified citations.
---

# Deep Research & Academic Survey Skill

## Execution Checklist

- [ ] **Step 1: Topic Decomposition & Hypothesis Framing**
  - Decompose user topic into 3-5 orthogonal sub-questions (Historical context, State of the art, Core methodology, Open limitations).

- [ ] **Step 2: Parallel Literature Mining**
  - Launch parallel sub-agents (`TypeName: "research"`) for each sub-topic.
  - Download preprint abstracts and papers via CLI:
    ```powershell
    python .antigravity/skills/tutor-deep-researcher/scripts/fetch_arxiv.py --query "subject query" --max-results 5
    ```

- [ ] **Step 3: Cross-Citation & Evidence Synthesis**
  - Consolidate sub-agent findings into a cohesive knowledge matrix.
  - Validate citation URLs, DOIs, and arXiv identifiers.

- [ ] **Step 4: Artifact Generation**
  - Render the comprehensive review artifact in `<conversation-id>/research_survey_<topic>.md` following `references/academic_report_template.md`.
```

---

### 3.5 Skill: `tutor-memory-tracker`

```markdown
---
name: tutor-memory-tracker
description: Maintain and update the learner's multi-resolution memory profile (L1 session traces, L2 verified concepts & misconceptions, L3 holistic mastery model).
---

# Tutor Memory Tracker

## Workflow

- [ ] **Step 1: Session Event Extraction**
  - Capture turn outcome: Problem solved, Hint level required, Quiz score, Misconceptions exhibited.

- [ ] **Step 2: Deterministic Memory Sync**
  - Run the state synchronization CLI script:
    ```powershell
    python .antigravity/skills/tutor-memory-tracker/scripts/sync_memory.py \
      --trace-log ".deeptutor/memory/traces.jsonl" \
      --profile-file ".deeptutor/memory/learner_profile.json" \
      --weakness-file ".deeptutor/memory/weakness_log.jsonl"
    ```

- [ ] **Step 3: Mastery Graph Propagation**
  - Calculate updated concept mastery weights based on Bayesian or exponentially decaying knowledge tracing.
  - Flag newly unlocked prerequisites in `.deeptutor/memory/concept_graph.json`.
```

---

## 4. State, Memory, and Tooling Strategy

### 4.1 Multi-Layered Memory File Specifications
DeepTutor's multi-resolution memory is stored directly inside the workspace under `.deeptutor/memory/`:

```text
.deeptutor/
├── config.json                     # Local workspace settings & active modules
├── index/                          # FAISS vectors & BM25 sparse index
│   ├── faiss.index
│   ├── metadata.parquet
│   └── doc_store.db
├── memory/
│   ├── learner_profile.json        # L3: High-level mastery, pace, cognitive style
│   ├── concept_graph.json          # Subject dependency DAG with mastery scores (0.0 - 1.0)
│   ├── weakness_log.jsonl          # L2: Audit log of diagnosed misconceptions
│   └── session_traces.jsonl        # L1: Granular execution states and turn traces
└── parsed/                         # Extracted Markdown & asset caches
```

#### `learner_profile.json` (L3 Profile Schema)
```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "student_id": "usr_dev_01",
  "learning_pace": "moderate",
  "preferred_modality": "derivation_first",
  "overall_competencies": {
    "linear_algebra": 0.82,
    "multivariable_calculus": 0.65,
    "backpropagation": 0.40
  },
  "active_goals": [
    {
      "topic": "transformer_attention_mechanisms",
      "target_bloom_level": "create",
      "target_date": "2026-11-15"
    }
  ],
  "session_count": 14,
  "last_active": "2026-10-27T20:00:00Z"
}
```

#### `concept_graph.json` (Concept Mastery DAG)
```json
{
  "subject": "Deep Learning Fundamentals",
  "nodes": {
    "matrix_multiplication": { "name": "Matrix Multiplication", "mastery": 0.95, "prerequisites": [] },
    "chain_rule": { "name": "Multivariate Chain Rule", "mastery": 0.78, "prerequisites": [] },
    "computational_graphs": { "name": "Computational Graphs", "mastery": 0.62, "prerequisites": ["chain_rule"] },
    "backpropagation": { "name": "Backpropagation Algorithm", "mastery": 0.35, "prerequisites": ["matrix_multiplication", "computational_graphs"] }
  }
}
```

#### `weakness_log.jsonl` (L2 Misconception Log)
```jsonl
{"timestamp": "2026-10-27T19:30:00Z", "concept_id": "backpropagation", "error_type": "dimension_mismatch", "context": "Jacobian dimension transposition in backward pass", "resolved": false, "remediation_hints_given": 2}
```

### 4.2 Document Parsing Engine
Replace external microservices with deterministic Python CLI tools utilizing:
- **`PyMuPDF4LLM` (`pymupdf4llm`)**: High-fidelity PDF-to-Markdown conversion that preserves mathematical LaTeX expressions (`$...$`, `$$...$$`), header hierarchies, and Markdown tables.
- **`LiteParse` / `pdfplumber`**: Precise table extraction and diagram bounding-box isolation.

---

## 5. Phased Implementation & Verification Roadmap

An autonomous Antigravity Agent can execute the transformation across 5 sequential phases:

```mermaid
flowchart TD
    P1[Phase 1: Environment & Core Storage CLI] --> P2[Phase 2: RAG Ingest & Knowledge Engine]
    P2 --> P3[Phase 3: Socratic Solver & Verifier Sub-Agent]
    P3 --> P4[Phase 4: Assessment Engine & Generative UI Cards]
    P4 --> P5[Phase 5: Deep Research & Literature Synthesis]
    P5 --> P6[Phase 6: Multi-Layer Memory & End-to-End Smoke Tests]
```

### Phase 1: Environment Setup & Deterministic Scripts
- **Action**: Scaffold `.antigravity/skills/` and create virtual environment dependencies (`requirements.txt`: `pymupdf4llm`, `faiss-cpu`, `sentence-transformers`, `pydantic`).
- **Deliverable**: Working `scripts/parse_doc.py` and memory JSON schemas.
- **Verification**: Run `python parse_doc.py` on a sample math PDF and confirm clean KaTeX output.

### Phase 2: RAG Ingestion Skill (`tutor-rag-ingest`)
- **Action**: Implement `build_index.py` (chunking + embedding generation) and `query_rag.py` (hybrid retrieval).
- **Deliverable**: `tutor-rag-ingest/SKILL.md` with operational checklists.
- **Verification**: Ingest a chapter of a textbook; execute `query_rag.py` and assert Top-3 precision score $> 0.8$.

### Phase 3: Socratic Solver & Sub-Agent Prover (`tutor-socratic-solver`)
- **Action**: Author `tutor-socratic-solver/SKILL.md` with Socratic constraints and define the `solver-prover` verification routine.
- **Deliverable**: Prompt templates in `references/verification_prompts.md`.
- **Verification**: Provide a problem known for subtle pitfalls (e.g., boundary condition in partial integration); verify the sub-agent catches errors before hints are delivered.

### Phase 4: Assessment Engine & Generative UI Cards (`tutor-assessment-engine`)
- **Action**: Implement `grade_submission.py` and `generate_card_html.py`.
- **Deliverable**: Interactive HTML quiz artifact generator.
- **Verification**: Agent generates a 3-question calculus quiz, writes `quiz.html`, grades a mock user answer, and outputs a diagnostic breakdown.

### Phase 5: Deep Researcher Skill (`tutor-deep-researcher`)
- **Action**: Author `tutor-deep-researcher/SKILL.md` and implement `fetch_arxiv.py`.
- **Deliverable**: Multi-agent research workflow leveraging parallel `research` subagents.
- **Verification**: Execute research on "State Space Models vs Transformers in 2026", producing a verified Markdown literature review artifact.

### Phase 6: Memory Tracker & End-to-End Smoke Testing
- **Action**: Connect `tutor-memory-tracker` with the solver and assessment engine.
- **Deliverable**: Full loop execution where failed quiz questions automatically update `weakness_log.jsonl` and guide subsequent Socratic solver sessions.
- **Verification**: Run an automated end-to-end integration test validating state persistence across simulated multi-turn sessions.
