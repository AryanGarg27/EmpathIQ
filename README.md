# EmpathIQ — Emotionally Intelligent, Domain-Adaptive AI

**HackCulture / Adaption — Build, Customize & Release Your Model**

EmpathIQ explores how an open-weight language model can combine emotionally aware communication with useful, domain-specific guidance. Its aim is not to imitate a therapist or replace experts, but to investigate whether fine-tuning can preserve general usefulness while improving the quality of human-centred responses.

## What we built

- Base model: `Qwen/Qwen3.6-35B-A3B`
- Training platform: Adaption Adaptive Data and AutoScientist
- Method: supervised fine-tuning (SFT), using LoRA
- Data: augmented `empathetic_guidance_pairs`, 29,234 English-language rows
- Target: empathetic, context-sensitive and actionable responses across multiple domains

The trained model was named `adaption_empathetic_guidance_pairs` in the supplied SFT configuration. Adaption's dashboard identifies the training run as `adaption_qwen3_6_35b_a3b_empathetic_guidance_pair_53278411`.

## Why this matters

General AI can be useful but may miss the emotional context of difficult decisions. EmpathIQ explores a more balanced response style: acknowledge emotions without assuming them, understand the problem, offer realistic next steps, state uncertainty, and avoid overconfident advice. The intended model is not restricted to emotional-support prompts; its dataset also contains examples drawn from general and domain-specific situations.

## Training pipeline

```mermaid
flowchart TD
  A[Empathetic guidance pairs] --> B[Adaption Adaptive Data augmentation]
  B --> C[29,234 English chat examples]
  C --> D[AutoScientist SFT + LoRA]
  E[Qwen3.6-35B-A3B base] --> D
  D --> F[Adapted model]
  F --> G[AutoScientist preference comparison]
  E --> G
  G --> H[Release documentation and limitations]
```

## Dataset profile

| Attribute | Reported value |
|---|---:|
| Rows | 29,234 |
| Language | English |
| Average prompt length | 226 words |
| Average completion length | 623 words |
| Medical domain | 32% |
| Other domain | 11% |
| Data analysis / visualization | 7% |

Only the top three domain shares were provided; the remaining 50% is not broken down here. Examples include compassionate expert-style prompt/completion pairs spanning emotional support, career guidance, consumer issues, medical-related contexts, financial disputes, and analytical questions. Data origin, redistribution rights, deduplication and personal-information review should be verified before any public dataset release.

## Reproducibility

The exact supplied training hyperparameters are in [training_config.json](training_config.json). The original model and training software are separate dependencies. The [Hugging Face release](https://huggingface.co/Aryangarg27/adaption_empathetic_guidance_pairs) identifies the artifact as a LoRA adapter requiring the Qwen3.6-35B-A3B base model. The published model card reports BF16 mixed-precision training with FP32 saved adapter tensors. The public page is accessible; individual weight files have not been independently checked. The Hub currently labels the license as "other"; verify its terms before redistribution.

| Parameter | Value |
|---|---|
| Epochs | 5 |
| LoRA rank / alpha | 64 / 128 |
| LoRA targets | q_proj, k_proj, v_proj, o_proj |
| Learning rate | 0.0001 |
| Scheduler | Cosine |
| Warmup ratio | 0.05 |
| Weight decay | 0.01 |
| Training on inputs | False |

## Evaluation and findings

The supplied AutoScientist preference chart reported:

| Model | Win rate on the dataset |
|---|---:|
| Base | 64% |
| Adapted | 36% |

The adapted model underperformed the base model by **28 percentage points** on this evaluation. This is a preliminary finding, not a claim of improvement or state-of-the-art performance. The number of comparisons, judge, evaluation split and confidence intervals were not supplied. The instruction-training chart shows validation loss stabilizing at approximately 0.77; a stable loss does not imply better preference performance.

A follow-up evaluation protocol, deliberately not represented as completed results, is provided in [evaluation/README.md](evaluation/README.md), with a small prompt suite and a scoring utility. Reported dashboard data are in [results/autoscientist_metrics.json](results/autoscientist_metrics.json).

## Limitations and next steps

1. Re-evaluate with held-out, deduplicated prompts across emotional intelligence and general reasoning.
2. Evaluate empathy, correctness, actionability, uncertainty, and safety separately.
3. Investigate whether augmentation, domain imbalance or tuning intensity hurt general performance; these are hypotheses, not demonstrated causes.
4. Explore less aggressive adaptation and checkpoint selection against separate validation sets.
5. Test for hallucination, sensitive-information disclosure, and unsafe guidance before real-world deployment.

The model is a research prototype, not a medical, legal, financial, or crisis-support service. Its response quality is not established for high-stakes decisions.

## Release links

- **Hugging Face:** [EmpathIQ LoRA adapter](https://huggingface.co/Aryangarg27/adaption_empathetic_guidance_pairs)
- **Kaggle:** [EmpathIQ model page](https://www.kaggle.com/models/aryangarg27/empathiq) (page link verified; downloadable variation files have not been independently inspected).

## Supplementary research

Read the [EmpathIQ research report](RESEARCH_REPORT.md) for the literature review, the project's preliminary findings, testable improvement hypotheses, eight linked references and the proposed follow-up evaluation.

## Repository contents

- `training_config.json`: documented SFT settings
- `results/autoscientist_metrics.json`: reported dashboard results and caveats
- `evaluation/`: proposed independent evaluation materials
- `MODEL_CARD.md`: model-card draft to accompany the weight release

## Acknowledgements

Adaption (Adaptive Data and AutoScientist), Qwen model developers, and the HackCulture adaptive intelligence challenge.

