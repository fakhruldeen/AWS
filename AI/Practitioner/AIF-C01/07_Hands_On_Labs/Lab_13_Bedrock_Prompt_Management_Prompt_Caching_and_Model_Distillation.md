# 🧪 Lab 13: Amazon Bedrock Prompt Management, Prompt Caching & Model Distillation (Text-Based Guided Lab)

> **Exam Domain Alignment:** Domain 3 (`Task 3.1`, `Task 3.2`, `Task 3.3` — 28%)  
> **Official Exam Guide Baseline:** `v1.2` (October 29, 2026)  
> **Lab Format:** Text-Based Step-by-Step Walkthrough + AWS CLI Runbook  
> **Estimated Cost:** `< $0.10` for Prompt Management & Caching tests (Model Distillation job is optional/review-only to avoid training charges; always clean up resources after testing).

---

## 🎯 Lab Objectives
1. Create, version, and compare reusable prompt templates with **Amazon Bedrock Prompt Management**.
2. Observe how **Prompt Caching** reduces latency and input token cost for long static prefixes.
3. Inspect the **Amazon Bedrock Model Distillation** workflow (`Teacher FM` → `Student FM`) and understand when to choose Distillation vs. Prompt Caching vs. Fine-Tuning.

---

## 🧭 Step-by-Step Console Walkthrough (Text-Based)

### Part 1: Prompt Versioning with Amazon Bedrock Prompt Management
1. Open the **AWS Management Console** in your selected AWS Region and navigate to **Amazon Bedrock** → **Builder tools** → **Prompt management**.
2. Click **Create prompt**, name it `aif-c01-support-classifier`, and add a description (`Classifies customer tickets into Billing, Technical, or Account`).
3. In the **Prompt** editor, enter a structured template with a variable:
   ```text
   Classify the following customer ticket into exactly one category: [Billing, Technical, Account].
   Return valid JSON with keys "category" and "confidence".
   Ticket: {{ticket_text}}
   ```
4. Select an available model (e.g., `Amazon Nova Micro`), set `Temperature = 0.0`, and test with sample input in the right-hand preview pane.
5. Click **Save draft**, then click **Create version** (`Version 1`) to freeze an immutable snapshot for production use.
6. Modify the draft to add 2 Few-Shot examples, save, and create **`Version 2`** — compare `Version 1` vs. `Version 2` side-by-side without changing application code.

### Part 2: Understanding Prompt Caching Architecture
1. In a production Bedrock `Converse` API call, mark the static system instruction or large reference document block with a `cachePoint` checkpoint.
2. On the **first request** (`Cache Write`), Bedrock processes and caches the prefix state.
3. On **subsequent requests** within the cache TTL (`Cache Read`), Bedrock reuses the cached prefix — cutting both **input token billing** and **time-to-first-token (`TTFT`) latency**.

### Part 3: Inspecting Model Distillation Workflow
1. Navigate to **Amazon Bedrock** → **Foundation models** → **Custom models** → **Create Model Distillation job** (inspect parameters; do **not** launch a paid job unless needed).
2. Observe the three required inputs:
   - **Teacher Model:** Large, high-accuracy FM (e.g., `Amazon Nova Pro`).
   - **Student Model:** Smaller, faster FM (e.g., `Amazon Nova Micro` or `Nova Lite`).
   - **Training Data (Amazon S3):** JSONL file of representative production prompts (or prompt-response pairs).
3. After distillation completes, the compact Student model is deployed via **Provisioned Throughput** to serve high-volume production traffic at significantly lower latency and cost.

---

## 💻 AWS CLI Runbook

```bash
# 1. Create a reusable prompt in Amazon Bedrock Prompt Management
aws bedrock-agent create-prompt \
  --name "aif-c01-support-classifier" \
  --description "AIF-C01 Lab 13 ticket classification prompt" \
  --variants '[{
    "name": "v1-zero-shot",
    "templateType": "TEXT",
    "modelId": "amazon.nova-micro-v1:0",
    "inferenceConfiguration": {"text": {"temperature": 0.0, "maxTokens": 128}},
    "templateConfiguration": {
      "text": {
        "text": "Classify this ticket into Billing, Technical, or Account: {{ticket_text}}",
        "inputVariables": [{"name": "ticket_text"}]
      }
    }
  }]'

# 2. Create an immutable version of the prompt (replace <PROMPT_ID>)
aws bedrock-agent create-prompt-version \
  --prompt-identifier "<PROMPT_ID>" \
  --description "Production baseline v1"

# 3. List saved prompts for governance review
aws bedrock-agent list-prompts

# 4. Cleanup (delete lab prompt to keep workspace tidy)
aws bedrock-agent delete-prompt --prompt-identifier "<PROMPT_ID>"
```

---

## 🎯 Exam Practice: Scenarios & Traps

| Exam Scenario Clue | Correct AWS Feature | Common Exam Trap (Avoid!) |
| :--- | :--- | :--- |
| *"Manage, version, test, and roll back prompt templates across dev/staging/prod without editing app code"* | **Amazon Bedrock Prompt Management** | Do **not** pick `AWS CodeCommit` or `SageMaker Model Registry` for Bedrock prompt template versioning. |
| *"Every API call sends the same 20,000-token static handbook prefix + a short user query; reduce input token cost & latency"* | **Amazon Bedrock Prompt Caching** | Do **not** pick `Continued Pre-Training` or `Model Distillation` when the goal is reusing static prompt prefixes without training. |
| *"A large FM has great accuracy on narrow ticket classification, but is too slow and costly at 5M requests/month; create a smaller faster model"* | **Amazon Bedrock Model Distillation** | Do **not** pick `RAG` (RAG adds retrieval latency; Distillation compresses Teacher accuracy into a compact Student model). |
| *"Host a custom distilled or fine-tuned model in Amazon Bedrock"* | **Provisioned Throughput** | Custom models in Bedrock require **Provisioned Throughput**, not On-Demand token billing. |
