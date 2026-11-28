# 📐 Diagram 13: Foundation Model Evaluation Pipeline (`ROUGE`, `BLEU`, `BERTScore`, `LLM-as-a-Judge`, `HITL`)

> **Exam Domain:** Domain 3 (`Task 3.4` — 28%)  
> **Key Exam Concepts:** `Amazon Bedrock Model Evaluation`, Programmatic Metrics, `LLM-as-a-Judge`, `Human-in-the-Loop`, Business Alignment Metrics.

---

## End-to-End FM & GenAI Application Evaluation Decision Flow

```mermaid
flowchart TD
    Eval["Evaluate FM / RAG / Agent Output<br/>(Amazon Bedrock Model Evaluation)"] --> Mode{"Evaluation Approach"}
    Mode -->|"Automated Programmatic<br/>(Fast, Low Cost)"| Prog["Programmatic Metrics"]
    Mode -->|"Automated Model-Based<br/>(Open-Ended Quality at Scale)"| Judge["LLM-as-a-Judge<br/>(Correctness, Faithfulness, Helpfulness)"]
    Mode -->|"Human-in-the-Loop (HITL)<br/>(Gold Standard for Nuance & Tone)"| Human["Private / Managed Human Workforce<br/>(Custom Rubric Scoring)"]

    Prog --> Summarization["Text Summarization<br/>ROUGE (Recall-Oriented)"]
    Prog --> Translation["Machine Translation<br/>BLEU (Precision-Oriented)"]
    Prog --> Semantic["Paraphrase / Meaning<br/>BERTScore (Contextual Embeddings)"]
    Prog --> Fluency["Next-Token Confidence<br/>Perplexity (Lower = Better)"]

    Judge --> Biz["Business Objective Alignment<br/>Task Completion Rate • User Satisfaction • Cost per Interaction"]
    Human --> Biz
    Prog --> Biz
```

---

## 🎯 Exam Takeaways
- **ROUGE** = Summarization • **BLEU** = Translation • **BERTScore** = Semantic similarity • **Perplexity** = Lower is better • **LLM-as-a-Judge** = Scalable open-ended grading • **HITL** = Nuance, tone, and safety audits.
