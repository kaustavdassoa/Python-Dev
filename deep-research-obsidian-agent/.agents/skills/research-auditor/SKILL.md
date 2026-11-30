---
name: research-auditor
description: >-
  Audits a generated Obsidian research note for completeness, citation integrity,
  factual depth, and valid YAML/Mermaid/Obsidian syntax. Use as the mandatory
  final quality gate before finishing.
---

# Research Auditor

## Purpose

Serve as the mandatory final quality gate before a research note is delivered. Read the generated note, systematically verify every quality dimension, and fix any defects directly in the file.

## Audit Procedure

### Step 1 — Read the Note

Read the complete contents of `notes/<kebab-case-topic>.md`.

### Step 2 — Run All Verification Checks

Execute each of the following checks. For each check, record PASS or FAIL with specific details.

---

### Check 1: Pillar Completeness

Verify that **all 7 pillar sections** are present and substantive:

| Section | Requirement |
|---|---|
| 1. Foundations & First Principles | Core definitions, mental models, problem statement — not generic filler |
| 2. Historical Evolution & Key Milestones | Specific dates, named figures, version numbers |
| 3. Architecture & Internal Mechanics | Named components, protocols, data flows, technical specifications |
| 4. Ecosystem, Key Players & Implementations | Named tools, organizations, standards with current status |
| 5. Comparative Analysis & Trade-offs | Comparison table with ≥3 items, quantitative metrics where possible |
| 6. Practical Applications, Patterns & Case Studies | At least 2 named real-world examples with outcomes |
| 7. Limitations, Risks & Future Trajectory | Concrete failure modes, specific security concerns, identified trends |

**FAIL criteria:** Any section with fewer than 3 substantive paragraphs, any placeholder text (`TODO`, `TBD`, `PLACEHOLDER`, `...`, `{{`), or generic content without specific facts.

### Check 2: Citation Integrity (Bidirectional)

1. **Forward check:** Extract every inline citation `[N]` from the document body. Verify each one has a corresponding entry in the `## References` section.
2. **Reverse check:** Extract every entry `[N]` from `## References`. Verify each one is cited at least once in the document body.
3. **No orphans:** No citations without references, no references without citations.

**FAIL criteria:** Any orphaned citation or reference.

### Check 3: YAML Frontmatter Validity

Verify:
- Frontmatter starts at line 1 with `---`.
- Frontmatter closes with `---` before the document body.
- Required fields present: `title`, `created`, `updated`, `tags`, `aliases`, `status`, `sources_count`.
- `status` is set to `complete`.
- `sources_count` matches the actual number of entries in `## References`.
- `created` and `updated` are valid ISO 8601 dates.
- `tags` use nested syntax (e.g., `research/category`).

**FAIL criteria:** Missing fields, mismatched `sources_count`, invalid dates, or malformed YAML.

### Check 4: Obsidian Callout Syntax

Verify all callout blocks use correct Obsidian syntax:

```markdown
> [!type] Optional Title
> Content line 1
> Content line 2
```

Valid types: `abstract`, `info`, `tip`, `warning`, `example`, `question`, `note`, `caution`, `danger`, `bug`, `success`, `failure`, `quote`.

**FAIL criteria:** Malformed callout syntax (missing `>` prefix on continuation lines, invalid type, unclosed blocks).

### Check 5: Wikilink Validity

Verify `[[Wikilinks]]`:
- Use clean noun phrases (not sentences or verbs).
- No broken syntax (unmatched brackets).
- Internal heading links like `[[#Section Name]]` match actual heading text.

**FAIL criteria:** Broken wikilink syntax or dangling internal heading links.

### Check 6: Markdown Table Validity

Verify all Markdown tables:
- Have a header row and separator row (`|---|---|`).
- Have consistent column counts across all rows.
- Contain actual data (not placeholder text).

**FAIL criteria:** Malformed tables or placeholder-only content.

### Check 7: Mermaid Diagram Validity

Verify all Mermaid code blocks:
- Use a supported diagram type (`flowchart`, `sequenceDiagram`, `graph`, `stateDiagram`, `classDiagram`, `erDiagram`).
- Node labels with special characters (parentheses, brackets) are quoted: `id["Label (info)"]`.
- No HTML tags inside labels.
- Diagram has actual content (not placeholder nodes).

**FAIL criteria:** Syntax errors, unquoted special characters in labels, or placeholder content.

---

### Step 3 — Fix Defects

For every FAIL result:

1. Fix the defect **directly in `notes/<kebab-case-topic>.md`** using file editing tools.
2. After fixing, re-verify the specific check to confirm it now passes.

### Step 4 — Report Results

After all checks pass, report:

```
## Audit Report: <topic>

| Check | Status | Notes |
|---|---|---|
| Pillar Completeness | ✅ PASS | All 7 sections substantive |
| Citation Integrity | ✅ PASS | N citations, N references, all matched |
| YAML Frontmatter | ✅ PASS | All fields valid |
| Obsidian Callouts | ✅ PASS | N callouts, all valid syntax |
| Wikilinks | ✅ PASS | N wikilinks, all clean |
| Markdown Tables | ✅ PASS | N tables, all well-formed |
| Mermaid Diagrams | ✅ PASS | N diagrams, syntax valid |
```

## Rules

- **Never skip the audit.** This is a mandatory gate — no research note is considered complete until all 7 checks pass.
- **Fix, don't just report.** The auditor's job is to fix problems, not merely list them.
- **Be strict.** Err on the side of flagging issues. A false positive caught early is cheaper than a defect in the final note.
- **Update `sources_count`** in the YAML frontmatter if citations were added or removed during fixes.
