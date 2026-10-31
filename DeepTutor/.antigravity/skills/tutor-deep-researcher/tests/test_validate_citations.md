### 1. Purpose of `validate_citations.py`

When an AI agent writes an academic research paper or literature review, two common failure modes occur:
1. **Hallucinated or broken citations**: Referencing a footnote like `[^3]` in the text but forgetting to define it at the bottom, or vice versa.
2. **Syntax breakage**: Leaving an unclosed LaTeX block (`$$`) or unclosed code fence (```` ``` ````), which breaks markdown and math rendering.

[`validate_citations.py`](file:///e:/GitHub/DeepTutor/.antigravity/skills/tutor-deep-researcher/scripts/validate_citations.py) is a **deterministic linter and quality gate** that verifies the structural integrity, mathematical formatting, and citation validity of any generated research report.

---

### 2. How to Use It (CLI Commands)

You run it using your conda environment `pyEnv3.12` against any Markdown file (`.md`).

#### A. Standard Validation
```powershell
& "C:\Users\Dell\.conda\envs\pyEnv3.12\python.exe" .antigravity/skills/tutor-deep-researcher/scripts/validate_citations.py "path/to/report.md"
```
* **Exit code `0`**: Report passed with zero errors.
* **Exit code `1`**: Report failed due to missing citations or broken syntax.

#### B. Strict Mode (`--strict`)
In strict mode, even minor warnings (such as an unused/orphaned footnote definition) cause the command to fail:
```powershell
& "C:\Users\Dell\.conda\envs\pyEnv3.12\python.exe" .antigravity/skills/tutor-deep-researcher/scripts/validate_citations.py "path/to/report.md" --strict
```

#### C. Try it on the Built-In Golden Reference
```powershell
& "C:\Users\Dell\.conda\envs\pyEnv3.12\python.exe" .antigravity/skills/tutor-deep-researcher/scripts/validate_citations.py .antigravity/skills/tutor-deep-researcher/examples/sample_survey_mamba_transformers.md
```
**Output:**
```text
============================================================
Citation & Quality Validation: sample_survey_mamba_transformers.md
============================================================
Status: PASSED
Stats: 5 references, 5 definitions, 5 arXiv links detected.
============================================================
```

---

### 3. Deep Dive into Its Functions

The script consists of two main functions:

#### 1. `validate_markdown_file(file_path: str) -> dict`
This is the core analysis engine. It takes the path to a markdown file, parses its contents, and performs 5 automated checks:

| Check | What It Looks For | Result Type |
| :--- | :--- | :--- |
| **Footnote Pair Matching** | Extracts all in-text callouts `[^name]` and checks if a corresponding `[^name]:` definition exists at the bottom. | **Error** if definition is missing |
| **Orphaned Citations** | Detects footnote definitions defined at the bottom that were never actually cited in the body. | **Warning** |
| **arXiv Link Detection** | Validates presence of arXiv URLs or identifiers (`YYMM.NNNNN`). | **Warning** if zero citations found |
| **LaTeX Math Delimiters** | Counts occurrences of block math `$$`. If the count is odd, a delimiter was left open. | **Error** |
| **Code Block Delimiters** | Counts triple backticks ```` ``` ````. If the count is odd, a code block was left unclosed. | **Error** |

**What it returns:** A dictionary containing:
```python
{
    "valid": True,  # True if errors == 0
    "file": "E:/GitHub/DeepTutor/report.md",
    "errors": [],
    "warnings": [],
    "stats": {
        "footnote_references": 5,
        "footnote_definitions": 5,
        "arxiv_citations_detected": 5,
        "total_lines": 142,
        "character_count": 8995
    }
}
```

#### 2. `main()`
The command-line interface entrypoint:
* Uses `argparse` to handle CLI arguments (`file`, `--strict`).
* Prints an easy-to-read ASCII status summary to the terminal.
* Sets the system exit code (`sys.exit(0)` on success, `sys.exit(1)` on error) so that test runners or CI pipelines know immediately if the generated report passed quality checks.

---

### 4. Examples of Issues It Catches

#### Example 1: Missing Citation Definition (Fails)
```markdown
HybridAgents bridge latent reasoning with text interaction [^1].
However, continuous memory requires careful RL tuning [^2].

## References
[^1]: Zou et al., 2026. arXiv:2610.18861
<!-- Notice [^2]: is missing! -->
```
👉 **Output:** `[x] Footnote reference '[^2]' is used but lacks a matching definition '[^2]:'`

#### Example 2: Broken LaTeX Math Block (Fails)
```markdown
The loss function is defined as:
$$
\mathcal{L} = \mathbb{E}[ \log P(x) ]
Notice there is no closing double-dollar!
```
👉 **Output:** `[x] Unclosed LaTeX block math delimiter ($$). Odd number of '$$' detected.`