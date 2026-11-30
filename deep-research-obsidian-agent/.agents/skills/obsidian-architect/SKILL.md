---
name: obsidian-architect
description: >-
  Synthesizes verified research into a single, richly formatted Obsidian Markdown
  document with YAML properties, callouts, Mermaid diagrams, comparison tables,
  wikilinks, and numbered citations. Use when writing the final research note.
---

# Obsidian Architect

## Purpose

Transform verified research findings and a citation ledger into a single, publication-grade Obsidian Markdown document. The output must render flawlessly in Obsidian and serve as a comprehensive, self-contained reference note.

## Pre-Writing Step

**Before writing any content**, read the canonical template:

```
.agents/skills/obsidian-architect/references/obsidian-template.md
```

Use this template as the structural foundation for every research note.

## Output Location

Write the complete document to:

```
notes/<kebab-case-topic>.md
```

Where `<kebab-case-topic>` is the research topic converted to lowercase kebab-case (e.g., "Transformer Architecture" → `transformer-architecture.md`).

## Obsidian-Native Formatting Requirements

### 1. YAML Frontmatter

Every note MUST begin with valid YAML frontmatter:

```yaml
---
title: "Full Topic Title"
created: YYYY-MM-DD
updated: YYYY-MM-DD
tags:
  - research/<category>
  - research/<subcategory>
aliases:
  - "Alternate Name 1"
  - "Abbreviation"
status: complete
sources_count: <number of unique sources cited>
---
```

- `created` and `updated` use ISO 8601 date format.
- `tags` use Obsidian nested tag syntax (e.g., `research/machine-learning`, `research/distributed-systems`).
- `sources_count` is an integer matching the actual number of entries in `## References`.

### 2. Executive Summary Callout

Immediately after the frontmatter, include:

```markdown
> [!abstract] Executive Summary
> A 3–5 sentence summary covering what the topic is, why it matters,
> its current state, and the most significant takeaway from the research.
```

### 3. Table of Contents

Use Obsidian internal heading links:

```markdown
## Table of Contents
- [[#1. Foundations & First Principles]]
- [[#2. Historical Evolution & Key Milestones]]
- [[#3. Architecture & Internal Mechanics]]
- [[#4. Ecosystem, Key Players & Implementations]]
- [[#5. Comparative Analysis & Trade-offs]]
- [[#6. Practical Applications, Patterns & Case Studies]]
- [[#7. Limitations, Risks & Future Trajectory]]
- [[#References]]
```

### 4. Callouts Throughout Sections

Use Obsidian callouts strategically to highlight different types of information:

| Callout Type | Usage |
|---|---|
| `> [!info]` | Key technical details, specifications, or definitions |
| `> [!tip]` | Best practices, optimization advice, practical recommendations |
| `> [!warning]` | Caveats, known issues, common mistakes, deprecation notices |
| `> [!example]` | Real-world case studies, deployment examples, code patterns |
| `> [!question]` | Open research questions or unresolved debates |

Do NOT overuse callouts — aim for 1–2 per major section. They should highlight genuinely important information, not wrap ordinary prose.

### 5. Wikilinks

Wrap canonical concepts, tools, standards, protocols, organizations, and notable entities in `[[Wikilinks]]`:

- Use clean noun phrases: `[[Kubernetes]]`, `[[TCP/IP]]`, `[[Google DeepMind]]`.
- Do NOT wikilink common English words, adjectives, or verbs.
- Do NOT wikilink the same term more than 2–3 times in the entire document (first mention + key sections).

### 6. Mermaid Diagrams

Include **at least one** Mermaid diagram block. Common diagram types:

- `flowchart TD` or `flowchart LR` for architecture and data flows.
- `sequenceDiagram` for protocol interactions.
- `graph TD` for component hierarchies.
- `timeline` for historical evolution (if supported).

**Critical syntax rules for Obsidian compatibility:**
- Quote node labels containing special characters: `id["Label (with parens)"]` not `id[Label (with parens)]`.
- Avoid HTML tags inside labels.
- Keep diagrams focused — 5–15 nodes maximum for readability.

### 7. Comparison Tables

Include **at least one** Markdown comparison table with a minimum of 3 rows × 3 columns:

```markdown
| Feature | Option A | Option B | Option C |
|---|---|---|---|
| Performance | High | Medium | Low |
| Complexity | Low | Medium | High |
| Maturity | 10+ years | 5 years | 2 years |
```

Use tables for: alternatives comparison, historical era comparison, trade-off analysis, feature matrices.

### 8. Inline Citations

Throughout the prose, use numbered inline citations: `[1]`, `[2]`, `[15]`.

- Every factual claim, statistic, benchmark, or specific date MUST have an inline citation.
- Citations should appear at the end of the sentence or clause they support.
- Multiple citations for a single claim: `[3][7]`.

### 9. References Section

The document MUST end with a complete `## References` section:

```markdown
## References

[1] Author/Publisher. "Title of Source." *Publication/Site*, Date. URL

[2] Author/Publisher. "Title of Source." *Publication/Site*, Date. URL
```

- Every `[N]` cited in the text must have a corresponding entry.
- Every entry in References must be cited at least once in the text.
- Entries are ordered by first appearance in the document.

## Quality Checklist Before Saving

- [ ] YAML frontmatter is valid and complete.
- [ ] Executive Summary callout is present and substantive.
- [ ] All 7 pillar sections have concrete, detailed content.
- [ ] At least 1 Mermaid diagram renders without syntax errors.
- [ ] At least 1 comparison table with ≥3 rows × ≥3 columns.
- [ ] All inline citations map to References entries.
- [ ] Wikilinks use clean noun phrases.
- [ ] No `TODO`, `TBD`, or placeholder text anywhere.
