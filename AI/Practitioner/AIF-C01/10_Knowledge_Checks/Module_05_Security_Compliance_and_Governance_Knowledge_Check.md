# Module 05 Knowledge Check: Security, Compliance & Governance

> **Domain:** Domain 5: Security, Compliance, and Governance for AI Solutions (14% Weight)  
> **Questions:** 10 Diagnostic Questions with Answers & Rationales

---

### Questions (With Inline Answers & Explanations)

#### Question 1
**Under the Generative AI Security Scoping Matrix, who is responsible for managing data classification and prompt guardrails when using an enterprise-managed service like Amazon Bedrock?**

- A) AWS exclusively
- B) The Customer
- C) The third-party foundation model provider (e.g., Anthropic)
- D) Hardware GPU manufacturers

<details><summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `B`  
**Key Concept:** Shared Responsibility (Scope 2)  
**Explanation:** While AWS manages physical infrastructure and base model security, the customer owns data classification, IAM, and guardrails.

</details>

---

#### Question 2
**Does AWS use customer prompts or generated completions in Amazon Bedrock to train or improve base foundation models?**

- A) Yes, for all models in the catalog
- B) Yes, but only for Amazon Titan models
- C) No, AWS never uses customer inputs or outputs to train base foundation models
- D) Yes, if customer spending is under \$1,000/month

<details><summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `C`  
**Key Concept:** Bedrock Zero-Training Pledge  
**Explanation:** AWS guarantees that no customer prompts or responses are used to train base foundation models or shared with third parties.

</details>

---

#### Question 3
**Which AWS networking service enables private, encrypted connectivity between an enterprise VPC and the Amazon Bedrock service without traversing the public internet?**

- A) AWS Direct Connect Gateway
- B) AWS PrivateLink (VPC Interface Endpoint)
- C) Internet Gateway (IGW)
- D) NAT Gateway

<details><summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `B`  
**Key Concept:** AWS PrivateLink  
**Explanation:** VPC Interface Endpoints route traffic to `bedrock-runtime` over private AWS network fabric without internet exposure.

</details>

---

#### Question 4
**A security team wants to continuously audit Amazon S3 buckets holding documents for a RAG knowledge base to discover unmasked credit cards or passport numbers. Which service is optimal?**

- A) AWS Shield Advanced
- B) Amazon Macie
- C) Amazon Inspector
- D) AWS WAF

<details><summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `B`  
**Key Concept:** Amazon Macie  
**Explanation:** Macie uses pattern matching and ML to scan S3 buckets for sensitive PII before ingestion into RAG indexes.

</details>

---

#### Question 5
**Which AWS service records individual data-plane API calls, such as `InvokeModel` or `RetrieveAndGenerate`, for regulatory auditing and compliance?**

- A) AWS CloudTrail Data Events
- B) AWS CloudTrail Management Events
- C) Amazon CloudWatch Synthetics
- D) AWS Config Managed Rules

<details><summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `A`  
**Key Concept:** CloudTrail Data Events  
**Explanation:** Management events track administrative actions; Data Events must be enabled to log runtime data operations like `InvokeModel`.

</details>

---

#### Question 6
**In Amazon Bedrock, how is access to third-party foundation models (such as Claude or Llama) governed upon initial account creation?**

- A) All models are enabled automatically for all users
- B) Models are disabled by default and require an administrator to explicitly request access
- C) Models require purchasing a physical GPU license
- D) Access can only be granted via AWS Support tickets

<details><summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `B`  
**Key Concept:** Bedrock Model Access  
**Explanation:** All foundation models are disabled by default; access must be explicitly granted per region and account.

</details>

---

#### Question 7
**Which key management approach provides customers with complete control over key rotation, policy definitions, and the ability to instantly revoke model decryption privileges?**

- A) AWS Owned Keys
- B) AWS Managed Keys
- C) AWS KMS Customer Managed Keys (CMKs)
- D) S3 Managed Keys (SSE-S3)

<details><summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `C`  
**Key Concept:** KMS Customer Managed Keys  
**Explanation:** CMKs allow customers to define key policies, rotate keys on schedule, and immediately revoke access by disabling the key.

</details>

---

#### Question 8
**When an autonomous agent built with Bedrock AgentCore invokes an AWS Lambda function to query a database, what identity principle must be enforced on its IAM execution role?**

- A) Administrator Access
- B) Principle of Least Privilege (scoped strictly to the target Lambda function ARN)
- C) Root Account Credential Delegation
- D) Anonymous Public Access

<details><summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `B`  
**Key Concept:** Principle of Least Privilege  
**Explanation:** Agents must operate under strict least privilege, assuming IAM roles with access limited strictly to the required resources.

</details>

---

#### Question 9
**In which Generative AI Security Scope does an organization assume 100% of the responsibility for data filtering, architecture design, ethics auditing, and training hardware management?**

- A) Scope 1 (Third-Party Consumer SaaS)
- B) Scope 2 (Enterprise Managed Services)
- C) Scope 3 (Custom Fine-Tuning & RAG)
- D) Scope 4 (Custom Pre-Training from Scratch)

<details><summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `D`  
**Key Concept:** Security Scope 4  
**Explanation:** Building a foundation model from scratch shifts full responsibility for data curation, legal compliance, and training to the customer.

</details>

---

#### Question 10
**Where are Amazon Bedrock custom fine-tuned model weights stored?**

- A) In a public S3 bucket accessible across all AWS accounts
- B) In an isolated, private customer-dedicated partition encrypted with KMS keys
- C) On third-party partner servers outside of AWS
- D) In the local browser cache of the practitioner

<details><summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `B`  
**Key Concept:** Custom Model Security  
**Explanation:** Fine-tuned weights reside in private customer-dedicated tenant partitions encrypted at rest with customer KMS keys.

</details>

---
