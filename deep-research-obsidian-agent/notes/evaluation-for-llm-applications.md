---
title: "Evaluation for LLM Applications"
created: 2026-11-30
updated: 2026-11-30
tags:
  - research/llm-evaluation
  - research/ai-engineering
  - research/llmops
aliases:
  - "LLM Evals"
  - "Evaluation for LLM Applications"
  - "AI Application Evaluation"
status: complete
sources_count: 23
---

> [!abstract] Executive Summary
> **Evaluation for LLM Applications** (commonly termed **LLM Evals**) is the engineering discipline of systematically measuring the quality, reliability, safety, latency, and cost of software systems built on [[Large Language Models]] [1][2]. Unlike static foundation-model leaderboards (such as [[MMLU]]), application evaluation grades an entire probabilistic pipeline—including prompts, retrieval systems, tool calls, and multi-turn [[AI Agents]]—against domain-specific failure modes using a layered combination of deterministic assertions, [[LLM-as-a-Judge]] rubrics, and calibrated human review [1][2][3]. Between 2023 and 2026, the field matured from ad-hoc "vibe checks" and lexical overlap metrics ([[BLEU]], [[ROUGE]]) into continuous CI/CD **eval-driven development** backed by [[OpenTelemetry]] GenAI semantic conventions (`gen_ai.evaluation.result`), reference-free RAG diagnostics ([[Ragas]], [[TruLens]]), and open-source evaluator models ([[Prometheus 2]]) [4][8][13][14]. Despite strong human-judge alignment exceeding 80% for frontier evaluators, production teams must actively defend against judge biases (position, verbosity, self-enhancement), [[Goodhart's Law]] benchmark overfitting, and non-deterministic agent trajectories [3][21][22].

---

## Table of Contents

- [[#1. Foundations & First Principles]]
- [[#2. Historical Evolution & Key Milestones]]
- [[#3. Architecture & Internal Mechanics]]
- [[#4. Ecosystem, Key Players & Implementations]]
- [[#5. Comparative Analysis & Trade-offs]]
- [[#6. Practical Applications, Patterns & Case Studies]]
- [[#7. Limitations, Risks & Future Trajectory]]
- [[#References]]

---

## 1. Foundations & First Principles

Evaluating an LLM-powered application is fundamentally different from benchmarking a standalone foundation model [1][2]. Foundation-model benchmarks (such as [[MMLU]] or [[GSM8K]]) measure general pre-trained capabilities on static, closed-ended datasets, whereas **application evaluation** measures whether an end-to-end system—comprising system prompts, [[Retrieval-Augmented Generation]] (RAG) pipelines, guardrails, and external tool integrations—satisfies specific product requirements on real user distributions [2][17]. Because a minor prompt edit to fix tone can silently break a downstream JSON schema or introduce factual hallucinations, systematic evals replace informal "vibe checks" with repeatable, automated regression gates [2].

Traditional deterministic software testing and classical NLP metrics fail for LLM applications for three structural reasons [1][6]:

1. **Non-Determinism:** Identical inputs can yield different valid phrasings or distinct multi-step tool-calling trajectories across runs, rendering exact-match assertions brittle for open-ended generation [1].
2. **Semantic Equivalence Under Lexical Variation:** Classical surface-form metrics such as [[BLEU]] and [[ROUGE]] count exact $n$-gram overlaps against a reference string, unfairly penalizing accurate paraphrases and synonyms [4][5][6].
3. **Multi-Component Failure Attribution:** In a RAG or agentic application, a poor final answer may stem from bad chunk retrieval, context-window truncation, prompt instruction drift, or a hallucinating generator—requiring component-level diagnostics rather than a single end-to-end score [8][10].

> [!info] Core Taxonomy of LLM Application Evaluation
> Industry frameworks classify LLM evaluations along four orthogonal axes [1][2][10]:
> - **Offline vs. Online:** *Offline evals* run against curated golden datasets in local dev or CI/CD before deployment; *online evals* score live production traces asynchronously or via real-time guardrail proxies [2][14].
> - **Reference-Based vs. Reference-Free:** *Reference-based* evals compare outputs against human-authored ground truth; *reference-free* evals assess properties like faithfulness to retrieved context or rubric adherence without requiring a gold answer [7][8].
> - **Outcome vs. Trajectory (Transcript):** *Outcome grading* checks only the final response or environment state; *trajectory grading* inspects intermediate reasoning steps, tool arguments, and error recovery [1].
> - **Quality vs. Operational Constraints:** Production readiness requires tracking accuracy alongside **token cost** and **p95 latency**, as a +2% quality gain that doubles latency is often a net product regression [2][19].

---

## 2. Historical Evolution & Key Milestones

The methodology for evaluating generated text has undergone three major paradigm shifts over the past two decades—moving from lexical surface matching to contextual embeddings, and ultimately to reasoning-capable model judges and dynamic agent environments [3][6][11].

```mermaid
flowchart LR
    A["2002-2004: Lexical N-Grams (BLEU, ROUGE)"] --> B["2019: Contextual Embeddings (BERTScore)"]
    B --> C["2023: LLM-as-a-Judge & RAG Evals (G-Eval, MT-Bench, Ragas)"]
    C --> D["2023-2024: Agentic & Open Judges (SWE-bench, GAIA, Prometheus 2)"]
    D --> E["2025-2026: CI/CD Evals, OTel GenAI & Reasoning Judges"]
```

### From Lexical Overlap to Neural Semantics (2002–2019)

In 2002, Papineni et al. introduced **BLEU** (*Bilingual Evaluation Understudy*) at ACL to automate machine translation scoring via modified $n$-gram precision [4]. In 2004, Chin-Yew Lin introduced **ROUGE** (*Recall-Oriented Understudy for Gisting Evaluation*) for automatic summarization evaluation [5]. While foundational for two decades, both metrics failed to capture semantic equivalence when models generated valid paraphrases [6]. In April 2019, Zhang et al. published **BERTScore** (`arXiv:1904.09675`, ICLR 2020), replacing exact string matching with cosine similarity over contextual [[BERT]] token embeddings, achieving significantly stronger correlation with human judgments [6].

### The LLM-as-a-Judge & RAG Breakthrough (2023)

The arrival of instruction-tuned chat assistants rendered static NLP benchmarks insufficient for open-ended helpfulness and reasoning [3][7]. Three landmark 2023 papers defined modern LLM application evaluation:

- **G-Eval (March 2023):** Liu et al. (`arXiv:2303.16634`, EMNLP 2023) introduced a Chain-of-Thought (CoT) form-filling paradigm using GPT-4 as a reference-free evaluator, achieving a **0.514 Spearman correlation** with human annotators on summarization [7].
- **MT-Bench & Chatbot Arena (June 2023):** Zheng et al. (`arXiv:2306.05685`, NeurIPS 2023) formalized **[[LLM-as-a-Judge]]**, demonstrating that GPT-4 achieves **over 80% agreement** with human preferences—matching inter-human agreement—while cataloging position, verbosity, and self-enhancement biases [3].
- **Ragas (September 2023):** Es et al. (`arXiv:2309.15217`) introduced automated, reference-free component evaluation for RAG pipelines across Faithfulness, Answer Relevance, and Context Relevance [8].

> [!info] The Shift to Dynamic Agent Benchmarks (Late 2023–2024)
> Static single-turn benchmarks proved inadequate once LLMs began executing multi-step code edits and web workflows. In October 2023, Jimenez et al. released **[[SWE-bench]]** (`arXiv:2310.06770`), testing whether agents can resolve real GitHub issues and pass repository unit tests—where initial frontier models resolved under 2% of issues [11]. One month later, Mialon et al. released **[[GAIA]]** (`arXiv:2311.12983`), where humans scored ~92% compared to ~15% for early AI assistant systems [12].

By 2024–2026, open-source specialized judges like **[[Prometheus 2]]** (Kim et al., May 2024, EMNLP 2024) closed the gap with proprietary evaluators [13], while engineering teams standardized on **eval-driven development**—integrating [[OpenTelemetry]] GenAI telemetry and CI/CD regression gates directly into application release pipelines [1][14][16].

---

## 3. Architecture & Internal Mechanics

A production-grade LLM evaluation architecture connects offline experimentation, automated CI/CD gating, and online production observability into a continuous feedback loop [1][2][14].

```mermaid
flowchart TD
    GD["Golden Dataset & Failure Traces"] --> RUN["Evaluation Runner / Harness"]
    APP["LLM App (Prompts, RAG, Tools)"] --> RUN
    RUN --> TR["Full Execution Transcript & OTel Spans"]
    TR --> G1["Code-Based Graders (Schema, Regex, Unit Tests)"]
    TR --> G2["Model-Based Graders (LLM-as-a-Judge / RAG Metrics)"]
    G1 --> AGG["Score Aggregator & CI/CD Regression Gate"]
    G2 --> AGG
    AGG -->|"Pass"| PROD["Production Deployment"]
    AGG -->|"Fail"| DBG["Transcript Inspection & Axial Coding"]
    PROD -->|"Online Sampling & gen_ai.evaluation.result"| CAL["Human Calibration & New Failure Cases"]
    CAL --> GD
```

### Core Pipeline Mechanics

1. **Task & Golden Dataset Construction:** Teams curate 50–100+ representative test cases (starting from 20–50 real failure traces) covering happy paths, adversarial inputs, and abstention cases [1][2].
2. **Multi-Trial Execution & Reliability Metrics:** Because agentic and generative outputs are stochastic, Anthropic recommends running multiple trials per task and measuring both **`pass@k`** (probability of succeeding *at least once* in $k$ attempts, suited for human-in-the-loop workflows) and **`pass^k`** (probability of succeeding on *all $k$ attempts*, required for autonomous production reliability) [1].
3. **Layered Grading Strategy:**
   - **Code-Based Graders:** Fast, deterministic assertions (Pydantic schema validation, regex, SQL/unit-test execution, database state checks) [1][2].
   - **LLM-as-a-Judge:** Evaluates semantic quality via **pointwise** (1–5 rubric), **pairwise** (A vs. B comparison), or **reference-guided** prompts [3][13]. **G-Eval** refines pointwise scoring by extracting token log-probabilities for score digits and computing their weighted sum to avoid coarse integer ties [7].

### RAG Evaluation Mechanics (Ragas & TruLens)

RAG evaluation isolates retrieval failures from generation hallucinations [8][10]. **[[TruLens]]** frames this as the **RAG Triad** across three edges: *Context Relevance* (Query $\rightarrow$ Context), *Groundedness* (Context $\rightarrow$ Answer), and *Answer Relevance* (Query $\rightarrow$ Answer) [10]. **[[Ragas]]** operationalizes these metrics mathematically [9]:

- **Faithfulness:** An LLM decomposes the generated answer into atomic claims and verifies each against the retrieved context [9]:
  $$\text{Faithfulness} = \frac{|\text{Supported Claims in Answer}|}{|\text{Total Claims in Answer}|}$$
- **Context Precision@K:** Evaluates whether relevant chunks ($v_k \in \{0, 1\}$) are ranked near the top of the $K$ retrieved passages [9]:
  $$\text{Context Precision@K} = \frac{\sum_{k=1}^{K} \left(\text{Precision@k} \times v_k\right)}{\text{Total Relevant Chunks in Context}}$$
- **Answer Relevancy:** An LLM reverse-engineers $n$ hypothetical questions $Q'_i$ from the generated answer $A$, embeds them with model $E$, and computes mean cosine similarity against the original query $Q$ [9]:
  $$\text{Answer Relevancy} = \frac{1}{n} \sum_{i=1}^{n} \frac{E(Q) \cdot E(Q'_i)}{\|E(Q)\| \, \|E(Q'_i)\|}$$

> [!tip] Agent Trajectory vs. Outcome Grading
> For multi-turn [[AI Agents]], grading only the final text output masks dangerous failure modes where an agent reaches a plausible answer by hallucinating tool parameters or bypassing constraints [1]. Evaluation harnesses must capture the full **transcript** (intermediate reasoning, tool-call arguments, and environment state transitions) and grade both trajectory validity and final environment state [1].

---

## 4. Ecosystem, Key Players & Implementations

The LLM evaluation ecosystem spans open-source testing libraries, commercial observability platforms, specialized evaluator models, and emerging telemetry standards [14][15].

| Tool / Platform | Maintainer | License | Primary Focus |
|---|---|---|---|
| **DeepEval** | Confident AI | Apache 2.0 | Pytest-style LLM unit testing, G-Eval, RAG & agent metrics [15] |
| **Ragas** | Vibrant Labs | Apache 2.0 | Reference-free RAG & agentic evaluation, synthetic test generation [8][15] |
| **Promptfoo** | Promptfoo | MIT | CLI/CI-first prompt matrix testing, red-teaming & security evals [15] |
| **Inspect AI** | UK AI Security Institute (AISI) | MIT | Extensible agentic, tool-use, and frontier safety evaluations [15] |
| **Arize Phoenix** | Arize AI | Apache 2.0 | OpenTelemetry/OpenInference-native tracing, RAG & embedding analytics [15] |
| **Langfuse** | Langfuse | MIT (Open-Core) | Open-source LLM tracing, prompt management & eval pipelines [15] |
| **LangSmith** | LangChain | Commercial | Deep LangChain/LangGraph tracing, datasets & human feedback queues |
| **Braintrust** | Braintrust | Commercial | Eval-first prompt diffs, playground scoring & CI/CD regression gates [19] |
| **W&B Weave** | Weights & Biases | Commercial | Lightweight `@weave.op()` tracing & experiment tracking for ML teams |

### Open-Source Evaluator Models & Telemetry Standards

- **Specialized Open Judges:** **Prometheus 2** (`prometheus-7b-v2.0` on Mistral-7B and `prometheus-8x7b-v2.0` on Mixtral-8x7B) provides transparent, self-hostable evaluation supporting both direct rubric scoring and pairwise ranking [13].
- **OpenTelemetry GenAI Semantic Conventions:** To prevent vendor lock-in across tracing SDKs, [[OpenTelemetry]] defines the `gen_ai.*` namespace for inference spans (`chat`, `execute_tool`, `invoke_agent`) alongside the **`gen_ai.evaluation.result`** event [14]. Parented to the graded inference span via `gen_ai.response.id`, this event standardizes `gen_ai.evaluation.name`, `gen_ai.evaluation.score.value`, and `gen_ai.evaluation.explanation` across observability backends such as Datadog, Dynatrace, Grafana, and MLflow [14].

> [!info] Ecosystem Convergence Around Open Standards
> While proprietary platforms such as [[LangSmith]] and [[Braintrust]] offer tightly integrated UIs for dataset curation and prompt diffing, observability-first tools like [[Arize Phoenix]] are converging on OpenTelemetry and OpenInference so teams can instrument applications once and route evaluation telemetry to any backend [14].

---

## 5. Comparative Analysis & Trade-offs

Selecting an evaluation strategy requires balancing cost, latency, objectivity, and semantic expressiveness across grading mechanisms and judge models [1][2][13].

| Dimension | Deterministic Code Assertions | Embedding / NLI Metrics (e.g., BERTScore, NLI) | LLM-as-a-Judge (Frontier API) | Fine-Tuned Open Judge (e.g., Prometheus 2) | Human Expert Evaluation |
|---|---|---|---|---|---|
| **Cost per 1k Evals** | Near \$0 (CPU only) | Low (local GPU/CPU) | Medium–High (API tokens) | Low–Medium (self-hosted GPU) | Very High (expert labor) |
| **Latency** | Sub-millisecond | Tens of milliseconds | Hundreds of ms to seconds | Tens to hundreds of ms | Hours to days |
| **Semantic Nuance** | None (structural only) | Moderate (similarity/entailment) | High (follows complex rubrics) | High (custom rubrics) [13] | Gold standard |
| **Determinism** | 100% deterministic | Deterministic | Probabilistic (temperature-sensitive) | Probabilistic | Subject to inter-annotator drift |
| **Primary Bias Risk** | Brittle to valid phrasing | Insensitive to subtle logic | Position, verbosity, self-enhancement [3] | Inherits training judge biases | Cognitive fatigue |
| **Best Use Case** | JSON schemas, regex, unit tests [2] | Summarization NLI consistency, cosine checks [17] | Open-ended quality, RAG faithfulness [8] | High-volume private/on-prem evals [13] | Calibrating automated judges [1][17] |

### Frontier Judges vs. Reasoning Judges vs. Open Judges

- **Standard Frontier Judges (GPT-4o, Claude Sonnet/Opus):** Achieve >80% agreement with human preferences on general conversational tasks and are fast to prototype via prompting [3], but incur ongoing API costs, data-egress concerns, and potential self-enhancement bias [13][21].
- **Fine-Tuned Open Judges (Prometheus 2):** Across 4 direct-assessment and 4 pairwise-ranking benchmarks, Prometheus 2 achieved the highest human and GPT-4 correlation among tested open-source evaluators while allowing full on-premise deployment and custom rubrics [13].
- **Large Reasoning Model (LRM) Judges (o1/o3, DeepSeek-R1):** Outperform single-shot judges on complex multi-step math, code, and nested conditional rubrics, and resist superficial style-spoofing attacks [23]. However, internal "thinking tokens" make LRMs cost-prohibitive for high-volume logs [23].

> [!warning] Decision Caveat: The Cascading Judge Pattern
> Running a frontier reasoning model on 100% of production traces rarely justifies the token cost [23]. Production teams increasingly deploy a **cascading judge architecture**: deterministic assertions filter structural failures first, fast non-reasoning or fine-tuned open judges score routine traffic, and only ambiguous or high-stakes edge cases route to frontier reasoning judges [1][23].

---

## 6. Practical Applications, Patterns & Case Studies

Real-world engineering teams treat evaluation as an iterative product-engineering loop anchored in production failure data rather than synthetic benchmarks [16][17].

### Methodology: Error Analysis via Open & Axial Coding

Hamel Husain and Shreya Shankar advocate deriving evaluation suites directly from real user traces through qualitative **error analysis** [16]:

1. **Collect Traces:** Sample ~100 diverse production or seeded interaction traces [16].
2. **Open Coding:** A domain expert manually inspects at least the first 30 traces, writing free-form notes on the *first* root failure observed in each trace [16].
3. **Axial Coding:** Cluster those open-ended notes into a structured **failure taxonomy** (e.g., *hallucinated tool arguments*, *ignored negative constraints*, *stale retrieval chunk*) and count their frequencies until reaching **theoretical saturation** [16].
4. **Task-Specific Metrics:** Eugene Yan emphasizes matching metrics to the task rather than using generic scores—using Precision/Recall and PR-AUC for imbalanced classification, NLI models for summarization consistency, chrF/COMET/BLEURT for translation, and suffix-overlap checks for copyright regurgitation [17].

> [!example] Case Study: DoorDash Support & Search Evaluation Flywheel
> DoorDash encountered subtle hallucinations in customer support chatbots (such as misreading order status windows and fabricating refund policies) alongside complex multi-intent search queries [18]. To scale testing beyond manual QA, DoorDash built an **offline simulation and evaluation flywheel**: an LLM-powered customer simulator replays and pushes back on multi-turn support transcripts, while a calibrated LLM-as-a-judge grades adherence against human-adjudicated tags [18]. Adding a structured "case state" layer to strip noisy tool histories further curbed context-induced hallucinations, while Whole-Page Relevance (WPR) AutoEval slashed search evaluation turnaround times [18].

> [!example] Case Study: Notion & Klarna Production Scaling
> - **Notion:** Coordinating AI quality across 70+ engineers and tens of millions of users, Notion centralized golden datasets and CI/CD regression gates in **Braintrust** so every prompt or model change is benchmarked before merge [19]. Partnering with Fireworks AI to fine-tune smaller open-weight models for enterprise agentic workflows cut latency from **~2 seconds to ~350ms** while preserving evaluation quality [19].
> - **Klarna:** Running global multi-agent customer support with LangGraph and **LangSmith**, Klarna adopted test-driven LLM development for routing and prompt iteration [20]. Their deployment highlighted a critical operational lesson: optimizing purely for automation rate or cost degrades complex-case resolution, requiring continuous evaluation of escalation accuracy and repeat-contact rates [20].

> [!tip] Best Practice: Calibrate Your Judge Like an ML Model
> Never trust an LLM-as-a-judge prompt blindly [17]. Treat the evaluator itself as a classifier: sample 50–100 traces, have a domain expert label pass/fail, and measure agreement (e.g., Cohen's $\kappa$ or F1) between your judge prompt and human labels before enabling it as a CI/CD gate [1][17].

---

## 7. Limitations, Risks & Future Trajectory

Even mature evaluation pipelines face structural failure modes stemming from judge psychology, metric gaming, and rapidly evolving agentic environments [3][21][22].

### Systematic Biases in LLM-as-a-Judge

Research surveys and empirical audits (including Zheng et al. and Shi et al., `arXiv:2406.07791`) document four persistent evaluator biases [3][21]:

- **Position (Order) Bias:** Judges systematically favor responses in a specific slot (typically primacy bias toward Option A); swapping A/B order frequently flips verdicts [3][21]. *Mitigation:* Run bidirectional swaps (A/B and B/A) and discard or tie-break inconsistent pairs [3][21].
- **Verbosity Bias:** Judges equate length with thoroughness, rewarding padded answers over concise, accurate ones [3][21]. *Mitigation:* Use length-controlled scoring rubrics or explicitly penalize filler [21].
- **Self-Enhancement Bias:** Evaluators favor outputs generated by their own model family over competing architectures [3][21]. *Mitigation:* Use cross-family judges (e.g., grading an OpenAI model with Claude or Prometheus 2) [21].
- **Prompt & Rubric Sensitivity:** Minor wording changes in judge prompts can shift absolute scores, requiring version-controlled judge prompts [2][21].

> [!warning] Critical Limitation: Goodhart's Law & Benchmark Contamination
> *"When a measure becomes a target, it ceases to be a good measure"* [22]. Public static benchmarks (e.g., MMLU, GSM8K, HumanEval) suffer from **training-corpus contamination** (memorizing answers from Common Crawl or GitHub) and **leaderboard overfitting** [22]. Models scoring >85% on MMLU have been observed to drop sharply on freshly constructed, contamination-resistant tests like SimpleQA [22]. For application teams, overfitting to a static internal golden set creates the same blind spot—requiring continuous rotation of live production failure traces [1][22].

> [!question] Open Research Question: Grading Tool-Integrated & Non-Deterministic Agents
> As agents autonomously browse the web, execute shell commands, and mutate external databases over long horizons, how can evaluators verify correctness without brittle trajectory matching or expensive sandbox resets [1][23]?

### Future Trajectory (2025–2026+)

1. **Dynamic & Procedural Benchmarks:** Static test files are giving way to crowdsourced blind arenas (Chatbot Arena) and runtime procedural task generation that mutates parameters and sandbox states on the fly to defeat memorization [22].
2. **Reasoning & Tool-Integrated Judges (TIR):** Large Reasoning Models (o1/o3, DeepSeek-R1) and RL-trained **Tool-Integrated Reasoning judges** are emerging to verify claims by actively executing Python scripts, running unit tests, or querying databases mid-evaluation—using **PlanJudge** style pre-planning to curb bias [23].
3. **Unified Telemetry-to-Eval Loops:** Deeper adoption of [[OpenTelemetry]] GenAI semantic conventions will unify APM observability, online safety guardrails, and offline CI/CD regression suites into a single data plane [14].

---

## References

[1] Anthropic. "Demystifying Evals for AI Agents." *Anthropic Engineering*, 2025. https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents

[2] OpenAI. "Evaluation Best Practices." *OpenAI Platform Documentation*, 2024–2025. https://platform.openai.com/docs/guides/evaluation-best-practices

[3] Lianmin Zheng, Wei-Lin Chiang, Ying Sheng, Siyuan Zhuang, Zhanghao Wu, Yonghao Zhuang, Zi Lin, Zhuohan Li, Dacheng Li, Eric P. Xing, Hao Zhang, Joseph E. Gonzalez, and Ion Stoica. "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena." *NeurIPS 2023 Datasets and Benchmarks Track* (`arXiv:2306.05685`), June 2023. https://arxiv.org/abs/2306.05685

[4] Kishore Papineni, Salim Roukos, Todd Ward, and Wei-Jing Zhu. "Bleu: a Method for Automatic Evaluation of Machine Translation." *Proceedings of the 40th Annual Meeting of the Association for Computational Linguistics (ACL)*, pp. 311–318, 2002. https://aclanthology.org/P02-1040/

[5] Chin-Yew Lin. "ROUGE: A Package for Automatic Evaluation of Summaries." *Text Summarization Branches Out (ACL Workshop)*, pp. 74–81, July 2004. https://aclanthology.org/W04-1013/

[6] Tianyi Zhang, Varsha Kishore, Felix Wu, Kilian Q. Weinberger, and Yoav Artzi. "BERTScore: Evaluating Text Generation with BERT." *ICLR 2020* (`arXiv:1904.09675`), April 2019. https://arxiv.org/abs/1904.09675

[7] Yang Liu, Dan Iter, Yichong Xu, Shuohang Wang, Ruochen Xu, and Chenguang Zhu. "G-Eval: NLG Evaluation using GPT-4 with Better Human Alignment." *EMNLP 2023* (`arXiv:2303.16634`), March 2023. https://arxiv.org/abs/2303.16634

[8] Shahul Es, Jithin James, Luis Espinosa-Anke, and Steven Schockaert. "Ragas: Automated Evaluation of Retrieval Augmented Generation." *arXiv:2309.15217*, September 2023. https://arxiv.org/abs/2309.15217

[9] Vibrant Labs / Ragas. "Available Metrics: Faithfulness, Context Precision, Answer Relevancy." *Ragas Documentation*, 2024–2025. https://docs.ragas.io/

[10] TruEra / Snowflake. "The RAG Triad: Context Relevance, Groundedness, and Answer Relevance." *TruLens Documentation*, 2024. https://www.trulens.org/

[11] Carlos E. Jimenez, John Yang, Alexander Wettig, Shunyu Yao, Kexin Pei, Ofir Press, and Karthik Narasimhan. "SWE-bench: Can Language Models Resolve Real-World GitHub Issues?" *ICLR 2024* (`arXiv:2310.06770`), October 2023. https://arxiv.org/abs/2310.06770

[12] Grégoire Mialon, Clémentine Fourrier, Craig Swift, Thomas Wolf, Yann LeCun, et al. "GAIA: a benchmark for General AI Assistants." *arXiv:2311.12983*, November 2023. https://arxiv.org/abs/2311.12983

[13] Seungone Kim, Juyoung Suk, Shayne Longpre, Bill Yuchen Lin, Jamin Shin, Sean Welleck, Graham Neubig, Moontae Lee, Kyungjae Lee, and Minjoon Seo. "Prometheus 2: An Open Source Language Model Specialized in Evaluating Other Language Models." *EMNLP 2024* (`arXiv:2405.01535`), May 2024. https://arxiv.org/abs/2405.01535

[14] OpenTelemetry. "Semantic Conventions for Generative AI Systems (`gen_ai.evaluation.result`)." *OpenTelemetry Specification*, 2024–2025. https://opentelemetry.io/docs/specs/semconv/gen-ai/

[15] Confident AI, Vibrant Labs, Promptfoo, Langfuse, Arize AI, and UK AISI. "Open-Source LLM Evaluation Repositories (`deepeval`, `ragas`, `promptfoo`, `langfuse`, `phoenix`, `inspect_ai`)." *GitHub*, 2024–2026. https://github.com/UKGovernmentBEIS/inspect_ai

[16] Hamel Husain and Shreya Shankar. "Your AI Product Needs Evals & Error Analysis (Open and Axial Coding)." *Hamel.dev*, 2024–2025. https://hamel.dev/blog/posts/evals/

[17] Eugene Yan. "Task-Specific LLM Evals that Do & Don't Work." *eugeneyan.com*, 2024. https://eugeneyan.com/writing/evals/

[18] DoorDash Engineering. "Simulation & Evaluation Flywheels for Customer Support and Search." *DoorDash Engineering / InfoQ*, 2024–2025. https://careersatdoordash.com/

[19] Braintrust and Fireworks AI. "How Notion Scales AI Evals and Fine-Tuned Open Models." *Braintrust & Fireworks AI Case Studies*, 2024–2025. https://www.braintrust.dev/

[20] LangChain. "Klarna AI Assistant: Test-Driven Multi-Agent Workflows." *LangChain Blog*, 2024–2025. https://blog.langchain.dev/

[21] Lin Shi, Chiyu Ma, Wenhua Liang, Xingjian Diao, Weicheng Ma, and Soroush Vosoughi. "Judging the Judges: A Systematic Study of Position Bias in LLM-as-a-Judge." *arXiv:2406.07791*, June 2024. https://arxiv.org/abs/2406.07791

[22] Multiple Authors. "Goodhart's Law, Benchmark Contamination, and Dynamic LLM Evaluation." *arXiv / AI Research Literature*, 2024–2025. https://arxiv.org/

[23] ACL Anthology & FutureAGI. "Large Reasoning Models as Judges and Tool-Integrated Evaluation." *ACL Anthology / Research*, 2025–2026. https://aclanthology.org/
