---
name: tutor-deep-researcher
description: Conduct comprehensive academic literature surveys, cross-source topic investigations, and generate structured academic research briefs with verified citations. Use whenever the user asks for deep research, literature review, state-of-the-art comparison, paper analysis, or technical synthesis on STEM, AI, and academic topics.
---

# Deep Academic Researcher & Literature Synthesizer

## Purpose
Synthesize exhaustive, publication-grade academic surveys and comparative technical briefs from academic literature (arXiv, peer-reviewed journals, and technical documentation) with full mathematical rigor, structured comparative matrices, and verified citation grounding.

## Operating Principles
1. **Never Hallucinate Citations**: Every substantive claim must be anchored to a verified paper with its authors, publication year, and valid arXiv ID / DOI link.
2. **Context Isolation via Sub-Agents**: Never clutter the primary orchestrator's context window with thousands of raw token abstracts. Always spawn parallel `research` subagents to scout literature and return structured summaries.
3. **Formal Mathematical Rigor**: Express foundational theories and operational mechanics using LaTeX math (`$...$` for inline, `$$...$$` on its own line for display math).
4. **Deterministic Validation**: Always validate the final synthesized Markdown report using the local citation validator script before completing the turn.

---

## Execution Checklist

- [ ] **Stage 1: Topic Decomposition & Hypothesis Framing**
  - Read `references/decomposition_taxonomy.md` to identify the 4 orthogonal axes:
    1. *Axis 1: Theoretical Foundations & Mathematical Formulations*
    2. *Axis 2: Algorithmic Mechanics & Hardware/Compute Optimizations*
    3. *Axis 3: Empirical Benchmarks, Scaling Behavior & Comparative Metrics*
    4. *Axis 4: Critical Bottlenecks, Failure Modes & Open Research Frontiers*
  - Formulate precise arXiv queries and search parameters for each axis.

- [ ] **Stage 2: Parallel Literature Scouting (Sub-Agents & Tools)**
  - Launch 2 to 3 parallel `research` sub-agents using `invoke_subagent` to explore live web & academic repositories:
    ```json
    {
      "TypeName": "research",
      "Role": "Theoretical Foundations Scout",
      "Prompt": "Investigate theoretical foundations and mathematical formulation for [TOPIC]. Query web search for seminal papers. Return: 1) Core equations in LaTeX, 2) Key authors and years, 3) 2-3 paper titles with exact arXiv IDs / DOIs."
    }
    ```
  - For structured formatting or sandboxed test pipelines, invoke `fetch_arxiv.py`:
    ```powershell
    python .antigravity/skills/tutor-deep-researcher/scripts/fetch_arxiv.py --query "<search keywords>" --max-results 4
    # Note: Use --mock for offline unit tests and sandboxed runs
    ```

- [ ] **Stage 3: Evidence Cross-Examination & Comparative Synthesis**
  - Synthesize cross-cutting evidence across sub-agent findings.
  - Construct a comprehensive comparative matrix comparing methods across:
    - Time Complexity (Training vs. Inference)
    - Memory / State Footprint ($\mathcal{O}(\cdot)$ notation)
    - Empirical Benchmark Performance
    - Hardware-aware Bottlenecks & GPU Kernel Efficiency

- [ ] **Stage 4: Report Artifact Generation & Validation**
  - Structure the output strictly following `references/academic_report_template.md`.
  - Write the complete research survey artifact to:
    `<appDataDir>/brain/<conversation-id>/research_report_<topic_slug>.md`
  - Run the citation validator to verify structural integrity:
    ```powershell
    python .antigravity/skills/tutor-deep-researcher/scripts/validate_citations.py "<report_path>" --strict
    ```
  - Verify that the validator output reports `PASSED` with zero missing footnote definitions or unclosed LaTeX delimiters.

- [ ] **Stage 5: User Delivery & Next Steps**
  - Present an executive summary and high-impact takeaways in the chat response.
  - Provide a clickable markdown link to the generated artifact.
  - Propose follow-up exploration vectors (e.g., generating diagnostic quiz questions with `tutor-assessment-engine` or drilling into specific derivations with `tutor-socratic-solver`).
