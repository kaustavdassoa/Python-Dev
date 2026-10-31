### 1. Breakdown of the Command

```powershell
"C:\Users\Dell\.conda\envs\pyEnv3.12\python.exe" .antigravity/skills/tutor-deep-researcher/scripts/fetch_arxiv.py --query "ti:mamba" --max-results 2
```

| Component | What It Does |
| :--- | :--- |
| `"C:\Users\Dell\.conda\envs\pyEnv3.12\python.exe"` | Executes the command using the Python 3.12 interpreter inside your **`pyEnv3.12`** virtual environment rather than the system's base Python. |
| `.antigravity/.../fetch_arxiv.py` | The CLI tool we authored for the `tutor-deep-researcher` skill. It formats parameters, queries arXiv's Atom XML API, and outputs structured JSON. |
| `--query "ti:mamba"` | The query filter sent to arXiv. `ti:` restricts the search **strictly to the Title** of the paper. |
| `--max-results 2` | Caps the payload to the top 2 matching papers. |

---

### 2. What is `ti:mamba`?

The official **arXiv API** uses field prefixes to target specific sections of a research paper:

* **`ti:`** stands for **Title**.
* Therefore, `ti:mamba` tells the arXiv search engine:
  > *"Find papers where the word **'mamba'** appears explicitly in the **Title**."*

#### Why use `ti:` instead of a regular search?
If you simply pass `--query "mamba"` (or `all:mamba`), arXiv searches the **entire paper metadata** (titles, abstracts, authors, and comments). Because thousands of machine learning papers mention "Mamba" in passing inside their abstracts, a generic search will flood you with irrelevant papers. Prefixing with `ti:` guarantees you only retrieve papers whose primary subject is Mamba.

---

### 3. arXiv Field Prefixes Reference

The arXiv API supports the following standard field prefixes:

| Prefix | Field Targeted | Example |
| :--- | :--- | :--- |
| **`ti:`** | Title | `ti:"attention is all you need"` |
| **`au:`** | Author | `au:"Tri Dao"` |
| **`abs:`** | Abstract | `abs:"associative recall"` |
| **`cat:`** | Subject Category | `cat:cs.LG` (Machine Learning), `cat:cs.AI` (Artificial Intelligence) |
| **`co:`** | Comment Field | `co:"NeurIPS"` |
| **`all:`** | All fields combined | `all:"diffusion model"` |

> [!NOTE]
> When combining conditions in arXiv queries, boolean operators (**`AND`**, **`OR`**, **`ANDNOT`**) must be **CAPITALIZED**.

---

### 4. Practical Examples for Deep Research

#### Example 1: Search by Author and Subject in Title
Find papers authored by Tri Dao that feature "Mamba" in their title:
```powershell
& "C:\Users\Dell\.conda\envs\pyEnv3.12\python.exe" .antigravity/skills/tutor-deep-researcher/scripts/fetch_arxiv.py --query 'au:"Tri Dao" AND ti:mamba' --max-results 3
```

#### Example 2: Exact Multi-Word Title Match
Find seminal papers on FlashAttention by wrapping the exact phrase in quotes:
```powershell
& "C:\Users\Dell\.conda\envs\pyEnv3.12\python.exe" .antigravity/skills/tutor-deep-researcher/scripts/fetch_arxiv.py --query 'ti:"flash attention" OR ti:"flashattention"' --max-results 3
```

#### Example 3: Filter by Category (`cat:`) and Abstract Keyword (`abs:`)
Find papers in Computer Science / Machine Learning (`cs.LG`) whose abstracts discuss "state space duality":
```powershell
& "C:\Users\Dell\.conda\envs\pyEnv3.12\python.exe" .antigravity/skills/tutor-deep-researcher/scripts/fetch_arxiv.py --query 'cat:cs.LG AND abs:"state space duality"' --max-results 2
```

#### Example 4: Negative Filtering with `ANDNOT`
Search for transformer papers while excluding computer vision applications:
```powershell
& "C:\Users\Dell\.conda\envs\pyEnv3.12\python.exe" .antigravity/skills/tutor-deep-researcher/scripts/fetch_arxiv.py --query 'ti:transformer ANDNOT ti:vision' --max-results 3
```

#### Example 5: Get the Most Recent (Latest) Research Papers
Sort by submission date to discover the latest preprints published in a domain:
```powershell
& "C:\Users\Dell\.conda\envs\pyEnv3.12\python.exe" .antigravity/skills/tutor-deep-researcher/scripts/fetch_arxiv.py --query 'cat:cs.AI AND ti:reasoning' --sort-by submittedDate --sort-order descending --max-results 3
```

#### Example 6: Save Output Directly to JSON for Sub-Agent Analysis
Use `--output` to store paper metadata directly for subagents or report generators:
```powershell
& "C:\Users\Dell\.conda\envs\pyEnv3.12\python.exe" .antigravity/skills/tutor-deep-researcher/scripts/fetch_arxiv.py --query 'ti:"deep seek" OR ti:"deepseek"' --max-results 5 --output deepseek_papers.json
```

#### Example 7: Direct Hit vs Query Search
```powershell
python .antigravity/skills/tutor-deep-researcher/scripts/fetch_arxiv.py --id-list "2610.18861" --output "Hybrid_Reasoning_Agents_papers_DirectHit.json"

python .antigravity/skills/tutor-deep-researcher/scripts/fetch_arxiv.py --query 'ti:"Hybrid Reasoning Agents"' --max-results 5 --output Hybrid_Reasoning_Agents_papers.json
```