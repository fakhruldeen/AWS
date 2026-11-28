# 🧪 Lab 14: Automated FM Evaluation with Amazon Bedrock Model Evaluation & LLM-as-a-Judge (Text-Based Guided Lab)

> **Exam Domain Alignment:** Domain 3 (`Task 3.4` — 28%) & Domain 4 (`Task 4.2` — 14%)  
> **Official Exam Guide Baseline:** `v1.2` (October 29, 2026)  
> **Lab Format:** Text-Based Step-by-Step Walkthrough + AWS CLI Runbook  
> **Estimated Cost:** `< $0.25` for a small 10-prompt automated evaluation job (clean up S3 output bucket artifacts after review).

---

## 🎯 Lab Objectives
1. Compare **Automatic Programmatic Evaluation** (`ROUGE`, `BLEU`, `BERTScore`), **Model-Based Evaluation (`LLM-as-a-Judge`)**, and **Human-in-the-Loop (`HITL`)** workflows in **Amazon Bedrock Model Evaluation**.
2. Prepare a JSONL evaluation prompt dataset in **Amazon S3**.
3. Configure and inspect an `LLM-as-a-Judge` evaluation job measuring **Correctness**, **Faithfulness**, **Helpfulness**, and **Harmfulness**.

---

## 🧭 Step-by-Step Console Walkthrough (Text-Based)

### Part 1: Prepare a Sample Evaluation Dataset in Amazon S3
1. Create a local file named `eval_prompts.jsonl` with 3 representative evaluation prompts:
   ```json
   {"prompt": "Summarize the difference between RAG and Fine-Tuning in two sentences.", "referenceResponse": "RAG retrieves up-to-date external facts at query time without changing model weights, whereas fine-tuning updates model weights using labeled examples to adapt style or task behavior."}
   {"prompt": "Which AWS service discovers PII stored inside Amazon S3 buckets?", "referenceResponse": "Amazon Macie uses machine learning and pattern matching to discover and classify PII in Amazon S3."}
   {"prompt": "When should you set Temperature close to 0.0?", "referenceResponse": "Set Temperature near 0.0 when you need deterministic, factual, and consistent responses such as code or legal extraction."}
   ```
2. Upload `eval_prompts.jsonl` to a private Amazon S3 bucket (`SSE-S3` or `SSE-KMS` encrypted) in your selected Region.

### Part 2: Configure an `LLM-as-a-Judge` Evaluation Job
1. Open **Amazon Bedrock** → **Assessment & deployment** → **Evaluations** → **Models**.
2. Click **Create** → choose **Automatic: Model as a judge (`LLM-as-a-Judge`)**.
3. Select the **Generator model** being tested (e.g., `Amazon Nova Micro`) and the stronger **Evaluator (Judge) model** (e.g., `Amazon Nova Pro` or `Anthropic Claude`).
4. Select built-in quality metrics:
   - **Correctness** (factual accuracy vs. reference)
   - **Completeness** & **Helpfulness**
   - **Faithfulness** (groundedness for RAG scenarios)
   - **Harmfulness / Stereotyping** (Responsible AI safety)
5. Point the **Input dataset** to `s3://<YOUR-BUCKET>/eval_prompts.jsonl` and select an S3 output prefix + least-privilege IAM execution role.
6. Review the generated report card showing per-prompt scores, aggregate rubric scores, and side-by-side model comparison.

---

## 💻 AWS CLI Runbook

```bash
# 1. Upload evaluation dataset to your S3 bucket
aws s3 cp eval_prompts.jsonl s3://<YOUR-EVAL-BUCKET>/datasets/eval_prompts.jsonl

# 2. List existing Bedrock model evaluation jobs
aws bedrock list-evaluation-jobs --max-results 10

# 3. Inspect a completed evaluation job's metrics and S3 output location
aws bedrock get-evaluation-job --job-identifier "<EVALUATION_JOB_ARN>"

# 4. Cleanup temporary S3 dataset when finished
aws s3 rm s3://<YOUR-EVAL-BUCKET>/datasets/eval_prompts.jsonl
```

---

## 🎯 Exam Practice: Scenarios & Traps

| Exam Scenario Clue | Correct Evaluation Approach / Metric | Common Exam Trap (Avoid!) |
| :--- | :--- | :--- |
| *"Evaluate open-ended customer-support responses for helpfulness and correctness at scale without hiring human raters for every test run"* | **`LLM-as-a-Judge`** (`Amazon Bedrock Model Evaluation`) | Do **not** pick `BLEU` or `Confusion Matrix` for open-ended qualitative grading. |
| *"Compare generated summaries against reference summaries using recall-oriented n-gram overlap"* | **`ROUGE`** | Do **not** pick `BLEU` (`BLEU` is precision-oriented for **translation**). |
| *"Measure semantic similarity when generated text paraphrases the reference answer using different words"* | **`BERTScore`** | `ROUGE` and `BLEU` rely on exact surface n-grams and penalize valid paraphrases. |
| *"Assess nuanced brand tone, legal compliance, and subjective end-user satisfaction before launch"* | **Human-in-the-Loop (`HITL`)** | Automated metrics alone cannot replace human judgment for subjective brand voice and high-stakes safety audits. |
| *"Prove an AI chatbot delivers measurable business value"* | **Task completion rate, User satisfaction, Cost per interaction** | Technical metrics like `Perplexity` do not measure business ROI or user adoption. |
