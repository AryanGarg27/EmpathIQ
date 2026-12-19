---
base_model: Qwen/Qwen3.6-35B-A3B
language:
- en
tags:
- lora
- sft
- emotional-intelligence
- empathetic-guidance
- adaption
---

# EmpathIQ — Emotionally Intelligent, Domain-Adaptive AI

## Model overview

EmpathIQ is an experimental adaptation of Qwen3.6-35B-A3B trained with Adaption AutoScientist using supervised instruction tuning and LoRA. It explores emotionally aware communication combined with actionable, domain-specific guidance and broad usefulness.

## Training data and method

The augmented English `empathetic_guidance_pairs` dataset contains 29,234 prompt/completion rows. The reported average prompt and response lengths are 226 and 623 words. Medical-related content represents 32%, other 11%, and data analysis/visualization 7%; the dashboard does not provide details for the remaining domain share in the supplied evidence.

Training used 5 epochs, LoRA rank 64, alpha 128, zero LoRA dropout, learning rate 1e-4, cosine scheduling, and target modules q_proj, k_proj, v_proj, o_proj. Training on inputs was disabled.

## Evaluation

AutoScientist's reported preference comparison on the dataset:

| Base | Adapted |
|---:|---:|
| 64% | 36% |

The adapted model did not outperform the base model in the supplied comparison. Sample count, judge and dataset-split details were not provided. Validation loss appears to settle near 0.77 (approximation from the dashboard). No independent benchmark result is claimed.

## Intended use

- Research into emotionally aware instruction tuning and domain adaptation
- Exploration of empathetic response framing and practical problem-solving
- Controlled experiments comparing adapted and base language models

## Out-of-scope use and limitations

Do not rely on this model for medical diagnoses, treatment decisions, professional legal or financial advice, or crisis intervention. It is not clinically validated. It can provide incorrect, biased or overly confident responses. English is the only reported training language. General reasoning retention and emotional-intelligence improvements require independent evaluation.

## Release and reproducibility

The [public Hugging Face model page](https://huggingface.co/Aryangarg27/adaption_empathetic_guidance_pairs) describes a LoRA adapter for Qwen3.6-35B-A3B, trained in BF16 mixed precision and saved as FP32 adapter tensors. The corresponding base model is required. The page currently labels its license as "other"; review the actual release terms and files before redistribution. Individual model files have not been independently verified. Do not assume the data is redistributable; verify provenance, permissions and privacy first.

This model card is based on the training configuration and dashboard supplied by the project owner, not a completed independent audit.
