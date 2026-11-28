# 📝 AWS Certified AI Practitioner (`AIF-C01`) — Full-Length Timed Mock Exam #3 (High-Consensus Trap & Distractor Edition)

> **Format:** `65 Questions` (Domain-Weighted: `D1: 13`, `D2: 16`, `D3: 18`, `D4: 9`, `D5: 9`)  
> **Time Limit:** `90 Minutes` (`120 Minutes` with `ESL +30`)  
> **Focus:** Subtle exam distractors, multi-response traps, Ordering, and Matching aligned to **Official Exam Guide v1.2 (October 29, 2026)**.

---

## Domain 1: Fundamentals of AI and ML (Questions 1–13 | 20%)

### Q1
A fraud classifier is evaluated on a dataset where 99.6% of transactions are legitimate and 0.4% are fraudulent. A baseline model predicts "legitimate" for every transaction and scores 99.6% accuracy. Which metric better reflects real fraud-catching performance?
- A) Accuracy
- B) F1 Score (and Recall)
- C) R-squared (R²)
- D) BLEU
<details><summary><b>Answer & Rationale</b></summary><b>B.</b> Accuracy is misleading on heavily imbalanced classes; F1 Score balances Precision and Recall, and Recall directly tracks missed fraud (FN).</details>

### Q2
A retail chain wants to forecast exact numeric daily electricity consumption (in kWh) for 400 stores using 3 years of historical weather and foot-traffic data. Which ML task applies?
- A) Unsupervised clustering
- B) Supervised regression
- C) Multi-class classification
- D) Reinforcement learning
<details><summary><b>Answer & Rationale</b></summary><b>B.</b> Predicting a continuous numerical quantity from labeled historical data is Supervised Regression.</details>

### Q3
A medical imaging startup needs to detect tumors in X-ray scans with minimal False Negatives. Which neural network family and primary evaluation metric fit best?
- A) CNN and Recall
- B) Linear regression and Precision
- C) k-means and MAE
- D) Diffusion model and BLEU
<details><summary><b>Answer & Rationale</b></summary><b>A.</b> Convolutional Neural Networks (CNNs) excel at medical image classification, and Recall minimizes missed positive cases (False Negatives).</details>

### Q4
A SaaS company deployed an ML churn model 8 months ago with 91% F1 score. Recently, live accuracy dropped to 72% after the company launched a new enterprise pricing tier. What is happening and which AWS service detects it?
- A) Underfitting — Amazon Textract
- B) Data / Concept Drift — Amazon SageMaker Model Monitor
- C) Prompt injection — Amazon Bedrock Guardrails
- D) Tokenization error — Amazon Comprehend
<details><summary><b>Answer & Rationale</b></summary><b>B.</b> Post-deployment accuracy degradation due to changing live patterns is Data/Concept Drift, detected automatically by SageMaker Model Monitor.</details>

### Q5
An insurance company wants to scan 50,000 paper claim forms and extract structured policy numbers, dates, and line-item tables into JSON. Which AWS service is purpose-built for this?
- A) Amazon Rekognition
- B) Amazon Textract
- C) Amazon Comprehend
- D) Amazon Polly
<details><summary><b>Answer & Rationale</b></summary><b>B.</b> Amazon Textract extracts printed/handwritten text, key-value form pairs, and structured tables from scanned documents.</details>

### Q6
An internal HR ML model receives sporadic requests (10–20 calls/hour during business hours, zero calls overnight) with payloads under 2 MB and tolerates brief cold starts. Which SageMaker inference option minimizes cost?
- A) Real-Time Inference with multi-instance auto scaling
- B) Serverless Inference
- C) Batch Transform
- D) Provisioned Throughput
<details><summary><b>Answer & Rationale</b></summary><b>B.</b> SageMaker Serverless Inference scales to zero during idle periods and supports payloads up to 4 MB.</details>

### Q7
Which statement accurately distinguishes **Parameters** from **Hyperparameters** during ML training?
- A) Parameters are set manually before training; hyperparameters are learned via backpropagation
- B) Parameters (weights/biases) are learned automatically from training data; hyperparameters (learning rate, epochs, batch size) are configured before training
- C) Both are randomly fixed and never tuned
- D) Hyperparameters are only used in SQL databases
<details><summary><b>Answer & Rationale</b></summary><b>B.</b> Model weights/biases are learned parameters; learning rate, batch size, and epochs are pre-configured hyperparameters.</details>

### Q8
A media platform wants to automatically flag violent scenes in user-uploaded videos and moderate inappropriate profile photos. Which AWS service should they use?
- A) Amazon Rekognition
- B) Amazon Transcribe
- C) Amazon Translate
- D) Amazon Personalize
<details><summary><b>Answer & Rationale</b></summary><b>A.</b> Amazon Rekognition provides managed computer vision and content moderation for images and videos.</details>

### Q9
A payroll department needs a system to apply fixed statutory withholding brackets with 100% deterministic accuracy and zero prediction error. What should they build?
- A) A fine-tuned Foundation Model
- B) A traditional deterministic rule-based program
- C) An unsupervised clustering pipeline
- D) A reinforcement learning agent
<details><summary><b>Answer & Rationale</b></summary><b>B.</b> Deterministic rules requiring 100% exact outcomes should NOT use probabilistic AI/ML.</details>

### Q10
Which two SageMaker capabilities help data scientists (1) visually clean and engineer features without Spark code and (2) orchestrate repeatable CI/CD ML workflows? (Choose TWO.)
- A) Amazon SageMaker Data Wrangler
- B) Amazon SageMaker Pipelines
- C) Amazon Polly
- D) AWS Artifact
- E) Amazon CloudFront
<details><summary><b>Answer & Rationale</b></summary><b>A, B.</b> Data Wrangler handles visual data prep/feature engineering; SageMaker Pipelines automates repeatable MLOps workflows.</details>

### Q11
A bank's loan-approval model must provide exact, regulator-auditable feature weights on structured tabular credit data with minimal compute cost. Why choose traditional ML (e.g., logistic regression / decision tree) over an LLM?
- A) LLMs cannot run on AWS
- B) Traditional ML provides higher native interpretability, lower cost, and superior efficiency on structured tabular data
- C) Traditional ML never requires labeled data
- D) LLMs only support audio inputs
<details><summary><b>Answer & Rationale</b></summary><b>B.</b> Task 1.2 explicitly tests choosing traditional ML over FMs for tabular data, regulatory explainability, and operational cost.</details>

### Q12
A streaming video service wants real-time individualized movie recommendations based on each viewer's click and watch history without building collaborative filtering algorithms from scratch. Which service fits best?
- A) Amazon Comprehend
- B) Amazon Personalize
- C) Amazon Lex
- D) Amazon Textract
<details><summary><b>Answer & Rationale</b></summary><b>B.</b> Amazon Personalize delivers real-time personalized recommendations using Amazon.com's ML technology.</details>

### Q13 (Matching)
Match: `1. MAE` • `2. RMSE` • `3. Precision` • `4. Recall` to `A. Minimizes False Positives` • `B. Minimizes False Negatives` • `C. Linear regression error robust to outliers` • `D. Penalizes large regression errors heavily`.
- A) 1-C, 2-D, 3-A, 4-B
- B) 1-D, 2-C, 3-B, 4-A
- C) 1-A, 2-B, 3-C, 4-D
- D) 1-C, 2-A, 3-D, 4-B
<details><summary><b>Answer & Rationale</b></summary><b>A.</b> MAE = robust linear error (`C`); RMSE = heavily penalizes large errors (`D`); Precision = minimizes FP (`A`); Recall = minimizes FN (`B`).</details>

---

## Domain 2: Fundamentals of Generative AI (Questions 14–29 | 24%)

### Q14
Why did the **Transformer** architecture supersede RNNs for large-scale language modeling?
- A) Transformers use self-attention to process all tokens in parallel and capture long-range contextual relationships efficiently
- B) Transformers eliminate the need for GPUs
- C) Transformers only accept numeric tabular CSVs
- D) Transformers never hallucinate
<details><summary><b>Answer & Rationale</b></summary><b>A.</b> Parallel self-attention enables scaling to massive corpora and capturing long-range dependencies across sequences.</details>

### Q15
An AI engineering lead notices that stuffing 50 loosely relevant retrieved documents into an LLM prompt degrades answer accuracy and spikes latency. Which practice focuses on curating, structuring, and managing the entire runtime context window (system rules, RAG chunks, memory, tool outputs)?
- A) Context engineering
- B) Hyperparameter grid search
- C) Data sharding
- D) DNS failover
<details><summary><b>Answer & Rationale</b></summary><b>A.</b> Context engineering (Task 2.1 v1.2) optimizes everything inside the runtime context window within token budgets.</details>

### Q16
Why do organizations adopt the **Model Context Protocol (`MCP`)** when building agentic AI systems?
- A) To encrypt S3 buckets with hardware HSMs
- B) To standardize how AI agents discover and connect to external tools, enterprise APIs, and data sources without custom point-to-point glue code
- C) To replace HTTPS in VPCs
- D) To compute ROUGE scores
<details><summary><b>Answer & Rationale</b></summary><b>B.</b> MCP is the open standard connecting agents/models to external tools and data systems.</details>

### Q17
A team wants to build a multi-agent Python application locally using an open-source AWS model-driven SDK with native MCP tool support, then deploy it to a serverless enterprise production runtime with managed memory and observability. Which pair of AWS offerings matches?
- A) Strands Agents + Amazon Bedrock AgentCore
- B) Amazon Rekognition + Amazon Polly
- C) AWS Glue + Amazon Redshift
- D) AWS Budgets + AWS Artifact
<details><summary><b>Answer & Rationale</b></summary><b>A.</b> Build with Strands Agents (open-source SDK), deploy and operate at scale on Amazon Bedrock AgentCore.</details>

### Q18
Which AWS developer tool provides an agentic AI IDE centered on **spec-driven development** (requirements → design specs → modular task execution → verification)?
- A) Kiro
- B) Amazon Lex
- C) Amazon Macie
- D) AWS Data Exchange
<details><summary><b>Answer & Rationale</b></summary><b>A.</b> Kiro is AWS's spec-driven agentic AI IDE (Task 1.3 & 2.3 v1.2).</details>

### Q19
A financial enterprise wants to accelerate modernization of 2,000 legacy Java and mainframe applications using specialized AWS agentic AI automation. Which in-scope AWS service should they choose?
- A) AWS Transform
- B) Amazon Translate
- C) Amazon Transcribe
- D) Amazon Neptune
<details><summary><b>Answer & Rationale</b></summary><b>A.</b> AWS Transform automates enterprise modernization of legacy `.NET`, `Java`, `VMware`, and `Mainframe` workloads.</details>

### Q20
Non-technical marketing and finance leaders want a unified AWS workspace to query corporate dashboards and enterprise documents in natural language and automate business workflows without writing code. Which service fits best?
- A) Amazon Quick
- B) Amazon SageMaker JumpStart
- C) Amazon EKS
- D) AWS PrivateLink
<details><summary><b>Answer & Rationale</b></summary><b>A.</b> Amazon Quick provides unified AI-powered BI, natural-language analytics, and enterprise workflow automation.</details>

### Q21
A startup needs to summarize 2 million archived customer support emails overnight at the lowest possible per-token cost in Amazon Bedrock, with no real-time latency requirement. Which Bedrock option should they use?
- A) On-Demand real-time API calls
- B) Amazon Bedrock Batch Inference
- C) Provisioned Throughput with 6-month commitment
- D) Dedicated EC2 p5 cluster
<details><summary><b>Answer & Rationale</b></summary><b>B.</b> Bedrock Batch Inference processes huge offline S3 prompt datasets asynchronously at a substantial discount.</details>

### Q22
When is **Amazon Bedrock Provisioned Throughput** mandatory?
- A) For every single Zero-Shot API call
- B) When hosting custom fine-tuned or distilled models in Bedrock, or when predictable guaranteed high throughput is required
- C) Only when using Amazon S3 Glacier
- D) Only for image moderation
<details><summary><b>Answer & Rationale</b></summary><b>B.</b> Custom models in Bedrock and guaranteed high-throughput workloads require Provisioned Throughput (Model Units).</details>

### Q23
What happens when a prompt plus retrieved RAG chunks exceeds a Foundation Model's **context window**?
- A) The model automatically expands its context window infinitely at zero cost
- B) Requests fail with a token-limit error or earliest context is truncated, causing loss of critical instructions/facts
- C) The model switches to SQL mode
- D) AWS KMS encrypts the overflow tokens
<details><summary><b>Answer & Rationale</b></summary><b>B.</b> Context window is a hard token limit covering input + output; exceeding it causes truncation or errors.</details>

### Q24
Which generative architecture uses two competing neural networks (a Generator and a Discriminator) to synthesize realistic images or tabular data?
- A) Generative Adversarial Network (GAN)
- B) k-means clustering
- C) Decision tree
- D) Logistic regression
<details><summary><b>Answer & Rationale</b></summary><b>A.</b> GANs train a Generator against a Discriminator to produce realistic synthetic outputs.</details>

### Q25
A media studio wants a single AWS-native model family in Amazon Bedrock that includes ultra-fast text generation, multimodal video/image understanding, and image/video creation. Which family fits?
- A) Amazon Nova
- B) Amazon Comprehend
- C) Amazon Polly
- D) Amazon Lex
<details><summary><b>Answer & Rationale</b></summary><b>A.</b> Amazon Nova spans Nova Micro (text), Nova Lite/Pro (multimodal), Nova Canvas (image), and Nova Reel (video).</details>

### Q26
Which two factors represent **business value metrics** for evaluating a deployed Generative AI application? (Choose TWO.)
- A) Average Revenue Per User (ARPU) and Conversion Rate
- B) Operational efficiency and Customer Lifetime Value (CLV)
- C) Attention head dimensionality
- D) Backpropagation gradient norm
- E) GPU memory bandwidth
<details><summary><b>Answer & Rationale</b></summary><b>A, B.</b> Task 2.2 lists ROI, efficiency, conversion rate, ARPU, accuracy, and CLV as GenAI business value metrics.</details>

### Q27
Why might an enterprise choose **Amazon SageMaker JumpStart** instead of **Amazon Bedrock** for an open-weight LLM?
- A) They want zero server management
- B) They need full control over dedicated compute instances, custom VPC container networking, and direct weight hosting
- C) They want to download HIPAA BAA agreements
- D) Bedrock does not support Foundation Models
<details><summary><b>Answer & Rationale</b></summary><b>B.</b> SageMaker JumpStart provides dedicated-infrastructure hosting and full control over open-weight FMs.</details>

### Q28
What is **chunking** in a Generative AI data ingestion pipeline?
- A) Compressing model weights to 4-bit integers
- B) Splitting large source documents into smaller overlapping passages suitable for embedding and vector retrieval
- C) Deleting duplicate IAM roles
- D) Splitting EC2 instances across Regions
<details><summary><b>Answer & Rationale</b></summary><b>B.</b> Chunking breaks large documents into semantically coherent segments for embedding and RAG retrieval.</details>

### Q29 (Ordering)
Place the 5 phases of the **Foundation Model Lifecycle** in order: `[1]` Deployment & Feedback, `[2]` Data Selection, `[3]` Fine-Tuning & Alignment, `[4]` Evaluation, `[5]` Pre-Training.
- A) 2 → 5 → 3 → 4 → 1
- B) 5 → 2 → 3 → 4 → 1
- C) 2 → 3 → 5 → 4 → 1
- D) 2 → 5 → 4 → 3 → 1
<details><summary><b>Answer & Rationale</b></summary><b>A.</b> Data Selection (`2`) → Pre-Training (`5`) → Fine-Tuning (`3`) → Evaluation (`4`) → Deployment & Feedback (`1`).</details>

---

## Domain 3: Applications of Foundation Models (Questions 30–47 | 28%)

### Q30
A customer-support application sends the same 18,000-token troubleshooting manual and system instructions on every Bedrock API call, varying only the user's 40-token question. Which Bedrock feature reduces input token costs and latency without training a new model?
- A) Prompt caching
- B) Model distillation
- C) Continued pre-training
- D) Increasing Top-K
<details><summary><b>Answer & Rationale</b></summary><b>A.</b> Prompt caching reuses repeated static prefixes across calls to cut input token costs and time-to-first-token latency.</details>

### Q31
A fintech company uses a large, high-accuracy Teacher FM for transaction categorization, but production volume makes it too slow and costly. They want a smaller, faster, cheaper model preserving near-teacher accuracy for this narrow task. What should they use?
- A) Model distillation
- B) Zero-shot prompting
- C) Prompt caching
- D) Negative prompting
<details><summary><b>Answer & Rationale</b></summary><b>A.</b> Model distillation transfers a large Teacher model's task-specific quality into a compact, fast, low-cost Student model.</details>

### Q32
A retail company's return policy changes weekly. Its AI assistant must answer customer questions accurately with exact policy citations without retraining model weights. Which architecture is best?
- A) Continued pre-training every week
- B) Retrieval-Augmented Generation (RAG) with Amazon Bedrock Knowledge Bases
- C) Increasing Temperature to 0.95
- D) Pre-training from scratch
<details><summary><b>Answer & Rationale</b></summary><b>B.</b> RAG grounds answers in up-to-date documents with citations and zero weight retraining.</details>

### Q33
An engineering team already stores operational data in **Amazon Aurora PostgreSQL** and wants to add semantic vector search for a RAG app without introducing a separate vector database engine. Which feature enables this?
- A) The `pgvector` extension on Amazon Aurora PostgreSQL
- B) Amazon S3 Glacier Deep Archive
- C) AWS CloudTrail
- D) Amazon Polly
<details><summary><b>Answer & Rationale</b></summary><b>A.</b> Aurora PostgreSQL and RDS for PostgreSQL support `pgvector` for storing and querying vector embeddings.</details>

### Q34
A compliance RAG system must traverse complex multi-hop relationships across subsidiaries, contracts, and beneficial owners alongside vector similarity. Which AWS database is purpose-built for this GraphRAG pattern?
- A) Amazon Neptune
- B) Amazon ElastiCache
- C) Amazon S3
- D) AWS Data Exchange
<details><summary><b>Answer & Rationale</b></summary><b>A.</b> Amazon Neptune supports graph traversal and GraphRAG.</details>

### Q35
A code-generation assistant occasionally invents non-existent API methods and varies its SQL syntax between runs. Which parameter adjustment makes output more deterministic and factual?
- A) Lower Temperature toward `0.0` (and narrow Top-P)
- B) Raise Temperature to `1.2`
- C) Remove all system instructions
- D) Disable Stop Sequences
<details><summary><b>Answer & Rationale</b></summary><b>A.</b> Lower Temperature concentrates sampling on the highest-probability tokens, maximizing factual consistency.</details>

### Q36
A developer wants an FM to solve multi-step financial word problems accurately. Which prompt engineering technique should they apply?
- A) Chain-of-Thought (`CoT`) prompting ("Think step by step and show intermediate calculations")
- B) Negative prompting only
- C) Setting Max Tokens to 5
- D) Removing all context
<details><summary><b>Answer & Rationale</b></summary><b>A.</b> Chain-of-Thought elicits step-by-step reasoning, significantly improving multi-step math and logic accuracy.</details>

### Q37
An image-generation team wants to ensure generated product photos never contain watermarks, blurry backgrounds, or distorted text. Which prompt construct should they use?
- A) Negative prompts
- B) Perplexity
- C) RLHF
- D) Batch transform
<details><summary><b>Answer & Rationale</b></summary><b>A.</b> Negative prompts explicitly specify unwanted visual or textual attributes to exclude.</details>

### Q38
A product team needs centralized versioning, testing, comparison, and rollback of prompt templates across dev, staging, and prod in Amazon Bedrock without redeploying application code. Which feature meets this requirement?
- A) Amazon Bedrock Prompt Management
- B) Amazon SageMaker Ground Truth
- C) AWS Config
- D) Amazon Macie
<details><summary><b>Answer & Rationale</b></summary><b>A.</b> Amazon Bedrock Prompt Management provides centralized prompt versioning, templating, and environment deployment.</details>

### Q39
A healthcare network has 50 million pages of **unlabeled** clinical journals and wants a base FM to absorb deep medical terminology before any task-specific instruction tuning. Which customization technique applies?
- A) Continued pre-training
- B) Zero-shot prompting
- C) Prompt caching
- D) Negative prompting
<details><summary><b>Answer & Rationale</b></summary><b>A.</b> Continued pre-training adapts an FM using massive **unlabeled** domain corpora.</details>

### Q40
A company wants a base FM to consistently respond in its unique brand voice and strict 4-field JSON format using 2,000 **labeled** prompt-completion examples. Which technique fits best?
- A) Instruction fine-tuning (or PEFT / LoRA)
- B) Unsupervised k-means clustering
- C) Continued pre-training
- D) Pre-training from scratch
<details><summary><b>Answer & Rationale</b></summary><b>A.</b> Instruction fine-tuning / PEFT uses labeled prompt-completion pairs to adapt style, tone, and structured formatting.</details>

### Q41
Which technique trains a reward model from human preference rankings to make FM outputs more helpful, honest, and harmless?
- A) Reinforcement Learning from Human Feedback (RLHF)
- B) Principal Component Analysis (PCA)
- C) k-NN vector indexing
- D) Token chunking
<details><summary><b>Answer & Rationale</b></summary><b>A.</b> RLHF aligns FM behavior with human preferences for helpfulness and safety.</details>

### Q42
An NLP team wants to automatically evaluate **machine translation** quality against human reference translations using precision-oriented n-gram overlap. Which metric should they select?
- A) BLEU
- B) ROUGE
- C) RMSE
- D) Recall
<details><summary><b>Answer & Rationale</b></summary><b>A.</b> BLEU is the precision-oriented standard metric for machine translation.</details>

### Q43
An editorial team evaluates an FM that generates executive **summaries** of 30-page reports and wants a recall-oriented n-gram overlap metric. Which metric applies?
- A) ROUGE
- B) BLEU
- C) MAE
- D) F1 Score
<details><summary><b>Answer & Rationale</b></summary><b>A.</b> ROUGE (Recall-Oriented Understudy for Gisting Evaluation) is the standard metric for text summarization.</details>

### Q44
Two candidate summaries express identical meaning using completely different synonyms and phrasing. Why does **BERTScore** evaluate them more fairly than `ROUGE-1`?
- A) BERTScore uses contextual transformer embeddings to measure semantic similarity rather than exact surface word overlap
- B) BERTScore only counts character length
- C) BERTScore measures GPU latency
- D) BERTScore requires human reviewers for every sentence
<details><summary><b>Answer & Rationale</b></summary><b>A.</b> BERTScore compares contextual embeddings, capturing semantic equivalence across paraphrases.</details>

### Q45
A company wants to score 10,000 open-ended chatbot answers for correctness, faithfulness, and helpfulness automatically in `Amazon Bedrock Model Evaluation` without hiring human raters for every CI run. Which method fits best?
- A) LLM-as-a-judge
- B) Confusion matrix
- C) BLEU-1
- D) AWS Trusted Advisor
<details><summary><b>Answer & Rationale</b></summary><b>A.</b> LLM-as-a-judge uses a strong evaluator FM to grade open-ended quality criteria at scale.</details>

### Q46
Which metric indicates better language-model next-token prediction when its numerical value is **lower**?
- A) Perplexity
- B) ROC-AUC
- C) F1 Score
- D) R²
<details><summary><b>Answer & Rationale</b></summary><b>A.</b> Lower Perplexity indicates higher model confidence/accuracy in predicting text sequences.</details>

### Q47 (Ordering)
Order the 4 steps of **Amazon Bedrock Model Distillation**: `[1]` Deploy compact Student model, `[2]` Supply domain prompts in S3, `[3]` Fine-tune Student model on Teacher outputs, `[4]` Generate high-accuracy responses with large Teacher FM.
- A) 2 → 4 → 3 → 1
- B) 4 → 2 → 3 → 1
- C) 2 → 3 → 4 → 1
- D) 1 → 2 → 4 → 3
<details><summary><b>Answer & Rationale</b></summary><b>A.</b> Domain prompts (`2`) → Teacher generation (`4`) → Student fine-tuning (`3`) → Student deployment (`1`).</details>

---

## Domain 4: Guidelines for Responsible AI (Questions 48–56 | 14%)

### Q48
A retail bank deploys a Bedrock chatbot and must block investment advice, mask customer SSNs/emails in real time, and block answers not grounded in retrieved RAG sources. Which single AWS capability provides all three runtime controls?
- A) Amazon Bedrock Guardrails
- B) Amazon SageMaker Clarify
- C) AWS CloudTrail
- D) Amazon Inspector
<details><summary><b>Answer & Rationale</b></summary><b>A.</b> Bedrock Guardrails enforces Denied Topics, PII redaction, and Contextual Grounding checks at runtime.</details>

### Q49
A recruiting team wants to check whether its tabular hiring dataset suffers from `Class Imbalance`, whether the trained model exhibits `Disparate Impact` across demographic groups, and which features drove each score (`SHAP`). Which AWS service should they use?
- A) Amazon SageMaker Clarify
- B) Amazon Bedrock Guardrails
- C) Amazon Comprehend
- D) AWS Artifact
<details><summary><b>Answer & Rationale</b></summary><b>A.</b> SageMaker Clarify performs pre/post-training bias detection and SHAP feature attribution explainability.</details>

### Q50
An AI governance board mandates standardized records for every deployed model documenting intended use, risk rating, training dataset details, evaluation results, and known limitations. Which AWS feature satisfies this?
- A) Amazon SageMaker Model Cards
- B) Amazon Polly
- C) AWS Budgets
- D) Amazon OpenSearch Service
<details><summary><b>Answer & Rationale</b></summary><b>A.</b> SageMaker Model Cards centralize transparent model governance documentation.</details>

### Q51
A green-energy enterprise wants to reduce the carbon footprint and compute energy of its GenAI workloads while maintaining accuracy. Which two actions best align with sustainable model selection? (Choose TWO.)
- A) Select right-sized or distilled smaller models (`Amazon Nova Micro` / `Model Distillation`) when sufficient
- B) Enable `Prompt Caching` and avoid unnecessary full model retraining
- C) Always run the largest available multimodal FM for simple yes/no classification
- D) Retrain a base FM from scratch every week
- E) Disable auto-scaling and over-provision GPUs 24/7
<details><summary><b>Answer & Rationale</b></summary><b>A, B.</b> Right-sized/distilled models and prompt caching/avoiding unnecessary retraining directly reduce energy and carbon impact.</details>

### Q52
Why can a model with 92% overall accuracy still violate Responsible AI **Fairness** standards?
- A) Aggregate accuracy can mask severe error disparities against an underrepresented demographic subgroup
- B) 92% accuracy is always caused by underfitting
- C) Fairness only applies to image models
- D) Overall accuracy automatically guarantees zero bias
<details><summary><b>Answer & Rationale</b></summary><b>A.</b> Subgroup analysis and human audits are required to uncover demographic disparities hidden by aggregate metrics.</details>

### Q53
Which two practices exemplify **human-centered design for explainable AI**? (Choose TWO.)
- A) Clearly communicating AI decision rationale, confidence, and source citations to end users
- B) Providing accessible user-feedback mechanisms to report errors or escalate decisions to humans
- C) Hiding all model limitations to increase user trust
- D) Removing human oversight from high-stakes medical or legal workflows
- E) Publishing raw private customer training logs publicly
<details><summary><b>Answer & Rationale</b></summary><b>A, B.</b> Task 4.2 v1.2 emphasizes AI decision transparency and user-feedback mechanisms.</details>

### Q54
A publisher uses a GenAI image model trained on uncurated web scrapes for commercial ad campaigns. What major legal risk must legal counsel evaluate?
- A) Intellectual property (IP) and copyright infringement claims
- B) VPC subnet CIDR exhaustion
- C) DNS propagation delay
- D) S3 Glacier retrieval delay
<details><summary><b>Answer & Rationale</b></summary><b>A.</b> IP/copyright infringement claims are a primary legal risk of GenAI (Task 4.1).</details>

### Q55
Which Responsible AI dimension specifically ensures that humans can steer, constrain, audit, or override an autonomous AI system's actions?
- A) Controllability
- B) Perplexity
- C) Dimensionality reduction
- D) Chunking
<details><summary><b>Answer & Rationale</b></summary><b>A.</b> Controllability ensures mechanisms exist to monitor, steer, and intervene in AI system behavior.</details>

### Q56
Which AWS tool provides a single centralized console view tracking data quality, bias drift, and performance alerts across all deployed SageMaker models?
- A) Amazon SageMaker Model Dashboard
- B) AWS Data Exchange
- C) Amazon Translate
- D) Amazon CloudFront
<details><summary><b>Answer & Rationale</b></summary><b>A.</b> SageMaker Model Dashboard provides unified visibility over all deployed models' health, bias, and drift.</details>

---

## Domain 5: Security, Compliance, and Governance for AI Solutions (Questions 57–65 | 14%)

### Q57
An enterprise deploys autonomous AI agents on `Amazon Bedrock AgentCore`. Security requires (1) scoped user-delegated OAuth/IAM credentials for downstream APIs and (2) deterministic allow/forbid checks *before* any tool executes. Which two features address these requirements? (Choose TWO.)
- A) Amazon Bedrock AgentCore Identity
- B) Policy in AgentCore
- C) Amazon Polly
- D) AWS Cost Explorer
- E) Amazon S3 Glacier
<details><summary><b>Answer & Rationale</b></summary><b>A, B.</b> AgentCore Identity handles scoped user-delegated credentials; Policy in AgentCore enforces deterministic tool policies before execution (Task 5.1 v1.2).</details>

### Q58
A healthcare provider wants to guarantee that prompts and private clinical records sent to `Amazon Bedrock` are never used by AWS or third-party model providers to train base models. What is true under the AWS Shared Responsibility Model?
- A) Customer data in Amazon Bedrock is isolated and NEVER used to train base FMs or shared with model providers
- B) Customers must manually opt out of base-model retraining every 30 days
- C) Bedrock shares prompts with third-party providers unless EC2 Dedicated Hosts are used
- D) AWS manages the customer's IAM policies automatically
<details><summary><b>Answer & Rationale</b></summary><b>A.</b> Amazon Bedrock never uses customer prompts, completions, or custom data to train base FMs.</details>

### Q59
A regulated bank requires all network traffic between its private VPC microservices and `Amazon Bedrock` / `Amazon SageMaker` to stay strictly on the AWS private backbone without traversing the public internet. Which service achieves this?
- A) AWS PrivateLink (Interface VPC Endpoints)
- B) Amazon CloudFront
- C) Internet Gateway
- D) AWS Artifact
<details><summary><b>Answer & Rationale</b></summary><b>A.</b> AWS PrivateLink provides private Interface VPC Endpoints keeping AI API traffic off the public internet.</details>

### Q60
Before indexing 2 TB of customer support logs in Amazon S3 into a RAG Knowledge Base, security engineers must automatically discover and classify any unmasked PII (SSNs, credit cards, passport numbers). Which service should they run?
- A) Amazon Macie
- B) Amazon Inspector
- C) AWS Artifact
- D) Amazon Lex
<details><summary><b>Answer & Rationale</b></summary><b>A.</b> Amazon Macie uses ML and pattern matching to discover sensitive PII stored in Amazon S3.</details>

### Q61
Which two AWS services enable an AI governance team to (1) track continuous resource configuration compliance (e.g., verifying S3 buckets stay encrypted) and (2) scan containerized agent images and Lambda tools for CVEs? (Choose TWO.)
- A) AWS Config
- B) Amazon Inspector
- C) Amazon Personalize
- D) Amazon Translate
- E) AWS Transform
<details><summary><b>Answer & Rationale</b></summary><b>A, B.</b> AWS Config tracks continuous configuration compliance; Amazon Inspector scans EC2, ECR containers, and Lambda for software vulnerabilities.</details>

### Q62
A compliance officer needs to download AWS's official third-party `SOC 2` and `ISO 27001` audit reports and accept a `HIPAA BAA` for a clinical AI workload. Which AWS service provides these?
- A) AWS Artifact
- B) AWS CloudTrail
- C) Amazon CloudWatch
- D) AWS Trusted Advisor
<details><summary><b>Answer & Rationale</b></summary><b>A.</b> AWS Artifact is AWS's self-service portal for compliance reports and agreements.</details>

### Q63
In the **AWS Generative AI Security Scoping Matrix**, which scope applies when a company deploys enterprise SaaS AI assistants integrated with corporate SSO/IAM (`Amazon Quick`, `Kiro`) without building custom API pipelines or training weights?
- A) Scope 2 (Enterprise applications)
- B) Scope 1 (Consumer public apps)
- C) Scope 4 (Fine-tuned FMs)
- D) Scope 5 (Self-trained from scratch)
<details><summary><b>Answer & Rationale</b></summary><b>A.</b> Scope 2 covers enterprise SaaS AI applications governed via corporate SSO, IAM, and data access permissions.</details>

### Q64
An audit team wants full records of (1) *which IAM principal* modified a Bedrock Guardrail and (2) the *exact prompts and completions* exchanged by users with Bedrock models. Which two logging mechanisms satisfy both? (Choose TWO.)
- A) AWS CloudTrail (control-plane API audit)
- B) Amazon Bedrock Model Invocation Logging (prompts & completions to S3 / CloudWatch Logs)
- C) AWS Budgets
- D) Amazon Rekognition
- E) Amazon Polly
<details><summary><b>Answer & Rationale</b></summary><b>A, B.</b> CloudTrail logs AWS administrative API calls; Bedrock Model Invocation Logging records full prompts and completions.</details>

### Q65
An AI governance team wants to document the origin, transformations, and downstream models consuming every training dataset to ensure auditability and source citation. What is this practice called, and which AWS services support it?
- A) Data lineage — supported by `AWS Glue Data Catalog` and `Amazon SageMaker Model Cards`
- B) Prompt caching — supported by `Amazon CloudFront`
- C) Model distillation — supported by `Amazon Polly`
- D) Quantization — supported by `AWS Budgets`
<details><summary><b>Answer & Rationale</b></summary><b>A.</b> Documenting data origins and transformations is Data Lineage (Task 5.1), supported by Glue Data Catalog and SageMaker Model Cards.</details>
