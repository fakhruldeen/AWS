# ⚡ `AIF-C01` — 15-Minute Exam-Day Ultra Cram Sheet (`v1.2`)

> **Exam Specs:** `65 Qs` (`50` scored + `15` unscored) • `90 mins` (`120 mins` w/ `ESL +30`) • **Pass:** `700 / 1000`  
> **4 Question Types:** Multiple Choice • Multiple Response (no partial credit) • **Ordering** (3–5 steps) • **Matching** (3–7 pairs)

---

## 1. Instant Clue → Service / Concept Lookup (Read Right Before the Exam!)

| If the Question Says... | Pick Immediately |
| :--- | :--- |
| Deterministic 100% exact rule / tax formula | **Rule-Based Software / `RPA`** (NOT ML!) |
| Extract **forms (key-value pairs) & tables** from scanned PDFs | **Amazon Textract** |
| Detect objects, faces, celebrities, unsafe images/video | **Amazon Rekognition** |
| Sentiment, entities, key phrases, language, PII in raw text | **Amazon Comprehend** |
| Audio → Text (`STT`) / Text → Audio (`TTS`) | **Amazon Transcribe** / **Amazon Polly** |
| Real-time individualized product/content recommendations | **Amazon Personalize** |
| No-code visual predictive ML for business analysts | **Amazon SageMaker Canvas** |
| Intermittent traffic, scales to zero, ≤ 4 MB payload | **SageMaker Serverless Inference** |
| Huge payload (≤ 1 GB), up to 1-hour processing, queue-backed | **SageMaker Asynchronous Inference** |
| Offline bulk scoring of millions of S3 records | **SageMaker Batch Transform** |
| 99% train accuracy, 62% test accuracy | **Overfitting** (High Variance → regularize / more data) |
| Live production accuracy degrades over months | **Data / Concept Drift** → **SageMaker Model Monitor** |
| Don't miss sick patients / fraud (minimize `FN`) | **Recall** |
| Don't falsely block VIP emails (minimize `FP`) | **Precision** |
| Heavily imbalanced dataset (99.5% vs 0.5%) | **F1 Score** (NOT Accuracy!) |
| Fresh proprietary enterprise docs + source citations, no retraining | **RAG** (`Amazon Bedrock Knowledge Bases`) |
| Vector store for GraphRAG / multi-hop entity links | **Amazon Neptune** |
| Vector store for existing PostgreSQL relational data | **Amazon Aurora / RDS PostgreSQL (`pgvector`)** |
| Default serverless vector DB for Bedrock Knowledge Bases | **Amazon OpenSearch Serverless** |
| Repeated 15,000-token static handbook prefix on every API call | **Prompt Caching** |
| Large accurate Teacher FM → smaller, faster, cheaper Student model | **Model Distillation** |
| Version, test, compare, and roll back prompt templates | **Amazon Bedrock Prompt Management** |
| Teach specific tone/style/JSON format with **labeled** pairs | **Instruction Fine-Tuning / PEFT (`LoRA`)** |
| Massive **unlabeled** domain corpus (medical/legal vocabulary) | **Continued Pre-Training** |
| Custom fine-tuned model in Bedrock / guaranteed high throughput | **Provisioned Throughput** |
| Open-source AWS Python SDK for multi-agent apps + `MCP` | **Strands Agents** |
| Serverless production agent runtime, memory, `Identity`, `Policy`, `Gateway` | **Amazon Bedrock AgentCore** |
| AWS spec-driven agentic AI IDE | **Kiro** |
| Unified AI-powered BI, natural-language analytics & workflows | **Amazon Quick** |
| Agentic modernization of legacy `.NET`, `Java`, `VMware`, `Mainframe` | **AWS Transform** |
| Manage entire runtime context window (rules + RAG + memory + tools) | **Context Engineering** |
| Open standard connecting AI agents to external tools & APIs | **Model Context Protocol (`MCP`)** |
| Summarization metric / Translation metric / Semantic paraphrase metric | **`ROUGE`** / **`BLEU`** / **`BERTScore`** |
| Scalable automated scoring of open-ended LLM quality | **`LLM-as-a-Judge`** (`Bedrock Model Evaluation`) |
| Block Denied Topics, redact PII, check Contextual Grounding at **runtime** | **Amazon Bedrock Guardrails** |
| Detect pre/post-training **bias** + **`SHAP`** feature attribution | **Amazon SageMaker Clarify** |
| Standardized model governance/intended-use/risk documentation | **Amazon SageMaker Model Cards** |
| Discover & classify PII in **S3 buckets** before training/RAG | **Amazon Macie** |
| Keep Bedrock/SageMaker traffic off the public internet | **AWS PrivateLink (Interface VPC Endpoint)** |
| Download AWS `SOC 2`, `ISO`, `PCI`, `HIPAA BAA` compliance reports | **AWS Artifact** |
| Audit who called which AWS API / track continuous resource compliance | **AWS CloudTrail** / **AWS Config** |
| Scan `EC2`, `ECR` containers, `Lambda` for software CVEs | **Amazon Inspector** |

---

## 2. Quick Formulas & Scopes Strip
- **Precision** $= \frac{TP}{TP+FP}$ • **Recall** $= \frac{TP}{TP+FN}$ • **F1** $= 2 \cdot \frac{P \cdot R}{P + R}$ • **Perplexity:** *Lower is better* • **Temperature:** `0.0` = factual/deterministic, `1.0` = creative.
- **GenAI Security Scoping Matrix:** `Scope 1` Consumer public apps (AUP) → `Scope 2` Enterprise SaaS (`Quick`, `Kiro`) → `Scope 3` Pre-trained API (`Bedrock` + RAG) → `Scope 4` Fine-tuned FMs → `Scope 5` Self-trained from scratch.
- **Bedrock Data Privacy Pledge:** Customer prompts & completions are **NEVER** used to train base FMs or shared with model providers.
