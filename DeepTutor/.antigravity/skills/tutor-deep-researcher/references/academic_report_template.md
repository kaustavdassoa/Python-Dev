# Academic Report Template for Deep Research

Use this Markdown structure when synthesizing deep research surveys and comparative literature reviews.

---

# [Title: Comprehensive Survey / Comparative Analysis on Target Topic]

## Executive Abstract & Core Findings
> Provide a 2-3 paragraph synthesis framing the fundamental problem, current technological consensus, and the state of the art.

### High-Impact Takeaways
* **Takeaway 1**: [Primary theoretical or algorithmic takeaway with citation `[^1]`]
* **Takeaway 2**: [Key empirical benchmark result or scaling trade-off `[^2]`]
* **Takeaway 3**: [Critical bottleneck, failure mode, or active research frontier `[^3]`]

---

## 1. Problem Formulation & Theoretical Foundations
Formalize the problem space mathematically. Ensure LaTeX notation uses `$...$` for inline math and `$$...$$` on its own line for block math.

$$
\mathcal{L}_{\text{total}} = \mathbb{E}_{x \sim \mathcal{D}} \left[ \ell(f_\theta(x), y) \right] + \lambda \mathcal{R}(\theta)
$$

### 1.1 Taxonomy & Architectural Evolution
Explain the lineage of methods, identifying historical foundations and pivot points.

```mermaid
flowchart LR
    A["Foundational Baseline"] --> B["First Major Innovation"]
    B --> C["Modern State of the Art"]
    B --> D["Alternative Paradigm"]
```

---

## 2. Deep Dive: Comparative Methodologies
Analyze and deconstruct the competing mechanisms or paradigms.

### 2.1 Methodology A: [e.g., Attention-Based / Dense Transformers]
* **Core Mechanism**: ...
* **Strengths**: ...
* **Key Limitations**: ...

### 2.2 Methodology B: [e.g., Recurrent / State Space Models]
* **Core Mechanism**: ...
* **Strengths**: ...
* **Key Limitations**: ...

---

## 3. Comparative Synthesis Matrix

| Dimension / Metric | Methodology A (`Baseline`) | Methodology B (`Contender 1`) | Methodology C (`Contender 2`) | Empirical Evidence & Citations |
| :--- | :--- | :--- | :--- | :--- |
| **Inference Time Complexity** | $\mathcal{O}(L^2)$ | $\mathcal{O}(L)$ | $\mathcal{O}(L)$ | `[^1]`, `[^2]` |
| **KV-Cache / Memory Footprint** | $\mathcal{O}(L)$ (grows with context) | $\mathcal{O}(1)$ (fixed state) | $\mathcal{O}(1)$ (compressed state) | `[^3]` |
| **Associative Recall (Needle)** | Near 100% | Degrades at long context without hybrid layers | High with attention gating | `[^4]` |
| **Hardware Efficiency / FLOPs** | Highly optimized (FlashAttention) | Sequential state scan requires custom SRAM kernels | Requires specialized tensor tiling | `[^5]` |

---

## 4. Empirical Benchmarks & Scaling Behavior
Provide synthesized data from benchmark papers (e.g., MMLU, GSM8K, LongBench, L-Eval, FLOPs/token).

---

## 5. Critical Bottlenecks & Open Research Frontiers
Detail unresolved issues, known trade-offs, and promising emergent directions:
1. **Bottleneck 1**: ...
2. **Bottleneck 2**: ...
3. **Bottleneck 3**: ...

---

## 6. Annotated Bibliography & Verified Citations

[^1]: Author, A., Author, B. (Year). *Title of Paper*. arXiv preprint [arXiv:2312.00752](https://arxiv.org/abs/2312.00752).
[^2]: Author, C., et al. (Year). *Title of Paper*. Conference/Journal Name. DOI/URL.
[^3]: Author, D. (Year). *Title of Paper*. arXiv preprint [arXiv:2401.00000](https://arxiv.org/abs/2401.00000).
[^4]: Author, E., Author, F. (Year). *Title of Paper*. arXiv preprint [arXiv:2402.00000](https://arxiv.org/abs/2402.00000).
[^5]: Author, G., et al. (Year). *Title of Paper*. Conference Proceedings.

