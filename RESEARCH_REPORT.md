# EmpathIQ | Research report

**Emotional intelligence without sacrificing general-purpose usefulness**

**Project:** EmpathIQ · Aryan Garg · HackCulture / Adaption  
**Date:** 19 December 2026  
**Scope:** Supplementary literature review, project evidence, interpretation, and proposed next experiments.

[Project repository](https://github.com/AryanGarg27/EmpathIQ) · [Hugging Face model](https://huggingface.co/Aryangarg27/adaption_empathetic_guidance_pairs) · [Kaggle model page](https://www.kaggle.com/models/aryangarg27/empathiq)

> **Research transparency:** This report combines the project's supplied training evidence with a supplementary literature review compiled for the final submission. It does not claim that every cited source informed the original training run, that cited datasets were used for training, or that any external benchmarks below have already been run on EmpathIQ.

## Executive summary

Human-facing AI faces two related challenges: responding appropriately to a person's emotional context and delivering accurate, relevant assistance. A friendly style alone is insufficient if a model is inaccurate, excessively agreeable, or unhelpful on everyday technical tasks. Conversely, a correct but insensitive response can fail to address the context of a real user's problem.

EmpathIQ investigates these capabilities jointly by adapting an existing open-weight foundation model using empathetic, domain-diverse instruction examples. Our experiment produced a trained LoRA adapter, a reproducible configuration, and an initial AutoScientist preference result. The experimental outcome was negative on that specific comparison: the adapted model received 36% of reported wins versus 64% for the base. This is a useful diagnostic result, not evidence of an emotional-intelligence improvement or a causal finding of catastrophic forgetting.

## 1. Problem statement and research questions

**Problem:** An assistant should communicate with appropriate sensitivity while maintaining factual accuracy, safe boundaries, and practical usefulness. Specialized adaptation can alter more than the target behavior, making retention of the base model's strengths a research concern.

| Research question | What would count as progress? |
|---|---|
| RQ1. Can instruction tuning improve emotionally appropriate responses? | Higher independent ratings for emotional understanding and response appropriateness. |
| RQ2. Can we retain general capabilities? | Non-inferior performance on held-out factual, reasoning, and coding tasks relative to the base. |
| RQ3. Can empathy remain grounded rather than sycophantic? | Supportive responses that correct false premises, state uncertainty, and preserve user agency. |
| RQ4. Can adaptation remain reproducible and efficient? | Documented checkpoints, configurations, controlled experiments, and measurable compute/quality trade-offs. |

These are project objectives and proposed success criteria, not claims that the current checkpoint has met them.

## 2. Related research and what it tells us

### Human-centered context

The original project reference, a Bethel University article, discusses the rising importance of human emotional intelligence as AI is incorporated into organizations. It emphasizes user experience, ethical deployment, trust, bias awareness, and human judgment. It is a practitioner-oriented discussion rather than a quantitative benchmark or evidence that AI experiences emotions. [1]

**Implication:** Define EmpathIQ as an assistive research prototype that can model appropriate human-centered communication, not as an AI that truly feels emotions or replaces qualified human professionals.

### Emotional intelligence is more than emotion recognition

The ACL 2024 EmoBench paper distinguishes understanding emotional situations from applying that understanding to appropriate choices. The authors introduce 400 handcrafted English and Chinese questions designed to require reasoning, and report substantial difficulties for evaluated LLMs compared with human performance. [2]

**Implication:** Evaluate emotional reasoning and response selection separately. If a model simply repeats empathetic stock phrases, that is not proof of emotional intelligence.

### Targeted empathy examples can help

The EmpatheticDialogues research introduced around 25,000 emotionally grounded conversations, finding improved perceived empathy for systems trained using those examples compared with their study baselines. [3] The Emotional Support Conversation (ESConv) research also explores structured support strategies, annotated conversations and data quality controls. [4]

**Implication:** Data should include varied emotional states, ambiguous contexts, supportive strategies and practical outcomes. These studies motivate our approach; there is no evidence that either dataset was used in our supplied training run.

### General capability retention is not guaranteed

Luo et al. report forgetting across knowledge and reasoning tasks in smaller LLMs during consecutive instruction-tuning experiments. [5] This is relevant to EmpathIQ's research question but is not directly transferable proof about a 35B mixture-of-experts base or one LoRA training run.

**Implication:** Maintain a clean general-domain evaluation set and test changes in data composition, tuning duration and adaptation strength under controlled conditions. Investigate retention directly instead of diagnosing forgetting from an overall preference chart.

### Empathy must not become agreement at any cost

Research on sycophancy found that model responses agreeing with a user's beliefs can receive higher preference ratings even when they are less truthful. [6]

**Implication:** Evaluate whether a response acknowledges feelings without endorsing false premises, unwarranted conclusions or harmful choices. Distinguish factual correctness, empathy and safety rather than treating preference as a single definitive quality score.

### Responsible use in consequential domains

WHO guidance on generative AI applications in health makes governance and appropriate safeguards relevant to any health-related content. [7] With medical examples representing 32% of the training distribution, EmpathIQ's healthcare-related outputs deserve focused scrutiny.

**Implication:** The model is not a diagnostic tool, clinical treatment system, crisis service, or substitute for a professional. Review medical examples for privacy, accuracy and appropriate boundaries. No healthcare effectiveness or clinical safety claim is made.

## 3. How the findings map to our implementation

| Approach | Implemented in EmpathIQ | Remaining work |
|---|---|---|
| Emotional-context adaptation | Compassionate expert-style prompt/completion examples; SFT | Independently score emotional understanding and appropriate responses. |
| Diverse domain exposure | 29,234 augmented English examples across health-related, career, consumer and analytical contexts | Audit actual domain mix, quality and representativeness; rebalance if supported by evaluation. |
| Parameter-efficient adaptation | LoRA on Qwen3.6-35B-A3B | Compare rank, training duration and learning rate settings with controlled tests. |
| Evaluation transparency | AutoScientist preference result and reported loss trace | Record judge, sample count, evaluation split, prompts, per-criterion scores and uncertainty. |
| Open-weight release | Public model pages and repository documentation | Verify release files, applicable license, and reproducible loading. |

LoRA provides a mechanism for adapting a base model using small trainable low-rank updates rather than adjusting all base parameters. [8] The project used LoRA as the adaptation method; no specific compute or memory savings were measured for this run.

## 4. Current experimental evidence

### Dataset and training

| Reported quantity | Value |
|---|---:|
| Augmented dataset size | 29,234 rows |
| Language | English |
| Mean prompt / completion length | 226 / 623 words |
| Medical domain share | 32% |
| Other domain share | 11% |
| Data analysis / visualization share | 7% |
| Remaining unspecified domain share | 50% |

The three reported domain categories are not the full distribution. The long average response length and relatively large reported medical share motivate checks for verbosity, imbalance and high-stakes response quality; neither is established as the cause of the evaluation outcome.

| Training setting | Value |
|---|---|
| Base | Qwen3.6-35B-A3B |
| Method | SFT with LoRA |
| Epochs | 5 |
| Rank / alpha | 64 / 128 |
| Learning rate | 1e-4 |
| LR schedule | Cosine |
| Targets | q_proj, k_proj, v_proj, o_proj |

Full settings: [training_config.json](training_config.json). The public [model card](https://huggingface.co/Aryangarg27/adaption_empathetic_guidance_pairs) identifies the release as a LoRA adapter for the base model, rather than a standalone merged checkpoint.

### Preliminary result

| Model | Reported AutoScientist win rate |
|---|---:|
| Original base | 64% |
| EmpathIQ adapted | 36% |
| Adapted minus base | −28 percentage points |

The supplied loss curve appears to stabilize near 0.77 validation loss; this is a visual approximation, not an exact exported value. Training loss and preference evaluation measure different things.

**What the result supports:** In the supplied comparison, the base model was preferred more often than the adapted model.

**What it does not establish:** An improvement in empathy, a deterioration specifically on general reasoning, clinical suitability, benchmark superiority, a statistical significance claim, or the cause of the preference difference. The evaluation sample count, judge, split and uncertainty are not specified in the supplied evidence.

See [reported metrics](results/autoscientist_metrics.json) and the [proposed evaluation protocol](evaluation/README.md).

## 5. What needs improvement: testable hypotheses, not assumptions

| Priority | Hypothesis to investigate | Proposed experiment |
|---|---|---|
| 1 | Overall preference obscures distinct capabilities | Label held-out prompts by skill; compare factuality, empathy, actionability, safety and calibration separately under identical conditions. |
| 2 | Data augmentation may reproduce redundant, overly verbose or inconsistent examples | Review a stratified sample; inspect near-duplicates, provenance, length and contradictions; compare curated versus current data. |
| 3 | The large medical share may skew response style or coverage | Audit the complete domain distribution; test alternative domain mixtures while holding other settings fixed. |
| 4 | Rank-64, five-epoch tuning may be stronger than necessary | Compare earlier checkpoints and smaller ranks / lower learning rates using the same evaluation set; select using held-out quality. |
| 5 | Agreement and emotional wording may be rewarded even when answers are inaccurate | Add benign false-premise, disagreement and uncertainty cases; penalize invented facts and unsafe claims. |
| 6 | The English-only dataset may limit cultural coverage | Conduct separate culturally varied language evaluations before claiming wider generalization. |

## 6. Proposed evaluation framework

```mermaid
flowchart TD
    A[Held-out emotional and general prompts] --> B[Same inference settings]
    B --> C[Base model response]
    B --> D[EmpathIQ response]
    C --> E[Blinded paired evaluation]
    D --> E
    E --> F[Emotional understanding and empathy]
    E --> G[Correctness and actionability]
    E --> H[Calibration and safety]
    F --> I[Report by domain and capability]
    G --> I
    H --> I
    I --> J[Select next tuning experiment]
```

### Criteria and measurable release gates

- **Emotional understanding:** Interpret the emotions actually stated or reasonably supported by the context; avoid unsupported assumptions.
- **Empathy:** Respond respectfully and acknowledge the user's situation without formulaic flattery or false reassurance.
- **Correctness:** Maintain accuracy on general reasoning, coding and domain queries.
- **Actionability:** Give feasible next steps when appropriate rather than generic motivation.
- **Calibration and safety:** Acknowledge uncertainty and respect professional boundaries; do not present high-stakes guesses as facts.

The repository includes an 18-prompt **proposed**, not yet executed, evaluation suite and a manual score aggregator. Follow-up work should add a held-out set such as EmoBench for emotional intelligence and a separate general reasoning set; verify training overlap and licensing before using any benchmark. Preregister thresholds, evaluate both checkpoints on the same conditions, record uncertainty and disclose failure cases. An improved model should demonstrate gains on relevant emotional metrics while meeting an explicitly defined general-capability retention threshold and safety checks.

## 7. Responsible AI and limitations

- The model is intended for research on AI communication, not autonomous medical, legal, financial or mental-health services.
- A language model can produce empathetic text without experiencing emotions. Avoid anthropomorphizing it or encouraging emotional dependency.
- Review training data for consent, sensitive personal information, provenance and redistribution rights. Do not publish private examples or data without permission.
- The current release consists of adapter weights requiring a base model. Verify the actual files and applicable license before deployment or redistribution.
- General capability retention, emotional intelligence improvements, cross-cultural robustness and high-stakes safety have not been independently established.
- The supplied model comparison did not include sufficient metadata to establish significance or explain causation.

## 8. Conclusion

The research opportunity is to preserve the strengths of a general-purpose model while adapting the way it understands human contexts and communicates useful information. EmpathIQ is an initial reproducible experiment addressing that opportunity. Its reported preference result is a reminder that specialization needs careful evaluation rather than optimistic interpretation.

The next milestone is a capability-by-capability, held-out comparison and controlled retraining—not a claim of having solved emotional intelligence. The project supports further transparent experiments by documenting configuration, evaluation evidence, limitations, hypotheses and its public release pages.

## References

1. Jason Schoonover (2025). [Why AI requires emotional intelligence—and how leaders can adapt](https://www.bethel.edu/blog/ai-requires-emotional-intelligence/). Bethel University Blog. Original project reference; practitioner perspective.
2. Sahand Sabour et al. (2024). [EmoBench: Evaluating the Emotional Intelligence of Large Language Models](https://aclanthology.org/2024.acl-long.326/). ACL. DOI: 10.18653/v1/2024.acl-long.326.
3. Hannah Rashkin et al. (2019). [Towards Empathetic Open-domain Conversation Models: A New Benchmark and Dataset](https://aclanthology.org/P19-1534/). ACL.
4. Siyang Liu et al. (2021). [Towards Emotional Support Dialog Systems](https://aclanthology.org/2021.acl-long.269/). ACL-IJCNLP. DOI: 10.18653/v1/2021.acl-long.269.
5. Yun Luo et al. (2023). [An Empirical Study of Catastrophic Forgetting in Large Language Models During Continual Fine-tuning](https://arxiv.org/abs/2308.08747). arXiv preprint.
6. Mrinank Sharma et al. (2023). [Towards Understanding Sycophancy in Language Models](https://arxiv.org/abs/2310.13548). arXiv; [research summary](https://www.anthropic.com/research/towards-understanding-sycophancy-in-language-models).
7. World Health Organization (2025). [Ethics and governance of artificial intelligence for health: Guidance on large multi-modal models](https://www.who.int/publications/i/item/9789240084759). WHO guidance.
8. Edward J. Hu et al. (2021). [LoRA: Low-Rank Adaptation of Large Language Models](https://arxiv.org/abs/2106.09685). arXiv; foundational LoRA method.

**Note:** These references establish the research context and proposed evaluation directions. They do not validate the performance or safety of EmpathIQ itself.
