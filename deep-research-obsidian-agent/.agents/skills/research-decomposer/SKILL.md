---
name: research-decomposer
description: >-
  Deconstructs any broad or technical topic into an exhaustive 7-pillar research
  blueprint with targeted sub-questions and search queries. Use at the beginning
  of every deep research task.
---

# Research Decomposer

## Purpose

Before any web search is executed, decompose the given topic into a structured **7-pillar research blueprint**. This blueprint ensures comprehensive coverage and prevents gaps in the final research note.

## The 7 Mandatory Pillars

Every topic, regardless of domain, MUST be analyzed through these 7 lenses:

### Pillar 1 — Foundations & First Principles

- Core definitions and terminology.
- The fundamental problem being solved or need being addressed.
- Mental models and conceptual frameworks for understanding.
- Key axioms, laws, or theorems that underpin the topic.

### Pillar 2 — Historical Evolution & Key Milestones

- Origin story: who, when, where, and why.
- Major paradigm shifts and version milestones.
- Timeline of significant events, publications, or releases.
- Influential figures and their contributions.

### Pillar 3 — Architecture & Internal Mechanics

- Core components, modules, or subsystems.
- Protocols, interfaces, and data/control flows.
- Mathematical or theoretical foundations (formulas, algorithms, models).
- Technical specifications: data structures, encoding schemes, performance characteristics.

### Pillar 4 — Ecosystem, Key Players & Implementations

- Major tools, libraries, frameworks, and platforms.
- Standards bodies, RFCs, specifications, and governing organizations.
- Key companies, open-source projects, and communities.
- Market landscape and adoption metrics.

### Pillar 5 — Comparative Analysis & Trade-offs

- Side-by-side comparison against direct alternatives and competitors.
- Evaluation dimensions: performance, cost, complexity, scalability, maturity, community.
- Decision frameworks: when to choose this over alternatives.
- Quantitative benchmarks where available.

### Pillar 6 — Practical Applications, Patterns & Case Studies

- Production deployment patterns and architectures.
- Real-world case studies with named organizations and outcomes.
- Actionable best practices and anti-patterns.
- Code patterns, configuration examples, or operational procedures.

### Pillar 7 — Limitations, Risks & Future Trajectory

- Known failure modes, bugs, or operational caveats.
- Security considerations and attack surfaces.
- Scalability limits and performance cliffs.
- Open research problems and active development areas.
- Predicted evolution and emerging trends.

## Output Format

For each pillar, generate:

1. **3–5 specific, non-overlapping research questions** that target concrete facts, mechanisms, or data points (not generic "tell me about X" questions).
2. **Concrete search queries** for each question — these should be the exact strings to type into a search engine, optimized for finding primary sources.

### Example Structure

```
## Pillar 1 — Foundations & First Principles

### Research Questions
1. What is the formal definition of [topic] and how does it differ from [related concept]?
2. What core problem does [topic] solve that prior approaches could not?
3. What are the foundational theorems/principles that [topic] relies on?

### Search Queries
- "[topic] formal definition specification"
- "[topic] vs [alternative] fundamental differences"
- "[topic] theoretical foundations original paper"
```

## Rules

- Do NOT begin web searches until all 7 pillars have questions and queries.
- Questions must be specific enough to have concrete, verifiable answers.
- Queries should target primary sources: official documentation, academic papers, RFCs, engineering blogs.
- Avoid overlapping questions across pillars — each question should map to exactly one pillar.
- If the topic is narrow, some pillars may have fewer questions, but none may be skipped entirely.
