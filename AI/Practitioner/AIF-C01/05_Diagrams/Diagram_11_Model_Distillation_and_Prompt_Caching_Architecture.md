# 📐 Diagram 11: Model Distillation & Prompt Caching Optimization Architecture (`v1.2`)

> **Exam Domains:** Domain 3 (`Task 3.1` & `Task 3.3` — 28%)  
> **Key Exam Concepts:** Teacher → Student Knowledge Distillation, Prompt Caching static prefix reuse, Latency & Token Cost Reduction.

---

## 1. Amazon Bedrock Model Distillation Workflow

```mermaid
flowchart LR
    S3["Amazon S3<br/>Representative Domain Prompts"] --> Teacher["Large Teacher FM<br/>(e.g., Amazon Nova Pro / Claude)"]
    Teacher -->|"Generates High-Accuracy<br/>Synthetic Responses"| Dataset["Curated Synthetic<br/>Training Dataset"]
    Dataset -->|"Supervised Fine-Tuning"| Student["Compact Student FM<br/>(e.g., Amazon Nova Micro / Lite)"]
    Student --> Prod["Production Endpoint<br/>(Provisioned Throughput)<br/>Low Latency + Low Cost"]
```

---

## 2. Amazon Bedrock Prompt Caching Flow

```mermaid
flowchart TD
    Req1["Request 1: 15,000-Token Static Policy Prefix + User Query A"] --> CacheCheck{"Prefix in<br/>Prompt Cache?"}
    CacheCheck -->|"Cache Miss (Write)"| Store["Compute & Cache KV Prefix<br/>(Cache Write)"] --> Out1["Generate Response A"]
    Req2["Request 2: Same 15,000-Token Prefix + User Query B"] --> CacheCheck2{"Prefix in<br/>Prompt Cache?"}
    CacheCheck2 -->|"Cache Hit (Read)"| Fast["Reuse Cached Prefix<br/>(Lower Input Cost + Lower TTFT)"] --> Out2["Generate Response B"]
```

---

## 🎯 Exam Takeaways
- Pick **Model Distillation** when you want a *smaller, faster, cheaper model* trained to mimic a large model's quality on a specific narrow task.
- Pick **Prompt Caching** when your app sends the *same long static system prompt or reference document* repeatedly across API calls.
