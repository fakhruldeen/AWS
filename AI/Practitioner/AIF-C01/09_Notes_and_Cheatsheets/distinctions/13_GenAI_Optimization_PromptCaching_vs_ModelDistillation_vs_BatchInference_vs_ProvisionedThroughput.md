# ⚖️ Distinction 13: GenAI Cost & Latency Optimization — Prompt Caching vs. Model Distillation vs. Batch Inference vs. Provisioned Throughput

> **Blueprint Alignment:** Official Exam Guide `v1.2` (Oct 2026) — Tasks `2.3`, `3.1`, `3.3`  
> **Domains:** Domain 2 (`24%`) & Domain 3 (`28%`)

---

## 1. Side-by-Side Optimization Decision Matrix

| Technique | Modifies Weights? | Primary Benefit | Best Workload Pattern |
| :--- | :---: | :--- | :--- |
| **Prompt Caching** | No | Lower input token cost & lower time-to-first-token latency | Repeated **long static prompt prefixes** (system instructions, policy manuals, codebases) sent on every call |
| **Model Distillation** | Yes (creates compact Student model) | Near-teacher accuracy at **small-model latency & cost** | High-volume **narrow task** where a large Teacher FM is accurate but too slow/expensive |
| **Batch Inference** | No | Major per-token cost discount (`Offline`) | Millions of non-urgent prompts processed asynchronously from Amazon S3 |
| **Provisioned Throughput** | No (required for custom models) | **Guaranteed throughput** & predictable latency | Steady, high-volume production traffic OR hosting **custom fine-tuned / distilled models** |

---

## 2. Exam Scenario Decryption Rules
- *"Every API request includes the same 20,000-token regulatory handbook prefix plus a short user question."* → **Prompt Caching**.
- *"Our large FM gets 96% accuracy on ticket routing, but we need a smaller, faster, cheaper model with similar accuracy."* → **Model Distillation**.
- *"Summarize 500,000 support transcripts overnight at lowest possible cost."* → **Amazon Bedrock Batch Inference**.
- *"We fine-tuned a custom FM in Bedrock and need guaranteed throughput for 24/7 production traffic."* → **Provisioned Throughput**.
