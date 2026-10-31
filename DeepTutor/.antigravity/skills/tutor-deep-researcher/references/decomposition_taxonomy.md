# 4-Axis Topic Decomposition Framework for Deep Research

When conducting academic research with `tutor-deep-researcher`, decomposing an overarching topic into focused, orthogonal inquiry vectors prevents superficial answers and enables parallel sub-agent literature mining.

---

## The 4 Decomposition Axes

Every research inquiry MUST be mapped across the following 4 dimensions:

```mermaid
mindmap
  root((Research Topic))
    Axis 1: Theoretical Foundations
      Mathematical formulation
      Inductive biases
      First-principles derivation
    Axis 2: Architectural & Algorithmic Design
      Core operational mechanics
      Compute & memory complexity
      Implementation optimizations
    Axis 3: Empirical Benchmarks & Scaling
      Standard academic datasets
      Length generalization
      Hardware efficiency & FLOP utilization
    Axis 4: Critical Bottlenecks & Frontiers
      Failure modes
      Expressivity limits
      Hybrid paradigms & open directions
```

---

## 1. Axis 1: Theoretical Foundations & Mechanisms
* **Key Question**: *What is the formal mathematical representation and foundational inductive bias?*
* **Search Targets**: Original seminal papers proposing the underlying equations, proofs of expressivity, and asymptotic bounds.
* **Example Query Formulations**:
  - `"state space model continuous time formulation discretization bilinear"`
  - `"multi-head attention lipschitz continuity expressivity limits"`

## 2. Axis 2: Architectural Evolution & Algorithmic Optimization
* **Key Question**: *How is the theory translated into efficient software/hardware algorithms?*
* **Search Targets**: GPU kernel implementations (SRAM tiling, scan operations), memory management (KV caching, recurrent state compression), and modular block designs.
* **Example Query Formulations**:
  - `"hardware-aware state expansion associative scan sram kernel mamba"`
  - `"flashattention forward backward memory complexity tiling"`

## 3. Axis 3: Empirical Benchmarks & Real-World Scaling
* **Key Question**: *How does the methodology perform under rigorous standardized evaluation?*
* **Search Targets**: Empirical benchmark papers (LongBench, Ruler, BABILong, perplexity on SlimPajama, throughput tokens/sec).
* **Example Query Formulations**:
  - `"in-context retrieval needle in a haystack long context evaluation mamba vs transformer"`
  - `"scaling laws state space models compute-optimal language modeling"`

## 4. Axis 4: Failure Modes & Open Research Frontiers
* **Key Question**: *Where does the paradigm break down, and how are researchers resolving these limits?*
* **Search Targets**: Negative results, ablation studies, expressivity lower bounds, and hybrid architectures.
* **Example Query Formulations**:
  - `"state space model associative recall failure state tracking limits"`
  - `"hybrid transformer ssm architecture jamba zamba recurrent depth"`

---

## Sub-Agent Delegation Protocol

When delegating across sub-agents:
1. Assign **Subagent 1** to **Axis 1 & Axis 2** (Theory, Formulation, Hardware Mechanics).
2. Assign **Subagent 2** to **Axis 3** (Empirical Benchmarks, Scaling Laws, Comparative Performance).
3. Assign **Subagent 3** to **Axis 4** (Edge Cases, Negative Results, Hybrid Frontiers).

Each sub-agent must return:
- List of 2-4 verified papers with arXiv IDs / DOIs.
- Concrete quantitative metrics or equations.
- Identified limitations and consensus takeaways.

