# Domain 2 Revision Questions: Fundamentals of Generative AI

> **Domain:** Domain 2: Fundamentals of Generative AI (24% Exam Weight)  
> **Exam Alignment:** Official AWS Certified AI Practitioner (`AIF-C01`) v1.2 (October 2026)  
> **Question Count:** 120 Curated, Non-Repetitive Scenario Questions  
> **Coverage Highlights:** 34 v1.2-Aligned Questions | 102 High-Frequency Corroborated Questions  
> **Format:** Multiple Choice & Multiple Response with Collapsible Answers & Rationales Below Each Question

---

## Topic Distribution

| Topic | Questions |
|:---|---:|
| 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP | 81 |
| 2.3 AWS GenAI Infrastructure, Services & Cost Tradeoffs | 27 |
| 2.2 GenAI Capabilities, Limitations & Business Value Metrics | 12 |

---

### Question 1
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `High Frequency`

A company wants to use generative AI to increase developer productivity and software development. The company wants to use Amazon Q Developer.What can Amazon Q Developer do to help the company meet these requirements?

- [ ] A) Create software snippets, reference tracking, and open-source license tracking.
- [ ] B) Run an application without provisioning or managing servers.
- [ ] C) Enable voice commands for coding and providing natural language search.
- [ ] D) Convert audio files to text documents by using ML models.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** Explanation: Amazon Q Developer is a tool designed to assist developers in increasing productivity by generating code snippets, managing reference tracking, and handling open-source license tracking. These features help developers by automating parts of the software development process. Option A (Correct): "Create software snippets, reference tracking, and open-source license tracking": This is the correct answer because these are key features that help developers streamline and automate tasks, thus improving productivity. Option B: "Run an application without provisioning or managing servers" is incorrect as it refers to AWS Lambda or AWS Fargate, not Amazon Q Developer. Option C: "Enable voice commands for coding and providing natural language search" is incorrect because this is not a function of Amazon Q Developer. Option D: "Convert audio files to text documents by using ML models" is incorrect as this refers to Amazon Transcribe, not Amazon Q Developer. AWS AI Practitioner Reference: Amazon Q Developer Features: AWS documentation outlines how Amazon Q Developer supports developers by offering features that reduce manual effort and improve efficiency.
</details>

---

### Question 2
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `High Frequency`

A company wants to use language models to create an application for inference on edge devices. The inference must have the lowest latency possible.Which solution will meet these requirements?

- [ ] A) Deploy optimized small language models (SLMs) on edge devices.
- [ ] B) Deploy optimized large language models (LLMs) on edge devices.
- [ ] C) Incorporate a centralized small language model (SLM) API for asynchronous communication with edge devices.
- [ ] D) Incorporate a centralized large language model (LLM) API for asynchronous communication with edge devices.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** Explanation: To achieve the lowest latency possible for inference on edge devices, deploying optimized small language models (SLMs) is the most effective solution. SLMs require fewer resources and have faster inference times, making them ideal for deployment on edge devices where processing power and memory are limited. Option A (Correct): "Deploy optimized small language models (SLMs) on edge devices": This is the correct answer because SLMs provide fast inference with low latency, which is crucial for edge deployments. Option B: "Deploy optimized large language models (LLMs) on edge devices" is incorrect because LLMs are resource-intensive and may not perform well on edge devices due to their size and computational demands. Option C: "Incorporate a centralized small language model (SLM) API for asynchronous communication with edge devices" is incorrect because it introduces network latency due to the need for communication with a centralized server. Option D: "Incorporate a centralized large language model (LLM) API for asynchronous communication with edge devices" is incorrect for the same reason, with even greater latency due to the larger model size. AWS AI Practitioner Reference: Optimizing AI Models for Edge Devices on AWS: AWS recommends using small, optimized models for edge deployments to ensure minimal latency and efficient performance.
</details>

---

### Question 3
`2.3 AWS GenAI Infrastructure, Services & Cost Tradeoffs` `v1.2 Focus` `High Frequency`

Which AWS service creates business intelligence reports and automatically generates executive summaries based on data that users provide?

- [ ] A) Amazon Q in QuickSight
- [ ] B) Amazon Rekognition
- [ ] C) Amazon Textract
- [ ] D) Amazon Polly

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 2.3 AWS GenAI Infrastructure, Services & Cost Tradeoffs
- **Explanation:** The verified answer is A. Amazon Q in QuickSight. AWS documentation describes Amazon Q in QuickSight as part of QuickSight’s generative business intelligence capability. AWS states that with Amazon Quick chat, users can use the Generative BI authoring experience, create executive summaries of data, ask and answer questions of data, and generate data stories. This directly matches the question because the required service must create business intelligence reports and automatically generate executive summaries from user-provided data. AWS documentation also explains that dashboard readers can generate executive summaries that provide a summary of all insights generated for a dashboard. These executive summaries help readers find key insights and information about a dashboard at a glance. In another QuickSight documentation page, AWS states that large language models can be used to generate executive summaries of dashboards, and that executive summaries are based on QuickSight’s suggested insights. This confirms that the service is Amazon Q in QuickSight, not a general-purpose AI service. Amazon Rekognition is incorrect because it is a computer vision service used for image and video analysis, such as object detection, facial analysis, and content moderation. It is not a business intelligence reporting or executive-summary service. Amazon Textract is incorrect because it extracts text, handwriting, tables, and forms from documents. While Textract can help process documents, it does not create BI reports or generate executive summaries from dashboard data. Amazon Polly is incorrect because it converts text into lifelike speech. Polly is a speech synthesis service, not a BI analytics or reporting service. Therefore, the only option that fits both parts of the requirement—business intelligence reporting and automatically generated executive summaries—is Amazon Q in QuickSight.
</details>

---

### Question 4
`2.3 AWS GenAI Infrastructure, Services & Cost Tradeoffs` `v1.2 Focus` `High Frequency`

A company creates video content. The company wants to use generative AI to generate new creative content and to reduce video creation time. Which solution will meet these requirements in the MOST operationally efficient way?

- [ ] A) AUse the Amazon Titan Image Generator model on Amazon Bedrock to generate intermediate images. Use video editing software to create videos.
- [ ] B) BUse the Amazon Nova Canvas model on Amazon Bedrock to generate intermediate images. Use video editing software to create videos.
- [ ] C) CUse the Amazon Nova Reel model on Amazon Bedrock to generate videos.
- [ ] D) DUse the Amazon Nova Pro model on Amazon Bedrock to generate videos.
- [ ] E) DAmazon Nova Pro is intended for high-end professional-grade image or 3D content generation, but not specifically optimized for video generation like Nova Reel. Referenced AWS AI/ML Documents and Study Guides: Amazon Bedrock Model Directory -- Nova Models Overview AWS GenAI Foundation Model Comparison Guide AWS Generative AI for Creators Whitepaper (2024)

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 2.3 AWS GenAI Infrastructure, Services & Cost Tradeoffs
- **Explanation:** -to-end video generation using generative AI, which significantly reduces video creation time and eliminates the need for manual assembly. According to AWS Bedrock documentation: 'Amazon Nova Reel enables users to generate short-form video content directly from prompts, including the ability to define style, motion, scenes, and transitions --- streamlining the generative content creation process.' This is the most operationally efficient choice as it does not require stitching together images or using external editing tools. Explanation of other options: A and B involve generating intermediate images and then manually creating videos using video editing tools --- not operationally efficient.
</details>

---

### Question 5
`2.2 GenAI Capabilities, Limitations & Business Value Metrics` `High Frequency`

A law firm wants to build an AI application by using large language models (LLMs). The application will read legal documents and extract key points from the documents. Which solution meets these requirements?

- [ ] A) Build an automatic named entity recognition system.
- [ ] B) Create a recommendation engine.
- [ ] C) Develop a summarization chatbot.
- [ ] D) Develop a multi-language translation system.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 2.2 GenAI Capabilities, Limitations & Business Value Metrics
- **Explanation:** Explanation: A summarization chatbot is ideal for extracting key points from legal documents. Large language models (LLMs) can be used to summarize complex texts, such as legal documents, making them more accessible and understandable. Option C (Correct): "Develop a summarization chatbot": This is the correct answer because a summarization chatbot uses LLMs to condense and extract key information from text, which is precisely the requirement for reading and summarizing legal documents. Option A: "Build an automatic named entity recognition system" is incorrect because it focuses on identifying specific entities, not summarizing documents. Option B: "Create a recommendation engine" is incorrect as it is used to suggest products or content, not summarize text. Option D: "Develop a multi-language translation system" is incorrect because translation is unrelated to summarizing text. AWS AI Practitioner Reference: Using LLMs for Text Summarization on AWS: AWS supports developing summarization tools using its AI services, including Amazon Bedrock.
</details>

---

### Question 6
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `v1.2 Focus`

A developer team wants an open-source, model-driven Python SDK from AWS to build multi-agent AI workflows with native Model Context Protocol (MCP) tool support in minimal code. Which tool meets this requirement?

- [ ] A) AWS Glue DataBrew
- [ ] B) Strands Agents
- [ ] C) Amazon Macie
- [ ] D) AWS Cost Explorer

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** Strands Agents is AWS's open-source, model-driven SDK for building single- and multi-agent AI applications using native FM reasoning loops and MCP tool integrations.
</details>

---

### Question 7
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `v1.2 Focus`

What is the primary role of the Model Context Protocol (MCP) in an agentic AI architecture?

- [ ] A) Encrypting training datasets stored in Amazon S3 buckets
- [ ] B) Providing a standardized protocol for connecting AI agents and models to external tools, APIs, and data sources
- [ ] C) Measuring n-gram overlap in automated text summarization
- [ ] D) Reducing model weights from FP32 to INT8 precision

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** Model Context Protocol (MCP) is an open standard that standardizes how AI agents and foundation models discover and connect to external tools, enterprise APIs, and data repositories.
</details>

---

### Question 8
`2.3 AWS GenAI Infrastructure, Services & Cost Tradeoffs` `v1.2 Focus` `High Frequency`

A company is exploring Amazon Nova models in Amazon Bedrock. The company needs a multimodal model that supports multiple languages. Which Nova model will meet these requirements MOST cost-effectively?

- [ ] A) Nova Lite
- [ ] B) Nova Pro
- [ ] C) Nova Canvas
- [ ] D) Nova Reel

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 2.3 AWS GenAI Infrastructure, Services & Cost Tradeoffs
- **Explanation:** Nova Lite is a multimodal model in Amazon Bedrock that supports multiple languages andis designed the most cost-effective option among the Nova models, making it suitable for organizations seeking efficient, scalable, and economical
</details>

---

### Question 9
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `v1.2 Focus`

A software engineering team wants an agentic AI IDE from AWS that uses spec-driven development to guide work from requirements and design specifications through automated task execution and verification. Which AWS developer tool should they use?

- [ ] A) Amazon Rekognition
- [ ] B) Kiro
- [ ] C) AWS Artifact
- [ ] D) Amazon Polly

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** Kiro is AWS's agentic AI IDE designed for spec-driven development, turning requirements into structured design specs, implementation tasks, and verified code across the AI/ML and software lifecycle.
</details>

---

### Question 10
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `v1.2 Focus`

An enterprise wants to accelerate large-scale modernization of legacy .NET, Java, and mainframe workloads using specialized AWS agentic AI capabilities. Which in-scope AWS service is designed for this purpose?

- [ ] A) Amazon Comprehend
- [ ] B) AWS Transform
- [ ] C) Amazon Translate
- [ ] D) Amazon Neptune

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** AWS Transform is AWS's agentic AI service built specifically to automate enterprise modernization and migration of legacy workloads (such as .NET, Java, VMware, and Mainframe).
</details>

---

### Question 11
`2.3 AWS GenAI Infrastructure, Services & Cost Tradeoffs` `v1.2 Focus`

A business analyst wants to create interactive dashboards with AI-generated insights and natural language querying of data. Which AWS service meets this requirement?

- [ ] A) Amazon Athena
- [ ] B) Amazon Quick
- [ ] C) Amazon Redshift
- [ ] D) AWS Glue

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 2.3 AWS GenAI Infrastructure, Services & Cost Tradeoffs
- **Explanation:** Amazon Quick (formerly Amazon QuickSight Q) provides AI-powered business intelligence with natural language querying, allowing business analysts to ask questions in plain language and receive visualizations and insights from their data. Amazon Athena runs SQL queries on data in Amazon S3 but does not provide AI-generated insights or natural language querying. Amazon Redshift is a data warehouse for analytics workloads. AWS Glue is a data integration service for ETL jobs. None of these offers the AI-powered natural language business intelligence experience.
</details>

---

### Question 12
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `v1.2 Focus`

A team is building a conversational search feature and needs a database that can store generative AI embeddings as vectors and run similarity queries over them. Which AWS service meets this requirement?

- [ ] A) Amazon Athena
- [ ] B) Amazon Redshift
- [ ] C) Amazon Aurora PostgreSQL
- [ ] D) Amazon EMR

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** Amazon Aurora PostgreSQL supports the pgvector extension, which stores, indexes, and runs similarity queries over vector embeddings, making it suitable for storing and querying embeddings as vectors. Amazon Athena is a serverless query service for data in Amazon S3. Amazon Redshift is a data warehouse for analytics. Amazon EMR runs big-data processing frameworks. None of these is designed to store and query vector embeddings for similarity search.
</details>

---

### Question 13
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `v1.2 Focus`

What is the primary advantage of using Amazon Aurora with pgvector for AI applications?

- [ ] A) It provides serverless computing capabilities
- [ ] B) It enables vector similarity search within a relational database
- [ ] C) It automatically generates AI models
- [ ] D) It provides pre-trained language models

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** Amazon Aurora with pgvector enables vector similarity search operations within a relational database, allowing organizations to: - Store embeddings alongside structured data - Perform vector similarity searches using SQL - Maintain ACID compliance while working with vector data - Scale vector operations efficiently **Task Reference**: Referenced in Task Statement 3.1 as one of the AWS services that help store embeddings within databases.
</details>

---

### Question 14
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `v1.2 Focus`

For AI workloads, what is the main benefit of pairing Amazon Aurora with the pgvector extension?

- [ ] A) It automatically generates AI models
- [ ] B) It provides pre-trained language models
- [ ] C) It enables vector similarity search inside a relational database
- [ ] D) It provides serverless computing capabilities

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** Amazon Aurora with the pgvector extension enables vector similarity search inside a relational database, so embeddings can be stored alongside structured data and queried with SQL while keeping relational features. Aurora does not automatically generate AI models or provide pre-trained language models. Serverless capacity is a deployment option but is not the primary advantage of pgvector for AI applications.
</details>

---

### Question 15
`2.3 AWS GenAI Infrastructure, Services & Cost Tradeoffs` `v1.2 Focus`

A retail analyst wants charts of top-product sales by store over the last year generated automatically. Which AWS solution fits this need?

- [ ] A) Amazon Q Developer
- [ ] B) Amazon Q in Amazon QuickSight
- [ ] C) Amazon Q in AWS Chatbot
- [ ] D) Amazon Q in Amazon EC2

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 2.3 AWS GenAI Infrastructure, Services & Cost Tradeoffs
- **Explanation:** Amazon Q in Amazon QuickSight lets users ask questions in natural language and automatically builds charts and visualizations, such as total sales for top products, which meets the requirement. Amazon Q Developer assists with coding tasks. Amazon Q in AWS Chatbot helps operate AWS resources from chat channels. Amazon Q in Amazon EC2 provides EC2 guidance. None of these generate business data visualizations.
</details>

---

### Question 16
`2.3 AWS GenAI Infrastructure, Services & Cost Tradeoffs` `v1.2 Focus`

A team generates images with an Amazon Nova Canvas model and needs to keep specific items out of the results. Which solution meets this requirement?

- [ ] A) Use a higher temperature value
- [ ] B) Use a negative prompt
- [ ] C) Use a more detailed prompt
- [ ] D) Switch to another foundation model (FM)

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 2.3 AWS GenAI Infrastructure, Services & Cost Tradeoffs
- **Explanation:** A negative prompt specifies the items or characteristics the model should avoid, so it keeps the unwanted items out of the generated images. A higher temperature only adds randomness. A more detailed prompt describes what to include but does not reliably exclude specific items. Switching to another foundation model does not provide a mechanism to exclude items.
</details>

---

### Question 17
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `v1.2 Focus`

Which concept describes systematically designing, curating, and dynamically managing everything inside a Foundation Model's context window—including system instructions, retrieved RAG chunks, conversation memory, and tool outputs—within token budgets?

- [ ] A) Hyperparameter tuning
- [ ] B) Context engineering
- [ ] C) Quantization
- [ ] D) Transfer learning

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** Context engineering goes beyond static prompt phrasing by managing the full runtime context payload (instructions, RAG retrieval, short/long-term memory, and tool outputs) to maximize FM accuracy and control token cost.
</details>

---

### Question 18
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `v1.2 Focus`

A media company needs a single AWS-native family of foundation models in Amazon Bedrock that supports fast low-cost text tasks, multimodal image/video understanding, and image/video generation. Which model family should they evaluate?

- [ ] A) Amazon Nova
- [ ] B) Amazon Lex
- [ ] C) Amazon Polly
- [ ] D) AWS Lake Formation

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** Amazon Nova is AWS's generation of foundation models in Amazon Bedrock spanning ultra-fast text (Nova Micro), multimodal understanding (Nova Lite, Nova Pro), and creative media generation (Nova Canvas, Nova Reel).
</details>

---

### Question 19
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `v1.2 Focus`

Business analysts want a unified AWS analytics and AI workspace to ask natural-language questions across corporate dashboards, documents, and business workflows without writing code or building custom Foundation Model pipelines. Which AWS service fits best?

- [ ] A) Amazon Quick
- [ ] B) Amazon SageMaker Ground Truth
- [ ] C) AWS PrivateLink
- [ ] D) Amazon EKS

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** Amazon Quick (in-scope under Analytics and GenAI applications in AIF-C01 v1.2) provides AI-powered natural-language BI, research, and enterprise workflow automation for business users.
</details>

---

### Question 20
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `High Frequency`

An education company wants to build a private tutor application. The application will give users the ability to enter text or provide a picture of a question. The application will respond with a written answer and an explanation of the written answer.Which model type meets these requirements?

- [ ] A) Computer vision model
- [ ] B) Multimodal LLM
- [ ] C) Diffusion model
- [ ] D) Text-to-speech model

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** Comprehensive and Detailed Explanation From Exact AWS AI documents: A multimodal large language model (LLM) can: Accept both text and image inputs Understand visual and textual context Generate coherent written explanations AWS generative AI guidance positions multimodal LLMs as the best choice for applications requiring cross-modal understanding and text generation. Why the other options are incorrect: Computer vision (A) does not generate text explanations. Diffusion models (C) generate images. Text-to-speech (D) converts text to audio. AWS AI document references: Multimodal Foundation Models on AWS Building AI Tutors with Generative Models Text and Image Understanding with LLMs
</details>

---

### Question 21
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `High Frequency`

Which scenario represents a practical use case for generative AI?

- [ ] A) Using an ML model to forecast product demand
- [ ] B) Employing a chatbot to provide human-like responses to customer queries in real time
- [ ] C) Using an analytics dashboard to track website traffic and user behavior
- [ ] D) Implementing a rule-based recommendation engine to suggest products to customers

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** A chatbot that gives human-like responses to customer queries in real time uses a generative model to create relevant, natural-language answers, which is a practical generative AI use case. Forecasting product demand with an ML model is predictive analytics. An analytics dashboard tracks metrics. A rule-based recommendation engine follows fixed rules. None of these generates new content.
</details>

---

### Question 22
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `v1.2 Focus`

A support team's chatbot keeps returning inconsistent, overly long answers. Without retraining or fine-tuning the model, the team rewrites its instructions to specify the desired tone, format, and length, and adds an example of an ideal response. What practice does this describe?

- [ ] A) Fine-tuning, which updates the model's weights using a labeled dataset of ideal responses.
- [ ] B) Model distillation, which trains a smaller model to mimic the outputs of the larger model.
- [ ] C) Data selection, which curates the training corpus used during the model's pre-training phase.
- [ ] D) Prompt engineering, which refines instructions and examples to guide the model's output.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `D`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** A: Incorrect. Fine-tuning updates the model's weights by training on a labeled dataset of ideal responses. The team explicitly avoids retraining or fine-tuning and only rewrites the instructions it gives the model. | B: Incorrect. Model distillation trains a smaller model to mimic the outputs of a larger one, which is a training technique. It does not involve rewording instructions for an existing deployed model, which is what the team is doing. | C: Incorrect. Data selection curates the corpus used during pre-training, which happens long before deployment. It has no bearing on adjusting a chatbot's instructions at inference time. | D: Correct. Prompt engineering refines the instructions and examples given to a model, such as specifying tone, format, and length and including an ideal response. This steers the model's output without changing its weights, which matches the team's approach.
</details>

---

### Question 23
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `v1.2 Focus`

A team is designing an agentic AI application that can call external APIs, retain relevant details across a multi-turn conversation, and decide the order in which to perform sub-tasks. Which of the following are core capabilities this design relies on? (Select all that apply.)(Select 2)

- [ ] A) Static configuration files that lock the agent's behavior in place after deployment.
- [ ] B) Manual human approval required before the model generates each individual output token.
- [ ] C) Tool usage, letting the agent call external APIs and services to complete its tasks.
- [ ] D) A fixed, unchangeable sequence of steps that never adapts to the task's needs.
- [ ] E) Memory management, which lets the agent recall relevant details across conversation turns.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C, E`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** A: Incorrect. Static configuration files that lock behavior in place after deployment conflict with an agent that must adapt its actions to each task. The design needs flexible, task-driven decision making, so this is not a core capability it relies on. | B: Incorrect. Requiring manual human approval before each output token is impractical and defeats autonomous multi-step task execution. Generating tokens is the model's normal operation and is not a capability this agentic design depends on. | C: Correct. Tool usage lets the agent call external APIs and services, so it can take actions beyond generating text. This directly meets the stem's requirement that the application call external APIs. | D: Incorrect. A fixed, unchangeable sequence of steps that never adapts conflicts with the requirement that the agent decide the order of sub-tasks. Agentic designs rely on dynamic planning and reasoning, not rigid scripts. | E: Correct. Memory management lets the agent retain and recall relevant details from earlier turns. This meets the stem's requirement to keep context across a multi-turn conversation.
</details>

---

### Question 24
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `v1.2 Focus`

In agentic AI systems, which statements correctly describe types of memory management? (Select all that apply.)

- [ ] A) Memory management always requires retraining the model's weights on every new detail
- [ ] B) Short-term memory holds context relevant to the current session or task
- [ ] C) All agent memory must be discarded immediately after each individual token is generated
- [ ] D) Long-term memory persists information across sessions for future use and recall
- [ ] E) Memory management is only relevant when an agent uses exactly one external tool

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B, D`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** A: Storing and recalling details through memory does not require retraining the model's weights; memory is typically stored and retrieved separately from the model itself. | B: This is correct: short-term memory keeps track of context that is relevant only to the current session or task, such as the ongoing conversation. | C: Discarding all memory after every token would prevent the agent from maintaining any context, which contradicts the purpose of memory management. | D: This is correct: long-term memory stores information beyond a single session so it can be recalled and reused in future interactions. | E: Memory management is useful regardless of how many external tools an agent uses; it is tied to retaining context, not to the number of tools invoked.
</details>

---

### Question 25
`2.3 AWS GenAI Infrastructure, Services & Cost Tradeoffs` `v1.2 Focus`

[AI and ML Concepts] A company is using a generative AI model to develop a digital assistant. The model's responses occasionally include undesirable and potentially harmful content. Select the correct Amazon Bedrock filter policy from the following list for each mitigation action. Each filter policy should be selected one time. (Select FOUR.) • Content filters • Contextual grounding check • Denied topics • Word filters Answer:

- [ ] A) Content filters
- [ ] B) Contextual grounding check
- [ ] C) Denied topics
- [ ] D) Word filters

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A, B, D`
- **Topic:** 2.3 AWS GenAI Infrastructure, Services & Cost Tradeoffs
- **Explanation:** A: Correct. Aligns with exam competency: Map Amazon Bedrock Guardrails policies to content safety, topic restriction, word filtering, and contextual grounding requirements. | B: Correct. Aligns with exam competency: Map Amazon Bedrock Guardrails policies to content safety, topic restriction, word filtering, and contextual grounding requirements. | C: Incorrect. Does not fulfill the core requirement: Map Amazon Bedrock Guardrails policies to content safety, topic restriction, word filtering, and contextual grounding requirements. | D: Correct. Aligns with exam competency: Map Amazon Bedrock Guardrails policies to content safety, topic restriction, word filtering, and contextual grounding requirements.
</details>

---

### Question 26
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `v1.2 Focus`

A team distinguishes two related practices: one focuses on wording a single instruction well, while the other focuses on deciding what retrieved documents, tools, memory, and instructions should be assembled into the model's context for a given request. Which pairing correctly matches these two practices?

- [ ] A) Prompt engineering handles instruction wording; context engineering handles what information surrounds it
- [ ] B) Context engineering handles instruction wording; prompt engineering handles retrieved document selection
- [ ] C) Both practices refer to the same activity of selecting which foundation model to deploy
- [ ] D) Prompt engineering handles model weight updates; context engineering handles instruction wording

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** A: This is correct: prompt engineering focuses on wording and structuring the instruction itself, while context engineering focuses on assembling the broader set of information, tools, and history around it. | B: This reverses the two practices; wording a single instruction is prompt engineering, while assembling retrieved content is context engineering, not the other way around. | C: Neither practice is about choosing which foundation model to deploy; that activity is model selection, a separate step in building an application. | D: Neither practice updates model weights; that describes fine-tuning, which is a distinct training activity from either prompt or context engineering.
</details>

---

### Question 27
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `v1.2 Focus`

A company designs an AI system where one agent breaks a complex research task into sub-tasks and assigns each sub-task to a specialized agent, then combines their results into a final report. Which multi-agent system pattern does this describe?

- [ ] A) A single-agent pattern, where one agent performs every step of the task without delegation
- [ ] B) A retrieval-augmented pattern, where an agent only fetches documents without invoking other agents
- [ ] C) A fine-tuning pattern, where each agent retrains the same base model on a different dataset
- [ ] D) An orchestrator-worker pattern, where a coordinating agent delegates sub-tasks to specialized agents

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `D`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** A: A single-agent pattern involves one agent handling the entire task alone, which contradicts the scenario's delegation to multiple specialized agents. | B: A retrieval-only pattern describes an agent that fetches documents but does not coordinate or delegate work to other agents, unlike the scenario described. | C: Retraining a base model on different datasets is a training activity and does not describe how tasks are decomposed and delegated among agents at runtime. | D: This is correct: in an orchestrator-worker pattern, a coordinating agent decomposes a complex task and delegates sub-tasks to specialized worker agents, then merges their outputs.
</details>

---

### Question 28
`2.3 AWS GenAI Infrastructure, Services & Cost Tradeoffs` `v1.2 Focus`

An enterprise has built several AI agents using different frameworks and now needs a secure, scalable runtime to deploy, operate, and monitor these agents in production without managing the underlying servers. Which AWS capability should they adopt?

- [ ] A) Amazon Bedrock AgentCore
- [ ] B) Amazon SageMaker Studio
- [ ] C) AWS CloudFormation
- [ ] D) Amazon CloudFront

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 2.3 AWS GenAI Infrastructure, Services & Cost Tradeoffs
- **Explanation:** A: This is correct because it is a secure, scalable runtime purpose-built for deploying, operating, and monitoring production AI agents built with any framework. | B: This is an integrated development environment for building and training machine learning models, not a runtime for operating already-built agents in production. | C: This is an infrastructure-as-code service for provisioning AWS resources, which does not provide agent-specific operational tooling. | D: This is a content delivery network for distributing web content globally, which has no role in running or monitoring AI agents.
</details>

---

### Question 29
`2.2 GenAI Capabilities, Limitations & Business Value Metrics` `High Frequency`

A company wants to classify human genes into 20 categories based on gene characteristics. The company needs an ML algorithm to document how the inner mechanism of the model affects the output. Which ML algorithm meets these requirements?

- [ ] A) Decision trees
- [ ] B) Linear regression
- [ ] C) Logistic regression
- [ ] D) Neural networks

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 2.2 GenAI Capabilities, Limitations & Business Value Metrics
- **Explanation:** Decision trees provide clear transparency into how the model makes decisions, allowing easy documentation of how the inner mechanism influences the output. The other options do not offer this level of interpretability.
</details>

---

### Question 30
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `v1.2 Focus`

What is a large language model (LLM)?

- [ ] A) A database designed for storing and indexing very large collections of text documents
- [ ] B) A foundation model trained on vast text data to understand and generate human language
- [ ] C) A compiler tool that translates code between programming languages automatically
- [ ] D) A search engine that ranks long documents by keyword frequency for enterprise users

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** A large language model (LLM) is a type of foundation model trained on massive text datasets using deep learning, typically transformer architectures. LLMs can understand context, generate coherent text, answer questions, summarize documents, write code, and perform many other language tasks. Examples include OpenAI GPT models, Anthropic Claude, Meta Llama, and Amazon Nova. They are the backbone of modern generative AI applications. Exam tip: LLMs are a subset of foundation models — all LLMs are FMs, but not all FMs are LLMs (some handle images, audio, etc.).
</details>

---

### Question 31
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `v1.2 Focus`

Which chain-of-thought technique asks the model to break down complex problems into step-by-step reasoning?

- [ ] A) Zero-shot prompting
- [ ] B) Chain-of-thought prompting
- [ ] C) Retrieval-augmented generation
- [ ] D) Model distillation

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** Chain-of-thought (CoT) prompting instructs the model to break down complex problems into intermediate reasoning steps, showing its work before arriving at a final answer. This improves accuracy on math, logic, and multi-step reasoning tasks. CoT can be zero-shot (e.g., 'Let's think step by step') or few-shot (providing examples with step-by-step reasoning). RAG retrieves external knowledge, and model distillation compresses models. Exam tip: CoT prompting significantly improves performance on arithmetic, common-sense reasoning, and symbolic reasoning tasks.
</details>

---

### Question 32
`2.3 AWS GenAI Infrastructure, Services & Cost Tradeoffs` `v1.2 Focus`

What is Amazon Nova in the context of AWS AI services?

- [ ] A) A family of high-performance compute instances for ML training
- [ ] B) Amazon's family of foundation models available through Amazon Bedrock
- [ ] C) A data labeling tool that manages workforces for ML training sets
- [ ] D) A monitoring service that tracks drift in deployed ML models

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 2.3 AWS GenAI Infrastructure, Services & Cost Tradeoffs
- **Explanation:** Amazon Nova is Amazon's own family of foundation models, which you access through an API using Amazon Bedrock. Nova models cover understanding (text, image, video, and document inputs), creative content generation, and speech, and Amazon also offers Nova embedding models for search and RAG. The other options describe compute, data labeling, and monitoring tools. Exam tip: Amazon Nova is in scope in the AIF-C01 exam guide version 1.1; Bedrock's model list now shows Amazon's older Titan family only as embedding models (for example, Titan Text Embeddings V2).
</details>

---

### Question 33
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `v1.2 Focus`

What is the role of an embedding model in a RAG pipeline?

- [ ] A) To generate the final natural-language answer shown to the user
- [ ] B) To turn text into vectors that capture meaning for similarity search
- [ ] C) To store the source documents in a relational database table
- [ ] D) To translate retrieved documents into the user's language

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** In a RAG pipeline, an embedding model converts both the document chunks and user queries into vector representations (embeddings). These vectors capture semantic meaning, allowing the system to find documents that are semantically similar to the query, even if they don't share exact keywords. Embedding models on Bedrock include Amazon Titan Text Embeddings V2, Amazon Nova Multimodal Embeddings, and Cohere Embed. Exam tip: The embedding model is separate from the generation model — one creates vectors, the other generates text responses.
</details>

---

### Question 34
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `v1.2 Focus`

A software engineering team wants an AI-powered assistant integrated directly into their IDE that can autonomously write, test, and refactor code based on natural-language instructions during development. Which AWS offering is designed for this purpose?

- [ ] A) Kiro
- [ ] B) Amazon Textract
- [ ] C) AWS Glue
- [ ] D) Amazon Polly

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** A: This is correct because it is an AI-powered IDE-integrated assistant built to autonomously write, test, and refactor code from natural-language instructions. | B: This service extracts text and data from scanned documents and forms, which has no role in an IDE-based coding assistant. | C: This is a data integration and ETL service used to prepare data for analytics, not an in-IDE coding assistant. | D: This is a text-to-speech service that converts text into lifelike audio, which is unrelated to writing or refactoring code.
</details>

---

### Question 35
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `v1.2 Focus`

Which concept describes a large pre-trained model that can be adapted for various downstream tasks through fine-tuning or prompting?

- [ ] A) Feature engineering model
- [ ] B) Foundation model
- [ ] C) Decision tree
- [ ] D) Rule-based system

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** Foundation models (FMs) are large AI models trained on broad datasets that can be adapted to a wide range of downstream tasks. Examples include Anthropic Claude, Meta Llama, and Amazon Nova. They leverage transfer learning to reduce the need for task-specific training data. Foundation models can be customized through fine-tuning, prompt engineering, or retrieval-augmented generation (RAG). Exam tip: Foundation models are a core concept in the AIF-C01 exam — know how they relate to generative AI and AWS Bedrock.
</details>

---

### Question 36
`2.3 AWS GenAI Infrastructure, Services & Cost Tradeoffs` `v1.2 Focus`

What best describes Strands Agents?

- [ ] A) An open-source SDK that lets developers build AI agents using a model-driven approach with only a few lines of code.
- [ ] B) A fully managed relational database engine used to store transactional agent conversation logs at scale.
- [ ] C) A proprietary GUI-only tool that requires no code but only supports a single hardcoded foundation model.
- [ ] D) A network load balancer service that distributes incoming HTTP requests across a fleet of EC2 instances.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 2.3 AWS GenAI Infrastructure, Services & Cost Tradeoffs
- **Explanation:** A: This is correct because it is an open-source SDK that simplifies building AI agents through a model-driven approach with minimal code. | B: This describes a managed database engine for storing transactional data, which is not what this lightweight agent-building SDK provides. | C: This describes a no-code, single-model tool, which contradicts the SDK's code-based, model-flexible design. | D: This describes a load balancing service for distributing network traffic, which is unrelated to building AI agents.
</details>

---

### Question 37
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `v1.2 Focus`

A company wants a smaller, faster, and cheaper model that mimics the behavior of a larger, more capable foundation model for a narrower production use case. Which technique BEST achieves this?

- [ ] A) Model distillation
- [ ] B) Retrieval Augmented Generation (RAG)
- [ ] C) Prompt hijacking
- [ ] D) Increasing the context window size

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** Knowledge distillation (model distillation) trains a smaller, lightweight student model to reproduce the outputs and decision behavior of a larger, computationally intensive teacher model.
</details>

---

### Question 38
`2.3 AWS GenAI Infrastructure, Services & Cost Tradeoffs` `v1.2 Focus`

An AI practitioner is creating prompts for an Amazon Nova Canvas model. The AI practitioner wants to exclude certain characteristics from the model’s generated output. Which prompting technique will meet this requirement?

- [ ] A) Mask prompts
- [ ] B) Negative prompts
- [ ] C) Inpainting prompts
- [ ] D) Outpainting prompts

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 2.3 AWS GenAI Infrastructure, Services & Cost Tradeoffs
- **Explanation:** [-] Aamee 1 point 5 months ago Selected Answer: B Amazon Nova Canvas supports negative prompts, which tells the model what should not appear in the generated image. For instance, "
</details>

---

### Question 39
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `v1.2 Focus`

A company that streams media is selecting an Amazon Nova foundation model (FM) to process documents and images. The company is comparing Nova Micro and Nova Lite. The company wants to minimize costs. Which model characteristics should the company consider to meet these requirements?

- [ ] A) Nova Micro uses transformer-based architectures. Nova Lite does not use transformer-based architectures.
- [ ] B) Nova Micro supports only text data. Nova Lite is optimized for numerical data.
- [ ] C) Nova Micro supports only text. Nova Lite supports images, videos, and text.
- [ ] D) Nova Micro runs only on CPUs. Nova Lite runs only on GPUs.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** [-] Aamee 1 point 6 months ago Selected Answer: C When comparing Amazon Nova models: Amazon Nova Micro is optimized for text-only tasks and is the lowest-cost o
</details>

---

### Question 40
`2.3 AWS GenAI Infrastructure, Services & Cost Tradeoffs` `v1.2 Focus`

A company wants to save, version, and reuse a library of tested prompts across multiple generative AI applications and team members on Amazon Bedrock. Which capability should they use?

- [ ] A) Amazon Bedrock Prompt Management
- [ ] B) Amazon Bedrock Guardrails
- [ ] C) AWS Config
- [ ] D) Amazon Inspector

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 2.3 AWS GenAI Infrastructure, Services & Cost Tradeoffs
- **Explanation:** Prompt Management in Amazon Bedrock allows teams to create, test, version, and deploy prompt templates centrally across their organization.
</details>

---

### Question 41
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `High Frequency`

A company acquires International Organization for Standardization (ISO) accreditation to manage AI risks and to use AI responsibly. What does this accreditation reflect about the company?

- [ ] A) All members of the company are ISO certified.
- [ ] B) All AI systems that the company uses are ISO certified.
- [ ] C) All AI application team members are ISO certified.
- [ ] D) The company's development framework is ISO certified.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `D`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** ISO accreditation certifies that the company's development framework, processes, and controls for managing AI meet the requirements of the relevant ISO standard, reflecting that the organization has demonstrated responsible and risk-aware AI governance practices at a structural level. All members of the company being ISO certified is incorrect because organizational accreditation does not automatically certify every individual employee; personal ISO certification is a separate process that individuals undertake independently. All AI systems being ISO certified is incorrect because the accreditation applies to the framework and processes used to develop and govern AI, not to the individual systems or models produced within it. All AI application team members being ISO certified is incorrect for the same reason, as individual employees require separate certification and are not automatically certified by the organization achieving accreditation.
</details>

---

### Question 42
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `High Frequency`

A company has documents that are missing some words because of a database error. The company wants to build an ML model that can suggest potential words to fill in the missing text. Which type of model meets this requirement?

- [ ] A) Topic modeling
- [ ] B) Clustering models
- [ ] C) Prescriptive ML models
- [ ] D) BERT-based models

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `D`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** Explanation: BERT-based models (Bidirectional Encoder Representations from Transformers) are suitable for tasks that involve understanding the context of words in a sentence and suggesting missing words. These models use bidirectional training, which considers the context from both directions (left and right of the missing word) to predict the appropriate word to fill in the gaps. BERT-based Models: BERT is a pre-trained transformer model designed for natural language understanding tasks, including text completion, where certain words are missing. It excels at understanding context and relationships between words in a sentence, making it ideal for suggesting potential words to fill in missing text. Why Option D is Correct: Contextual Understanding: BERT uses its bidirectional training to understand the context around missing words, making it highly accurate in suggesting suitable replacements. Text Completion Capability: BERT's architecture is explicitly designed for tasks like masked language modeling, where certain words in a text are masked (or missing), and the model predicts the missing words. Why Other Options are Incorrect: A. Topic modeling: Focuses on identifying topics in a text corpus, not on predicting missing words. B. Clustering models: Group similar data points together, which is not suitable for predicting missing text. C. Prescriptive ML models: Focus on providing recommendations based on data analysis, not on natural language processing tasks like filling in missing text.
</details>

---

### Question 43
`2.2 GenAI Capabilities, Limitations & Business Value Metrics` `High Frequency`

A company is building a mobile app for users who have a visual impairment. The app must be able to hear what users say and provide voice responses. Which solution will meet these requirements?

- [ ] A) Use a deep learning neural network to perform speech recognition.
- [ ] B) Build ML models to search for patterns in numeric data.
- [ ] C) Use generative AI summarization to generate human-like text.
- [ ] D) Build custom models for image classification and recognition.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 2.2 GenAI Capabilities, Limitations & Business Value Metrics
- **Explanation:** Explanation: The mobile app for users with visual impairment needs to hear user speech and provide voice responses, requiring speech-to-text (speech recognition) and text-to-speech capabilities. Deep learning neural networks are widely used for speech recognition tasks, as they can effectively process and transcribe spoken language. AWS services like Amazon Transcribe, which uses deep learning for speech recognition, can fulfill this requirement by converting user speech to text, and Amazon Polly can generate voice responses. Exact Extract from AWS AI Documents: From the AWS Documentation on Amazon Transcribe: "Amazon Transcribe uses deep learning neural networks to perform automatic speech recognition (ASR), converting spoken language into text with high accuracy. This is ideal for applications requiring voice input, such as accessibility features for visually impaired users." (Source: Amazon Transcribe Developer Guide, Introduction to Amazon Transcribe) Detailed Option A: Use a deep learning neural network to perform speech recognition. This is the correct answer. Deep learning neural networks are the foundation of modern speech recognition systems, as used in AWS services like Amazon Transcribe. They enable the app to hear and transcribe user speech, and a service like Amazon Polly can handle voice responses, meeting the requirements. Option B: Build ML models to search for patterns in numeric data. This option is irrelevant, as the task involves processing speech (audio data) and generating voice responses, not analyzing numeric data patterns. Option C: Use generative AI summarization to generate human-like text. Generative AI summarization focuses on summarizing text, not processing speech or generating voice responses. This option does not address the core requirement of speech recognition. Option D: Build custom models for image classification and recognition. Image classification and recognition are unrelated to processing speech or generating voice responses, making this option incorrect for an app focused on audio interaction. Reference: Amazon Transcribe Developer Guide: Introduction to Amazon Transcribe ( Amazon Polly Developer Guide: Text-to-Speech Overview ( AWS AI Practitioner Learning Path: Module on Speech Recognition and Synthesis
</details>

---

### Question 44
`2.3 AWS GenAI Infrastructure, Services & Cost Tradeoffs` `High Frequency`

A company is developing an editorial assistant application that uses generative AI. During the pilot phase, usage is low and application performance is not a concern. The company cannot predict application usage after the application is fully deployed and wants to minimize application costs.Which solution will meet these requirements?

- [ ] A) Use GPU-powered Amazon EC2 instances.
- [ ] B) Use Amazon Bedrock with Provisioned Throughput.
- [ ] C) Use Amazon Bedrock with On-Demand Throughput.
- [ ] D) Use Amazon SageMaker JumpStart.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 2.3 AWS GenAI Infrastructure, Services & Cost Tradeoffs
- **Explanation:** The correct answer is C because Amazon Bedrock with On-Demand Throughput is designed for variable or unpredictable workloads. It allows you to pay only for what you use, which is ideal for early-stage or pilot-phase generative AI applications. From AWS documentation: " On-Demand Throughput in Amazon Bedrock provides flexibility and cost-efficiency for unpredictable or low-volume generative AI applications. You are charged based on the number of input/output tokens processed, with no need to provision dedicated capacity. " Explanation of other options: A. Using GPU-powered EC2 instances requires managing infrastructure and is generally more expensive, especially for inconsistent usage. B. Provisioned Throughput is best suited for predictable, high-volume production workloads where guaranteed throughput is needed. D. SageMaker JumpStart is for training and deploying ML models, not for efficient inference of foundation models. Referenced AWS AI/ML Documents and Study Guides: Amazon Bedrock Pricing and Throughput Models AWS Generative AI Best Practices – Cost Optimization AWS ML Specialty Guide – Bedrock Deployment Models
</details>

---

### Question 45
`2.3 AWS GenAI Infrastructure, Services & Cost Tradeoffs` `High Frequency`

A company needs to build its own large language model (LLM) based on only the company's private data. The company is concerned about the environmental effect of the training process. Which Amazon EC2 instance type has the LEAST environmental effect when training LLMs?

- [ ] A) Amazon EC2 C series
- [ ] B) Amazon EC2 G series
- [ ] C) Amazon EC2 P series
- [ ] D) Amazon EC2 Trn series

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `D`
- **Topic:** 2.3 AWS GenAI Infrastructure, Services & Cost Tradeoffs
- **Explanation:** Explanation: The Amazon EC2 Trn series (Trainium) instances are designed for high-performance, cost-effective machine learning training while being energy-efficient. AWS Trainium-powered instances are optimized for deep learning models and have been developed to minimize environmental impact by maximizing energy efficiency. Option D (Correct): "Amazon EC2 Trn series": This is the correct answer because the Trn series is purpose-built for training deep learning models with lower energy consumption, which aligns with the company's concern about environmental effects. Option A: "Amazon EC2 C series" is incorrect because it is intended for compute-intensive tasks but not specifically optimized for ML training with environmental considerations. Option B: "Amazon EC2 G series" (Graphics Processing Unit instances) is optimized for graphics- intensive applications but does not focus on minimizing environmental impact for training. Option C: "Amazon EC2 P series" is designed for ML training but does not offer the same level of energy efficiency as the Trn series. AWS AI Practitioner Reference: AWS Trainium Overview: AWS promotes Trainium instances as their most energy-efficient and cost-effective solution for ML model training.
</details>

---

### Question 46
`2.3 AWS GenAI Infrastructure, Services & Cost Tradeoffs` `High Frequency`

A company wants to create an application by using Amazon Bedrock. The company has a limited budget and prefers flexibility without long-term commitment. Which Amazon Bedrock pricing model meets these requirements?

- [ ] A) On-Demand
- [ ] B) Model customization
- [ ] C) Provisioned Throughput
- [ ] D) Spot Instance

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 2.3 AWS GenAI Infrastructure, Services & Cost Tradeoffs
- **Explanation:** Explanation: Amazon Bedrock offers an on-demand pricing model that provides flexibility without long-term commitments. This model allows companies to pay only for the resources they use, which is ideal for a limited budget and offers flexibility. Option A (Correct): "On-Demand": This is the correct answer because on-demand pricing allows the company to use Amazon Bedrock without any long-term commitments and to manage costs according to their budget. Option B: "Model customization" is a feature, not a pricing model. Option C: "Provisioned Throughput" involves reserving capacity ahead of time, which might not offer the desired flexibility and could lead to higher costs if the capacity is not fully used. Option D: "Spot Instance" is a pricing model for EC2 instances and does not apply to Amazon Bedrock. AWS AI Practitioner Reference: AWS Pricing Models for Flexibility: On-demand pricing is a key AWS model for services that require flexibility and no long-term commitment, ensuring cost-effectiveness for projects with variable usage patterns.
</details>

---

### Question 47
`2.3 AWS GenAI Infrastructure, Services & Cost Tradeoffs` `High Frequency`

A company wants to learn about generative AI applications in an experimental environment.Which solution will meet this requirement MOST cost-effectively?

- [ ] A) Amazon Q Developer
- [ ] B) Amazon SageMaker JumpStart
- [ ] C) Amazon Bedrock PartyRock
- [ ] D) Amazon Q Business

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 2.3 AWS GenAI Infrastructure, Services & Cost Tradeoffs
- **Explanation:** The correct answer is Amazon Bedrock PartyRock, a playground for building and experimenting with generative AI apps in a low-cost, no-code environment. PartyRock is designed for innovation and learning. It enables users to try out prompts, LLM apps, and templates using Amazon Bedrock under a free-tier friendly setup. According to AWS, PartyRock abstracts infrastructure and allows rapid prototyping using models from Bedrock providers. This makes it ideal for early experimentation, especially for non-developers or those not ready to invest in full production pipelines. In contrast, Amazon Q Developer is for software engineering tasks, SageMaker JumpStart focuses on deploying ML models, and Q Business targets enterprise knowledge workers. None of those are as cost-effective and experimental-focused as PartyRock. Referenced AWS AI/ML Documents and Study Guides: Amazon Bedrock Documentation – PartyRock Overview AWS Generative AI Learning Path – Getting Started Tools
</details>

---

### Question 48
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `High Frequency`

What are tokens in the context of generative AI models?

- [ ] A) Tokens are the basic units of input and output that a generative AI model operates on, representing words, subwords, or other linguistic units.
- [ ] B) Tokens are the mathematical representations of words or concepts used in generative AI models.
- [ ] C) Tokens are the pre-trained weights of a generative AI model that are fine-tuned for specific tasks.
- [ ] D) Tokens are the specific prompts or instructions given to a generative AI model to generate output.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** Explanation: Tokens in generative AI models are the smallest units that the model processes, typically representing words, subwords, or characters. They are essential for the model to understand and generate language, breaking down text into manageable parts for processing. Option A (Correct): "Tokens are the basic units of input and output that a generative AI model operates on, representing words, subwords, or other linguistic units": This is the correct definition of tokens in the context of generative AI models. Option B: "Mathematical representations of words" describes embeddings, not tokens. Option C: "Pre-trained weights of a model" refers to the parameters of a model, not tokens. Option D: "Prompts or instructions given to a model" refers to the queries or commands provided to a model, not tokens. AWS AI Practitioner Reference: Understanding Tokens in NLP: AWS provides detailed explanations of how tokens are used in natural language processing tasks by AI models, such as in Amazon Comprehend and other AWS AI services.
</details>

---

### Question 49
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `High Frequency`

Which option is a benefit of using Infrastructure as Code (IaC) in Machine Learning Operations (MLOps)?

- [ ] A) IaC eliminates the need for hyperparameter tuning
- [ ] B) IaC always provisions powerful compute instances, contributing to the training of more accurate models
- [ ] C) IaC streamlines the deployment of scalable and consistent ML workloads in cloud environments
- [ ] D) IaC minimizes overall expenses by deploying only low-cost instances

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** IaC allows infrastructure to be defined, versioned, and automated in code, enabling repeatable and consistent provisioning of ML environments across development, testing, and production stages, which directly supports the MLOps principles of scalable systems and repeatable processes. Hyperparameter tuning is a model optimization activity that adjusts parameters such as learning rate and batch size during training to improve model performance; it is entirely separate from infrastructure provisioning, so IaC cannot eliminate it. IaC does not inherently provision powerful or low-cost instances, as it simply provisions whatever resources are defined in the configuration code; the choice of instance type and cost profile is determined by the engineer writing the template, not by IaC itself.
</details>

---

### Question 50
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `High Frequency`

Which term describes the numerical representations of real-world objects and concepts that AI and natural language processing (NLP) models use to improve understanding of textual information?

- [ ] A) Embeddings
- [ ] B) Tokens
- [ ] C) Models
- [ ] D) Binaries

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** Embeddings are numerical representations of objects (such as words, sentences, or documents) that capture the objects ' semantic meanings in a form that AI and NLP models can easily understand. These representations help models improve their understanding of textual information by representing concepts in a continuous vector space. Option A (Correct): " Embeddings " : This is the correct term, as embeddings provide a way for models to learn relationships between different objects in their input space, improving their understanding and processing capabilities. Option B: " Tokens " are pieces of text used in processing, but they do not capture semantic meanings like embeddings do. Option C: " Models " are the algorithms that use embeddings and other inputs, not the representations themselves. Option D: " Binaries " refer to data represented in binary form, which is unrelated to the concept of embeddings. AWS AI Practitioner References: Understanding Embeddings in AI and NLP: AWS provides resources and tools, like Amazon SageMaker, that utilize embeddings to represent data in formats suitable for machine learning models.
</details>

---

### Question 51
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `High Frequency`

Which type of AI model makes numeric predictions?

- [ ] A) Diffusion
- [ ] B) Regression
- [ ] C) Transformer
- [ ] D) Multi-modal

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** The correct answer is regression. In machine learning, regression models are designed to predict continuous numerical values based on input features. Common use cases include predicting house prices, sales forecasting, temperature trends, or medical risk scores. According to AWS SageMaker documentation, regression tasks fall under supervised learning where the output is a real-valued number rather than a class label. For instance, linear regression is one of the most commonly used models for predicting a single continuous output. By contrast, diffusion models are typically used in generative image tasks, transformers are architectures (not specific to numeric output), and multi-modal models process various data types like text, images, and audio. Only regression models are purpose-built for making precise numeric predictions, which aligns with AWS best practices when the output is a quantity, not a category. Referenced AWS AI/ML Documents and Study Guides: AWS Machine Learning Specialty Guide – Regression Models Amazon SageMaker Built-in Algorithms – Linear Learner (Regression and Classification)
</details>

---

### Question 52
`2.2 GenAI Capabilities, Limitations & Business Value Metrics` `High Frequency`

A pharmaceutical company wants to analyze user reviews of new medications and provide a concise overview for each medication. Which solution meets these requirements?

- [ ] A) Create a time-series forecasting model to analyze the medication reviews by using Amazon Personalize.
- [ ] B) Create medication review summaries by using Amazon Bedrock large language models (LLMs).
- [ ] C) Create a classification model that categorizes medications into different groups by using Amazon SageMaker.
- [ ] D) Create medication review summaries by using Amazon Rekognition.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 2.2 GenAI Capabilities, Limitations & Business Value Metrics
- **Explanation:** Amazon Bedrock provides access to a variety of large language models (LLMs), which are well-suited for tasks such as text summarization. By using LLMs, the pharmaceutical company can automatically generate concise and coherent summaries of user reviews for each medication. These models are designed to understand and process large amounts of text, making them ideal for summarizing user reviews in a clear and efficient manner. Amazon Bedrock allows the company to utilize LLMs that can generate summaries, which is exactly what is needed in this case.
</details>

---

### Question 53
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `High Frequency`

A financial company uses a generative AI model to assign credit limits to new customers. The company wants to make the decision-making process of the model more transparent to its customers. Which solution meets these requirements?

- [ ] A) Use a rule-based system instead of an ML model.
- [ ] B) Apply explainable AI techniques to show customers which factors influenced the model’s decision.
- [ ] C) Develop an interactive UI for customers and provide clear technical explanations about the system.
- [ ] D) Increase the accuracy of the model to reduce the need for transparency.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** Applying explainable AI techniques surfaces the specific factors that influenced each credit-limit decision, making the generative AI model's reasoning transparent to customers. Replacing the model with a rule-based system changes the approach instead of explaining the model. An interactive UI with detailed technical explanations does not necessarily reveal which factors drove a decision. Increasing accuracy improves predictions but does not make the decision process transparent.
</details>

---

### Question 54
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `High Frequency`

An AI practitioner wants to generate more diverse and more creative outputs from a large language model (LLM). How should the AI practitioner adjust the inference parameter?

- [ ] A) Increase the temperature value.
- [ ] B) Decrease the Top K value.
- [ ] C) Increase the response length.
- [ ] D) Decrease the prompt length.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** Raising the temperature flattens the model's probability distribution and increases the chance of selecting less-likely tokens, which produces more varied and creative responses. Decreasing the Top K value narrows the candidate tokens and makes output more focused, not more diverse. Increasing the response length only makes output longer. Decreasing the prompt length reduces context and does not increase creativity.
</details>

---

### Question 55
`2.2 GenAI Capabilities, Limitations & Business Value Metrics` `High Frequency`

A company uses Amazon Bedrock to implement a generative AI assistant on a website. The AI assistant helps customers with product recommendations and purchasing decisions. The company wants to measure the direct impact of the AI assistant on sales performance.

- [ ] A) The conversion rate of customers who purchase products after AI assistant interactions
- [ ] B) The number of customer interactions with the AI assistant
- [ ] C) Sentiment analysis scores from customer feedback after AI assistant interactions
- [ ] D) Natural language understanding accuracy rates

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 2.2 GenAI Capabilities, Limitations & Business Value Metrics
- **Explanation:** The most direct business KPI for sales performance is conversion rate (percentage of users who purchase after AI assistant interaction). Number of interactions (B) shows engagement, not sales impact. Sentiment analysis (C) shows customer satisfaction but not revenue impact. NLU accuracy (D) is a technical metric, not a business outcome. ???? Reference: AWS Generative AI Use Cases – Measuring Business Value
</details>

---

### Question 56
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `High Frequency`

A company uses Amazon SageMaker for its ML pipeline in a production environment. The company has large input data sizes up to 1 GB and processing times up to 1 hour. The company needs near real-time latency. Which SageMaker inference option meets these requirements?

- [ ] A) Real-time inference
- [ ] B) Serverless inference
- [ ] C) Asynchronous inference
- [ ] D) Batch transform

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** [-] Salmariaz 3 points 11 months ago Selected Answer: C A) Real-Time (not correct)– Immediate response & best for chatbots, fraud detection, live recommendations. B) Serverless Inference (not correct)– Real-time without managing servers & scales automatically for low/unpredictable traffic. C) Asynchronous (correct) – Queued requests & best for heavy or varia
</details>

---

### Question 57
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `High Frequency`

A hospital wants to use a generative AI solution with speech-to-text functionality to help improve employee skills in dictating clinical notes. Which AWS service meets these requirements?

- [ ] A) Amazon Q Developer
- [ ] B) Amazon Polly
- [ ] C) Amazon Rekognition
- [ ] D) AWS HealthScribe

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `D`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** AWS HealthScribe provides speech-to-text and medical documentation generation, specifically designed for healthcare applications. Amazon Polly is text-to-speech, not speech-to-text. Amazon Rekognition is computer vision. Amazon Q Developer is a generative AI assistant for developers, not healthcare. ???? Reference: AWS Documentation – AWS HealthScribe
</details>

---

### Question 58
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `High Frequency`

A company wants to keep its foundation model (FM) relevant by using the most recent data. The company wants to implement a model training strategy that includes regular updates to the FM.Which solution meets these requirements?

- [ ] A) Batch learning
- [ ] B) Continuous pre-training
- [ ] C) Static training
- [ ] D) Latent training

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** Continuous pre-training keeps a foundation model “always learning” by periodically (or even continuously) ingesting the latest data and updating its weights. This approach ensures the model stays current without having to start training from scratch every time new data arrives, unlike static or strictly batch-oriented methods.
</details>

---

### Question 59
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `High Frequency`

Which technique breaks a complex task into smaller subtasks that are sent sequentially to a large language model (LLM)?

- [ ] A) One-shot prompting
- [ ] B) Prompt chaining
- [ ] C) Tree of thoughts
- [ ] D) Retrieval Augmented Generation (RAG)

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** Prompt chaining involves breaking a complex task into smaller, manageable subtasks and passing them sequentially to a large language model. Each step builds upon the previous one, enabling more structured reasoning and improved task execution.
</details>

---

### Question 60
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `High Frequency`

In which stage of the generative AI model lifecycle are tests performed to examine the model's accuracy?

- [ ] A) Deployment
- [ ] B) Data selection
- [ ] C) Fine-tuning
- [ ] D) Evaluation

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `D`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** The evaluation stage is when you run tests and benchmarks, such as accuracy, precision, and other performance metrics, to measure how well the generative AI model performs on hold-out or validation data before moving on to deployment.
</details>

---

### Question 61
`2.3 AWS GenAI Infrastructure, Services & Cost Tradeoffs` `High Frequency`

A company uses an Amazon Bedrock foundation model (FM) to summarize documents for an internal use case. The company trained a custom model in Amazon Bedrock to improve the quality of the model’s summarizations. The company needs a solution to use the customized model on Amazon Bedrock.Which solution will meet this requirement?

- [ ] A) Purchase Provisioned Throughput for the custom model.
- [ ] B) Deploy the custom model in an Amazon SageMaker AI endpoint for real-time inference.
- [ ] C) Register the model with the Amazon SageMaker Model Registry.
- [ ] D) Update the approval status of the model version to Approved.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 2.3 AWS GenAI Infrastructure, Services & Cost Tradeoffs
- **Explanation:** Comprehensive and Detailed Explanation From Exact AWS AI documents: When a foundation model is customized directly in Amazon Bedrock, the correct way to use the customized model for inference is to purchase Provisioned Throughput. Provisioned Throughput: Enables consistent performance and predictable latency Allows production use of customized Bedrock models Is the required deployment mechanism for custom FMs in Bedrock Why the other options are incorrect: SageMaker endpoints (B) are not used for Bedrock-native custom models. Model Registry (C) applies to SageMaker models. Approval status (D) does not deploy or enable usage. AWS AI document references: Amazon Bedrock Custom Model Deployment Provisioned Throughput for Foundation Models Using Customized Models in Amazon Bedrock
</details>

---

### Question 62
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `High Frequency`

What is the main difference between batch inferencing and real-time inferencing?

- [ ] A) Batch inferencing is always more accurate
- [ ] B) Real-time inferencing can only be done on small datasets
- [ ] C) Batch inferencing processes multiple inputs at once, while real-time inferencing processes individual inputs as they arrive
- [ ] D) Real-time inferencing is always faster than batch inferencing

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** Batch inferencing collects multiple inputs and processes them together in a single job, making it well suited for non-time-sensitive workloads where throughput and efficiency are the priority. Real-time inferencing processes each input individually as it arrives and returns a prediction immediately, making it suitable for applications that require instant responses such as fraud detection or content moderation. Batch inferencing is not always more accurate than real-time inferencing because accuracy is a property of the model and its training data, not of the inferencing method used to serve predictions. Real-time inferencing is not limited to small datasets as it processes individual inputs on demand regardless of the overall size of the data being served. Real-time inferencing is not always faster than batch inferencing because while it offers lower latency per individual request, batch inferencing can achieve higher overall throughput by processing many inputs simultaneously.
</details>

---

### Question 63
`2.3 AWS GenAI Infrastructure, Services & Cost Tradeoffs` `High Frequency`

Which AWS service or feature can help an AI development team quickly deploy and consume a foundation model (FM) within the team's VPC?

- [ ] A) Amazon Personalize
- [ ] B) Amazon SageMaker JumpStart
- [ ] C) PartyRock, an Amazon Bedrock Playground
- [ ] D) Amazon SageMaker endpoints

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 2.3 AWS GenAI Infrastructure, Services & Cost Tradeoffs
- **Explanation:** Explanation: Amazon SageMaker JumpStart is the correct service for quickly deploying and consuming a foundation model (FM) within a team's VPC. Amazon SageMaker JumpStart: Provides access to a wide range of pre-trained models and solutions that can be easily deployed and consumed within a VPC. Designed to simplify and accelerate the deployment of machine learning models, including foundation models. Why Option B is Correct: Rapid Deployment: JumpStart allows for quick deployment of models with minimal configuration, directly within a secure VPC environment. Ease of Use: Provides a user-friendly interface to select and deploy models, reducing the time to value. Why Other Options are Incorrect: A. Amazon Personalize: Focuses on creating personalized recommendations, not deploying foundation models. C. PartyRock: Not a recognized AWS service. D. Amazon SageMaker endpoints: Endpoints are for deploying specific models, not a feature for quickly starting with pre-trained foundation models.
</details>

---

### Question 64
`2.2 GenAI Capabilities, Limitations & Business Value Metrics` `High Frequency`

A company wants to use large language models (LLMs) to produce code from natural language code comments. Which LLM feature meets these requirements?

- [ ] A) Text summarization
- [ ] B) Text generation
- [ ] C) Text completion
- [ ] D) Text classification

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 2.2 GenAI Capabilities, Limitations & Business Value Metrics
- **Explanation:** Kaushal1987 1 point 5 months ago Selected Answer: B The requirement is to generate code from natural language comments, which means: Input: Natural language (code comments) Output: Newly created text (code) This is a classic text generation task where the model: Produces entirely new content based on input instructions Translates human descriptions | Aamee 2 points 6 months ago Selected Answer: C Correct ans. is C. Text Completion! Why the others are incorrect: A. Text summarization: Condenses content into shorter summaries. B. Text generation: Too broad; while technically related, “text completion” is the more precise feature for generating code from prompts/comments. D. Text classification: A
</details>

---

### Question 65
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `High Frequency`

What is a key advantage of using pre-trained models?

- [ ] A) They always outperform custom-built models
- [ ] B) They are guaranteed to be more accurate for every task
- [ ] C) They can be used straight away without providing your own training data
- [ ] D) They remove the need to fine-tune for specialized tasks

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** A pre-trained model has already been trained on a large dataset, so it can be applied straight away for inference without the user supplying their own training data, which saves the time, data, and effort of building a model from scratch and is its main advantage. Claiming a pre-trained model always outperforms custom-built models or is guaranteed to be more accurate for every task are both overclaims, because a model built or fine-tuned for a specific task can easily beat a general pre-trained model. Saying it removes the need to fine-tune for specialized tasks is also false, since pre-trained models frequently must be fine-tuned to perform well on domain-specific work.
</details>

---

### Question 66
`2.2 GenAI Capabilities, Limitations & Business Value Metrics` `High Frequency`

A company wants to extract key insights from large policy documents to increase employee efficiency. Which generative AI strategy meets this requirement?

- [ ] A) Regression
- [ ] B) Clustering
- [ ] C) Summarization
- [ ] D) Classification

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 2.2 GenAI Capabilities, Limitations & Business Value Metrics
- **Explanation:** A: Incorrect. Does not fulfill the core requirement: Identify text summarization as the appropriate generative AI task for extracting key insights from lengthy documents. | B: Incorrect. Does not fulfill the core requirement: Identify text summarization as the appropriate generative AI task for extracting key insights from lengthy documents. | C: Correct. Aligns with exam competency: Identify text summarization as the appropriate generative AI task for extracting key insights from lengthy documents. | D: Incorrect. Does not fulfill the core requirement: Identify text summarization as the appropriate generative AI task for extracting key insights from lengthy documents.
</details>

---

### Question 67
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `High Frequency`

A company has developed an ML model to predict real estate sale prices. The company wants to deploy the model to make predictions without managing servers or infrastructure. Which solution meets these requirements?

- [ ] A) Deploy the model on an Amazon EC2 instance.
- [ ] B) Deploy the model on an Amazon Elastic Kubernetes Service (Amazon EKS) cluster.
- [ ] C) Deploy the model by using Amazon CloudFront with an Amazon S3 integration.
- [ ] D) Deploy the model by using an Amazon SageMaker endpoint.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `D`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** Amazon SageMaker provides a fully managed service for deploying machine learning models at scale without needing to manage servers or infrastructure. When you deploy a model using Amazon SageMaker endpoints, it handles all the infrastructure, scaling, and maintenance aspects. This allows the company to focus solely on making predictions and integrating the model into their application, without worrying about managing servers or clusters. Amazon SageMaker simplifies the deployment of ML models by providing scalable, secure, and serverless endpoints, which are ideal for serving predictions in real-time.
</details>

---

### Question 68
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `High Frequency`

A financial institution trains ML models using data from multiple internal systems. Regulators require the institution to trace every piece of training data back to its original source and demonstrate that the data was collected and processed in compliance with policy. Which practice meets this requirement?

- [ ] A) Data augmentation
- [ ] B) Data lineage tracking
- [ ] C) Data normalization
- [ ] D) Data balancing

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** Data lineage tracking documents the origin, movement, and transformation of data throughout its lifecycle, so the institution can trace every piece of training data back to its source and prove it was handled in compliance with policy, which satisfies the regulatory requirement. Data augmentation creates additional training examples to improve model performance. Data normalization rescales features to a common range. Data balancing adjusts class distributions to reduce bias. None of these provides a traceable record of data origins and transformations for regulatory purposes.
</details>

---

### Question 69
`2.2 GenAI Capabilities, Limitations & Business Value Metrics` `High Frequency`

What is a hallucination in the context of generative AI?

- [ ] A) An error in the training data
- [ ] B) When a model generates plausible-sounding but factually incorrect content
- [ ] C) A visual artifact or distortion that appears in generated images
- [ ] D) A hardware malfunction during inference that corrupts the GPU memory output

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 2.2 GenAI Capabilities, Limitations & Business Value Metrics
- **Explanation:** AI hallucination occurs when a generative model produces outputs that sound confident and plausible but are factually incorrect, fabricated, or not supported by the training data. This is a fundamental challenge with large language models. Mitigation strategies include RAG (grounding responses in real data), guardrails, human review, and temperature tuning. Exam tip: RAG is the primary AWS-recommended technique for reducing hallucinations by grounding responses in verified knowledge sources.
</details>

---

### Question 70
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `High Frequency`

A company needs to monitor the performance of its ML systems by using a highly scalable AWS service. Which AWS service meets these requirements?

- [ ] A) Amazon CloudWatch
- [ ] B) AWS CloudTrail
- [ ] C) AWS Trusted Advisor
- [ ] D) AWS Config

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** Amazon CloudWatch is a highly scalable AWS service designed for monitoring and observability. It provides real-time monitoring of system metrics, including performance data for ML systems, such as resource utilization (CPU, memory, etc.), model inference latency, request counts, and errors. CloudWatch enables users to set up alarms, visualize metrics, and automate actions based on performance thresholds, making it ideal for monitoring the performance of ML systems.
</details>

---

### Question 71
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `High Frequency`

How does top-p (nucleus) sampling differ from temperature-based sampling?

- [ ] A) It samples from the smallest possible set of tokens
- [ ] B) It always produces deterministic output
- [ ] C) It samples only from the set of tokens whose probabilities add up to p
- [ ] D) It works only with specific model architectures

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** Top-p (nucleus) sampling dynamically restricts the candidate tokens to the smallest set whose cumulative probability reaches p and then samples from that set, which adapts the choice of tokens to the probability distribution at each step. It does not fix the token set to the smallest possible size regardless of probabilities. It does not produce deterministic output, since it still samples. It is not limited to specific model architectures.
</details>

---

### Question 72
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `High Frequency`

What is the difference between discriminative and generative AI models?

- [ ] A) Discriminative models are faster than generative models
- [ ] B) Discriminative models are more accurate than generative models
- [ ] C) Discriminative models classify or predict, while generative models create new content
- [ ] D) Discriminative models need more data than generative models

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** Discriminative models learn to classify inputs or predict outcomes, whereas generative models learn to create new content similar to their training data; this is the core distinction between the two. Claims that discriminative models are inherently faster, more accurate, or need more data are not the defining difference and are not generally true; the real distinction is what each type of model produces.
</details>

---

### Question 73
`2.2 GenAI Capabilities, Limitations & Business Value Metrics` `High Frequency`

An AI practitioner is using a large language model (LLM) to create content for marketing campaigns. The generated content sounds plausible and factual but is incorrect. Which problem is the LLM having?

- [ ] A) Data leakage
- [ ] B) Hallucination
- [ ] C) Overfitting
- [ ] D) Underfitting

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 2.2 GenAI Capabilities, Limitations & Business Value Metrics
- **Explanation:** [-] 65703c1 1 point over 1 year ago Selected Answer: B B is the correct answer [-] Jessiii 1 point almost 2 years ago Selected Answer: B B. Hallucination: In the context of large language models (LLMs), hallucination refers to when the model generates content that sounds plausible and coherent but is factually incorrect or misleading. This is a common issue with generative models, where they may p
</details>

---

### Question 74
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `High Frequency`

What is a foundation model in generative AI?

- [ ] A) A model that can only generate text
- [ ] B) A model designed specifically for image generation
- [ ] C) A large, pre-trained model that can be adapted for many tasks
- [ ] D) A model that requires no training data

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** A foundation model is a large model pre-trained on vast amounts of data that can be adapted or fine-tuned for many downstream tasks such as text generation, summarization, and question answering. A foundation model is not limited to text and is not built only for image generation, and it is trained on large amounts of data, so the claim that it needs no training data is incorrect.
</details>

---

### Question 75
`2.3 AWS GenAI Infrastructure, Services & Cost Tradeoffs` `High Frequency`

A social media company wants to prevent users from posting discriminatory content on the company's application. The company wants to use Amazon Bedrock as part of the solution. How can the company use Amazon Bedrock to meet these requirements?

- [ ] A) Give users the ability to interact based on user preferences.
- [ ] B) Block interactions related to predefined topics.
- [ ] C) Restrict user conversations to predefined topics.
- [ ] D) Provide a variety of responses to select from for user engagement.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 2.3 AWS GenAI Infrastructure, Services & Cost Tradeoffs
- **Explanation:** Amazon Bedrock’s built-in content moderation lets you define categories or keywords (e.g., hate speech, discriminatory language) and automatically block or filter any user inputs or outputs that fall under those topics. By configuring Bedrock’s safety filters with your predefined “disallowed” categories, the application will prevent discriminatory content from ever being posted.
</details>

---

### Question 76
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `High Frequency`

What is a primary advantage of using AWS generative AI services to build applications?

- [ ] A) They are always free
- [ ] B) They guarantee 100% accuracy
- [ ] C) They lower the barrier to entry
- [ ] D) They remove the need for any coding

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** AWS generative AI services provide managed infrastructure, pre-trained foundation models, and APIs, which lower the barrier to entry by removing the need to build and train large models from scratch. These services are not always free, they do not guarantee perfect accuracy, and they do not remove the need for any coding; those statements overstate what the services provide.
</details>

---

### Question 77
`2.3 AWS GenAI Infrastructure, Services & Cost Tradeoffs` `High Frequency`

What is the primary benefit of Amazon SageMaker JumpStart?

- [ ] A) It reduces inference costs
- [ ] B) It provides access to pre-trained models and solutions
- [ ] C) It automatically tunes model hyperparameters
- [ ] D) It manages data labeling with a human workforce

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 2.3 AWS GenAI Infrastructure, Services & Cost Tradeoffs
- **Explanation:** Amazon SageMaker JumpStart provides access to pre-trained models, built-in algorithms, and end-to-end solutions, which speeds up the start of machine learning and generative AI projects. Reducing inference cost, hyperparameter tuning, and managed human labeling are handled by other capabilities, such as SageMaker Automatic Model Tuning and SageMaker Ground Truth Plus.
</details>

---

### Question 78
`2.2 GenAI Capabilities, Limitations & Business Value Metrics` `High Frequency`

Which of the following is a potential disadvantage of generative AI solutions?

- [ ] A) Adaptability
- [ ] B) Responsiveness
- [ ] C) Inaccuracy
- [ ] D) Simplicity

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 2.2 GenAI Capabilities, Limitations & Business Value Metrics
- **Explanation:** Inaccuracy is a known disadvantage of generative AI, which can produce incorrect, biased, or fabricated information that requires validation and human oversight. Adaptability and responsiveness are advantages of generative AI, and simplicity is not a disadvantage. None of these represents a drawback of generative AI solutions.
</details>

---

### Question 79
`2.2 GenAI Capabilities, Limitations & Business Value Metrics` `High Frequency`

What is a primary advantage of the adaptability of generative AI?

- [ ] A) It can work only with structured data
- [ ] B) It always produces perfect results
- [ ] C) It can handle a wide range of tasks and domains
- [ ] D) It removes the need for any human oversight

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 2.2 GenAI Capabilities, Limitations & Business Value Metrics
- **Explanation:** Adaptability means a generative model can be applied to a wide range of tasks and domains, which is its key advantage. Generative AI is not limited to structured data, it does not always produce perfect results, and it does not remove the need for human oversight; these claims misstate its capabilities.
</details>

---

### Question 80
`2.3 AWS GenAI Infrastructure, Services & Cost Tradeoffs` `High Frequency`

A company uses a foundation model (FM) from Amazon Bedrock for an AI search tool. The company wants to fine-tune the model to be more accurate by using the company's data. Which strategy will successfully fine-tune the model?

- [ ] A) Provide labeled data with the prompt field and the completion field.
- [ ] B) Prepare the training dataset by creating a .txt file that contains multiple lines in .csv format.
- [ ] C) Purchase Provisioned Throughput for Amazon Bedrock.
- [ ] D) Train the model on journals and textbooks.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 2.3 AWS GenAI Infrastructure, Services & Cost Tradeoffs
- **Explanation:** Fine-tuning a foundation model involves training it with labeled data that contains both input prompts and corresponding expected completions to adjust the model’s behavior to fit the company’s needs. The other options are not directly related to the fine-tuning process using specific labeled data.
</details>

---

### Question 81
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `High Frequency`

A company wants to control employee access to publicly available foundation models (FMs). Which solution meets these requirements?

- [ ] A) Analyze cost and usage reports in AWS Cost Explorer.
- [ ] B) Download AWS security and compliance documents from AWS Artifact.
- [ ] C) Configure Amazon SageMaker JumpStart to restrict discoverable FMs.
- [ ] D) Build a hybrid search solution by using Amazon OpenSearch Service.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** SageMaker JumpStart lets you curate which publicly available foundation models appear in your account’s model catalog. By using JumpStart’s model catalog settings (in combination with IAM), you can prevent employees from discovering or deploying any FMs you haven’t explicitly allowed.
</details>

---

### Question 82
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `High Frequency`

What is a token in the context of generative AI?

- [ ] A) A security feature
- [ ] B) A type of neural network
- [ ] C) A unit of text processed by the model
- [ ] D) A model evaluation metric

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** A token is the basic unit of text, such as a word or sub-word, that a model processes and generates, which is what the term refers to. A token is not a security feature, not a type of neural network, and not a model evaluation metric; those describe unrelated concepts.
</details>

---

### Question 83
`2.3 AWS GenAI Infrastructure, Services & Cost Tradeoffs` `High Frequency`

A financial institution is using Amazon Bedrock to develop an AI application. The application is hosted in a VPC. To meet regulatory compliance standards, the VPC is not allowed access to any internet traffic. Which AWS service or feature will meet these requirements?

- [ ] A) AWS PrivateLink
- [ ] B) Amazon Macie
- [ ] C) Amazon CloudFront
- [ ] D) Internet gateway

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 2.3 AWS GenAI Infrastructure, Services & Cost Tradeoffs
- **Explanation:** AWS PrivateLink allows secure, private connectivity between VPCs and AWS services without needing internet access, making it suitable for meeting regulatory compliance standards. The other options either do not provide private connectivity or require internet access.
</details>

---

### Question 84
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `High Frequency`

A company wants to build a generative AI application by using Amazon Bedrock and needs to choose a foundation model (FM). The company wants to know how much information can fit into one prompt. Which consideration will inform the company's decision?

- [ ] A) Temperature
- [ ] B) Context window
- [ ] C) Batch size
- [ ] D) Model size

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** The context window determines how much information can fit into a single prompt. It specifies the number of tokens the foundation model can process at once, affecting the length of input that can be provided. The other options do not directly relate to prompt size.
</details>

---

### Question 85
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `High Frequency`

Which option is a use case for generative AI models?

- [ ] A) Improving network security by using intrusion detection systems
- [ ] B) Creating photorealistic images from text descriptions for digital marketing
- [ ] C) Enhancing database performance by using optimized indexing
- [ ] D) Analyzing financial data to forecast stock market trends

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** Generative AI models are used to create new content, such as photorealistic images from text descriptions, which is useful for digital marketing. The other options involve tasks better suited for analytical or detection systems rather than generative models.
</details>

---

### Question 86
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `High Frequency`

A financial company is using ML to help with some of the company's tasks. Which option is a use of generative AI models?

- [ ] A) Summarizing customer complaints
- [ ] B) Classifying customers based on product usage
- [ ] C) Segmenting customers based on type of investments
- [ ] D) Forecasting revenue for certain products

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** Generative AI models are designed to generate new content such as text, images, or audio. Summarizing customer complaints involves generating concise versions of longer texts, which is a task well-suited for generative AI models like large language models.
</details>

---

### Question 87
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `High Frequency`

A company wants to make a chatbot to help customers. The chatbot will help solve technical problems without human intervention. The company chose a foundation model (FM) for the chatbot. The chatbot needs to produce responses that adhere to company tone. Which solution meets these requirements?

- [ ] A) Set a low limit on the number of tokens the FM can produce.
- [ ] B) Use batch inferencing to process detailed responses.
- [ ] C) Experiment and refine the prompt until the FM produces the desired responses.
- [ ] D) Define a higher number for the temperature parameter.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** Experimenting and refining the prompt allows you to guide the FM to produce responses that align with the company's desired tone. This approach helps to shape the behavior of the chatbot. The other options do not directly ensure adherence to company tone.
</details>

---

### Question 88
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `High Frequency`

A company is building a contact center application and wants to gain insights from customer conversations. The company wants to analyze and extract key information from the audio of the customer calls. Which solution meets these requirements?

- [ ] A) Build a conversational chatbot by using Amazon Lex.
- [ ] B) Transcribe call recordings by using Amazon Transcribe.
- [ ] C) Extract information from call recordings by using Amazon SageMaker Model Monitor.
- [ ] D) Create classification labels by using Amazon Comprehend.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** Amazon Transcribe converts audio recordings into text, which allows for further analysis and extraction of key information from customer conversations. The other options do not directly handle audio transcription or extraction of information from audio.
</details>

---

### Question 89
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `High Frequency`

A security company is using Amazon Bedrock to run foundation models (FMs). The company wants to ensure that only authorized users invoke the models. The company needs to identify any unauthorized access attempts to set appropriate AWS Identity and Access Management (IAM) policies and roles for future iterations of the FMs. Which AWS service should the company use to identify unauthorized users that are trying to access Amazon Bedrock?

- [ ] A) AWS Audit Manager
- [ ] B) AWS CloudTrail
- [ ] C) Amazon Fraud Detector
- [ ] D) AWS Trusted Advisor

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** AWS CloudTrail records API activity and provides a log of access attempts, which helps identify unauthorized users trying to access Amazon Bedrock. The other services are not specifically used for tracking unauthorized access attempts in this context.
</details>

---

### Question 90
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `High Frequency`

A company wants to use AI to protect its application from threats. The AI solution needs to check if an IP address is from a suspicious source. Which solution meets these requirements?

- [ ] A) Build a speech recognition system.
- [ ] B) Create a natural language processing (NLP) named entity recognition system.
- [ ] C) Develop an anomaly detection system.
- [ ] D) Create a fraud forecasting system.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** An anomaly detection system can identify suspicious behavior, such as IP addresses that deviate from expected patterns, which helps in protecting the application from threats. The other options are not designed for detecting suspicious IP addresses.
</details>

---

### Question 91
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `High Frequency`

A company is building a generative AI application on AWS. The application will help improve reading comprehension for students. The application must give students the ability to add illustrations to stories. Which solution will meet this requirement?

- [ ] A) Use Amazon Bedrock Stable Diffusion 3.5 Large to generate images based on text inputs.
- [ ] B) Use Amazon Polly to create an audiobook based on story texts.
- [ ] C) Use Amazon Rekognition to analyze image contents and detect text attributes.
- [ ] D) Create a standard prompt template. Use Amazon Q Business to illustrate stories.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** Amazon Bedrock Stable Diffusion 3.5 Large is a generative AI model designed to create high-quality images from text prompts, allowing students to add custom illustrations to their stories and enhancing reading comprehension through visual aids.
</details>

---

### Question 92
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `High Frequency`

A retail company wants to build an ML model to recommend products to customers. The company wants to build the model based on responsible practices. Which practice should the company apply when collecting data to decrease model bias?

- [ ] A) Use data from
- [ ] B) Collect data from customers
- [ ] C) Ensure that the data is
- [ ] D) Ensure that the data is from a

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** By gathering training data that reflects the full spectrum of your customer population - across demographics, behaviors, and preferences - you reduce skew toward any one subgroup and help the recommender treat all users equitably.
</details>

---

### Question 93
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `High Frequency`

What is tokenization used for in natural language processing (NLP)?

- [ ] A) To encrypt text data
- [ ] B) To compress text files
- [ ] C) To break text into smaller units for processing
- [ ] D) To translate text between languages

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** Tokenization is the process of dividing text into smaller units, such as words, subwords, or characters, which can then be analyzed or processed by NLP models. It is a foundational step in preparing text data for machine learning.
</details>

---

### Question 94
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `High Frequency`

A company is analyzing financial transaction records. The company categorizes the records as either personal or business. The company inserts the categories into the transaction records. Which data preparation step does this describe?

- [ ] A) Data encoding
- [ ] B) Data labeling
- [ ] C) Data normalization
- [ ] D) Data balancing

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** Assigning categories such as "personal" or "business" to financial transaction records is an example of data labeling, where each data point is tagged with a specific label for use in machine learning or data analysis tasks.
</details>

---

### Question 95
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `High Frequency`

A company is training a foundation model (FM). The company wants to increase the accuracy of the model up to a specific acceptance level. Which solution will meet these requirements?

- [ ] A) Decrease the batch size.
- [ ] B) Increase the epochs.
- [ ] C) Decrease the epochs.
- [ ] D) Increase the temperature parameter.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** Increasing the number of epochs allows the model to train for more iterations, improving its accuracy until the model reaches an optimal level. The other options are either less effective or unrelated to improving accuracy.
</details>

---

### Question 96
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `High Frequency`

A financial company wants to build workflows for human review of ML predictions. The company wants to define confidence thresholds for its use case and adjust the thresholds over time. Which AWS service meets these requirements?

- [ ] A) Amazon Personalize
- [ ] B) Amazon Augmented AI (Amazon A2I)
- [ ] C) Amazon Inspector
- [ ] D) AWS Audit Manager

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** Amazon Augmented AI (Amazon A2I) enables you to build workflows for human review of machine learning predictions, allowing you to define and adjust confidence thresholds for when human intervention is required.
</details>

---

### Question 97
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `High Frequency`

A company needs to select a generative AI model to build an application. The application must provide responses to users in real time. Which model characteristic should the company consider to meet these requirements?

- [ ] A) Model complexity
- [ ] B) Innovation speed
- [ ] C) Inference speed
- [ ] D) Training time

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** For real-time applications, the model’s inference speed - ability to generate responses with low latency - is the critical characteristic to ensure users receive answers promptly.
</details>

---

### Question 98
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `High Frequency`

Which term refers to the Instructions given to foundation models (FMs) so that the FMs provide a more accurate response to a question?

- [ ] A) Prompt
- [ ] B) Direction
- [ ] C) Dialog
- [ ] D) Translation

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** A prompt is the input instruction or query you provide to a foundation model to guide its response, ensuring the model understands the task and delivers a more accurate answer.
</details>

---

### Question 99
`2.3 AWS GenAI Infrastructure, Services & Cost Tradeoffs` `High Frequency`

A company has signed up for Amazon Bedrock access to build applications. The company wants to restrict employee access to specific models available on Amazon Bedrock. Which solution meets these requirements?

- [ ] A) Use AWS Identity and Access Management (IAM) policies to restrict model access.
- [ ] B) Use AWS Security Token Service (AWS STS) to generate temporary credentials for model use.
- [ ] C) Use AWS Identity and Access Management (IAM) service roles to restrict model subscription.
- [ ] D) Use Amazon Inspector to monitor model access.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 2.3 AWS GenAI Infrastructure, Services & Cost Tradeoffs
- **Explanation:** [-] Aamee 1 point 6 months ago Selected Answer: A IAM policies is the standard AWS mechanism for restricting access to Amazon Bedrock resources. [-] psyll0n 1 p
</details>

---

### Question 100
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `High Frequency`

13. What does an F1 score measure in the context of foundation model (FM) performance?

- [ ] A) {"correct": true, "label": "A", "text": "Model precision and recall"}
- [ ] B) {"correct": false, "label": "B", "text": "Model speed in generating responses"}
- [ ] C) {"correct": false, "label": "C", "text": "Financial cost of operating the model"}
- [ ] D) {"correct": false, "label": "D", "text": "Energy efficiency of the model's computations"}

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** Explanation: The F1 score is a metric used to evaluate the performance of a classification model by considering both precision and recall. Precision measures the accuracy of positive predictions (i.e., the proportion of true positive predictions among all positive predictions made by the model), while recall measures the model's ability to identify all relevant positive instances (i.e., the proportion of true positive predictions among all actual positive instances). The F1 score is the harmonic mean of precision and recall, providing a single metric that balances both concerns. This is particularly useful when dealing with imbalanced datasets or when the cost of false positives and false negatives is significant. Options B, C, and D pertain to other aspects of model performance but are not related to the F1 score. Reference: AWS Certified AI Practitioner Exam Guide
</details>

---

### Question 101
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `High Frequency`

A company plans to use a generative AI model to provide real-time service quotes to users.Which criteria should the company use to select the correct model for this use case?

- [ ] A) Model size
- [ ] B) Training data quality
- [ ] C) General-purpose use and high-powered GPU availability
- [ ] D) Model latency and optimized inference speed

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `D`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** The correct answer is D because low latency and optimized inference speed are critical for real-time applications. For delivering real-time service quotes, the system must respond in milliseconds or a few seconds at most, making latency a primary concern when choosing the model. From AWS Bedrock documentation: " When selecting a foundation model for real-time applications, inference speed and latency are key evaluation metrics to ensure responsive user experiences. " Explanation of other options: A. Model size affects performance and cost but doesn ' t directly guarantee low latency. B. Training data quality is important for accuracy, but it doesn’t address real-time performance requirements. C. GPU availability matters in infrastructure planning, not in model selection for latency optimization. Referenced AWS AI/ML Documents and Study Guides: Amazon Bedrock Model Selection Guide – Real-time Use Case Considerations AWS ML Specialty Guide – Foundation Model Performance Criteria
</details>

---

### Question 102
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `High Frequency`

An airline company wants to use a generative AI model to convert a flight booking system from one coding language into another coding language. The company must select a model for this task.Which criteria should the company use to select the correct generative AI model for this task?

- [ ] A) Syntax, semantic understanding, and code optimization capabilities
- [ ] B) Code generation speed and error handling capabilities
- [ ] C) Ability to generate creative content
- [ ] D) Model size and resource requirements

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** The correct answer is A because code translation tasks require a model with deep understanding of syntax, semantic meaning, and the ability to maintain functional equivalence in different programming languages. Some foundation models offered via Amazon Bedrock (like CodeWhisperer or Meta’s Code LLMs) are designed with these capabilities in mind. From AWS documentation: " Generative AI models used for code generation and translation must understand programming semantics and syntax to generate accurate and secure code. These models are trained to recognize language-specific patterns and preserve logic when converting between languages. " Explanation of other options: B. Speed and error handling are secondary to correctness and comprehension in code translation tasks. C. Creative content generation is not relevant for deterministic tasks like source code translation. D. Model size may affect performance or latency but is not a primary selection criterion for translation accuracy. Referenced AWS AI/ML Documents and Study Guides: Amazon Bedrock Model Selection Guide – Code Generation and Translation AWS Developer Tools – CodeWhisperer Capabilities AWS ML Specialty Study Guide – LLM Use Cases in Software Engineering
</details>

---

### Question 103
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `High Frequency`

Which strategy will determine if a foundation model (FM) effectively meets business objectives?

- [ ] A) Evaluate the model's performance on benchmark datasets.
- [ ] B) Analyze the model's architecture and hyperparameters.
- [ ] C) Assess the model's alignment with specific use cases.
- [ ] D) Measure the computational resources required for model deployment.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** To determine if a foundation model (FM) effectively meets business objectives, the key is to assess how well the model aligns with the specific use cases or business goals it is intended to address. This involves evaluating whether the model can provide meaningful and accurate outputs relevant to the business’s needs, ensuring that it solves the real-world problems the company aims to tackle. Aligning with specific use cases ensures that the model’s capabilities are tailored to the tasks at hand, such as improving customer support, enhancing decision-making, or automating certain processes.
</details>

---

### Question 104
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `High Frequency`

Which task represents a practical use case to apply a regression model?

- [ ] A) Suggest a genre of music for a listener from a list of genres.
- [ ] B) Cluster movies based on movie ratings and viewers.
- [ ] C) Use historical data to predict future temperatures in a specific city.
- [ ] D) Create a picture that shows a specific object.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** A: Incorrect. Does not fulfill the core requirement: Identify regression use cases involving prediction of continuous numerical values. | B: Incorrect. Does not fulfill the core requirement: Identify regression use cases involving prediction of continuous numerical values. | C: Incorrect. Does not fulfill the core requirement: Identify regression use cases involving prediction of continuous numerical values. | D: Incorrect. Does not fulfill the core requirement: Identify regression use cases involving prediction of continuous numerical values.
</details>

---

### Question 105
`2.2 GenAI Capabilities, Limitations & Business Value Metrics` `High Frequency`

A company’s large language model (LLM) is experiencing hallucinations. How can the company decrease hallucinations?

- [ ] A) Set up Agents for Amazon Bedrock to supervise the model training.
- [ ] B) Use data pre-processing and remove any data that causes hallucinations.
- [ ] C) Decrease the temperature inference parameter for the model.
- [ ] D) Use a foundation model (FM) that is trained to not hallucinate.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 2.2 GenAI Capabilities, Limitations & Business Value Metrics
- **Explanation:** In the context of large language models (LLMs), the temperature inference parameter controls the randomness of the model's output. Lowering the temperature reduces randomness and makes the model's responses more deterministic and focused on the most likely predictions. By decreasing the temperature, the likelihood of hallucinations (when the model generates incorrect or nonsensical information) is reduced, as the model relies more on high-probability outputs rather than exploring less likely possibilities.
</details>

---

### Question 106
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `High Frequency`

Which prompting attack directly exposes the configured behavior of a large language model (LLM)?

- [ ] A) Prompted persona switches
- [ ] B) Exploiting friendliness and trust
- [ ] C) Ignoring the prompt template
- [ ] D) Extracting the prompt template

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `D`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** "Extracting the prompt template" is a type of prompting attack that involves directly exposing the configured behavior or the underlying system prompt of a large language model (LLM). This attack can reveal sensitive details about how the model operates, including its internal instructions or restrictions, which are typically not intended to be disclosed to the user. Such an exposure can compromise the security and reliability of the LLM by making it vulnerable to further exploitation or misuse.
</details>

---

### Question 107
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `High Frequency`

A company is testing the security of a foundation model (FM). During testing, the company wants to get around the safety features and make harmful content. Which security technique is this an example of?

- [ ] A) Fuzzing training data to find vulnerabilities
- [ ] B) Denial of service (DoS)
- [ ] C) Penetration testing with authorization
- [ ] D) Jailbreak

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `D`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** "Jailbreaking" refers to attempts to bypass or disable the built-in safety features and restrictions of a system, in this case, a foundation model (FM). This technique involves trying to circumvent the safeguards that prevent the model from generating harmful or unsafe content. Jailbreaking is often performed to exploit vulnerabilities in a model’s filtering or safety protocols, making it a direct attempt to undermine its protections.
</details>

---

### Question 108
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `High Frequency`

A media company wants to analyze viewer behavior and demographics to recommend personalized content. The company wants to deploy a customized ML model in its production environment. The company also wants to observe if the model quality drifts over time. Which AWS service or feature meets these requirements?

- [ ] A) Amazon Rekognition
- [ ] B) Amazon SageMaker Clarify
- [ ] C) Amazon Comprehend
- [ ] D) Amazon SageMaker Model Monitor

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `D`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** Amazon SageMaker Model Monitor continuously tracks deployed ML models in production to detect data drift, model drift, and quality degradation over time. This is essential for ensuring that the recommendation model remains accurate as viewer behavior and demographics change. Model Monitor helps detect anomalies and provides alerts when model performance deviates from expected trends, allowing the company to take corrective action.
</details>

---

### Question 109
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `High Frequency`

A company notices that its foundation model (FM) generates images that are unrelated to the prompts. The company wants to modify the prompt techniques to decrease unrelated images. Which solution meets these requirements?

- [ ] A) Use zero-shot prompts.
- [ ] B) Use negative prompts.
- [ ] C) Use positive prompts.
- [ ] D) Use ambiguous prompts.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** Negative prompts are used to explicitly instruct the model about what to avoid or not generate. By providing the model with specific guidance on what is not desired (e.g., by including terms or concepts that should not appear in the image), the model can better focus on generating relevant and related content. This technique can help reduce unrelated or irrelevant images by constraining the model's creative generation process.
</details>

---

### Question 110
`2.3 AWS GenAI Infrastructure, Services & Cost Tradeoffs` `High Frequency`

An AI practitioner trained a custom model on Amazon Bedrock by using a training dataset that contains confidential data. The AI practitioner wants to ensure that the custom model does not generate inference responses based on confidential data. How should the AI practitioner prevent responses based on confidential data?

- [ ] A) Delete the custom model. Remove the confidential data from the training dataset. Retrain the custom
- [ ] B) Mask the confidential data in the inference responses by using dynamic data masking.
- [ ] C) Encrypt the confidential data in the inference responses by using Amazon SageMaker.
- [ ] D) Encrypt the confidential data in the custom model by using AWS Key Management Service (AWS KMS).

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 2.3 AWS GenAI Infrastructure, Services & Cost Tradeoffs
- **Explanation:** To ensure that the custom model does not generate responses based on confidential data, the best approach is to retrain the model without including the confidential data. This prevents the model from learning patterns associated with that sensitive information, thereby avoiding its use in inference. The other options do not address the root cause of the issue—removing confidential data from the training process.
</details>

---

### Question 111
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `High Frequency`

A company has a foundation model (FM) that was customized by using Amazon Bedrock to answer customer queries about products. The company wants to validate the model's responses to new types of queries. The company needs to upload a new dataset that Amazon Bedrock can use for validation. Which AWS service meets these requirements?

- [ ] A) Amazon S3
- [ ] B) Amazon Elastic Block Store (Amazon EBS)
- [ ] C) Amazon Elastic File System (Amazon EFS)
- [ ] D) AWS Snowcone

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** [-] 65703c1 1 point over 1 year ago Selected Answer: A A is the correct answer [-] Rcosmos 1 point over 1 year ago Selected Answer: U A resposta correta é A. Amazon S3. O Amazon S3 é o serviço ideal para armazenar e disponibilizar conjuntos de dados que podem ser usados na validação do modelo do Amazon Bedrock. Ele permite que a empresa faça upload dos dados de teste, garantindo escalabilidade, se
</details>

---

### Question 112
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `High Frequency`

A company needs to use Amazon SageMaker for model training and inference. The company must comply with regulatory requirements to run SageMaker jobs in an isolated environment without internet access. Which solution will meet these requirements?

- [ ] A) Run SageMaker training and inference by using SageMaker Experiments.
- [ ] B) Run SageMaker training and inference by using network isolation.
- [ ] C) Encrypt the data at rest by using encryption for SageMaker geospatial capabilities.
- [ ] D) Associate appropriate AWS Identity and Access Management (IAM) roles with the SageMaker jobs.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** [-] 65703c1 1 point over 1 year ago Selected Answer: B B is the correct answer [-] Rcosmos 1 point over 1 year ago Selected Answer: B A resposta correta é: B. Execute o treinamento e a inferência do SageMaker usando o isolamento de rede. ✅ Explicação: Para atender a requisitos regulatórios de ambientes isolados e sem acesso à Internet, o Amazon SageMaker permite executar treinamento e inferência d
</details>

---

### Question 113
`2.3 AWS GenAI Infrastructure, Services & Cost Tradeoffs` `High Frequency`

A company wants to use a large language model (LLM) on Amazon Bedrock for sentiment analysis. The company needs the LLM to produce more consistent responses to the same input prompt. Which adjustment to an inference parameter should the company make to meet these requirements?

- [ ] A) Decrease the temperature value.
- [ ] B) Increase the temperature value.
- [ ] C) Decrease the length of output tokens.
- [ ] D) Increase the maximum generation length.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 2.3 AWS GenAI Infrastructure, Services & Cost Tradeoffs
- **Explanation:** [-] Amac1979 1 point 7 months ago Selected Answer: A Temperature controls the randomness/creativity of model outputs: - Lower temperature (→ 0) = more deterministic, consistent, and predictable responses - Higher temperature (→ 1) = more random, creative, and varied responses [-] 65703c1 1 point over 1 year ago Selected Answer: A A is the correct answer [-] Rcosmos 1 point over 1 year ago Selected
</details>

---

### Question 114
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `High Frequency`

A retail store wants to predict the demand for a specific product for the next few weeks by using the Amazon SageMaker DeepAR forecasting algorithm. Which type of data will meet this requirement?

- [ ] A) Text data
- [ ] B) Image data
- [ ] C) Time series data
- [ ] D) Binary data

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** [-] 65703c1 1 point over 1 year ago Selected Answer: C C is the correct answer [-] Jessiii 2 points almost 2 years ago Selected Answer: C Explanation: The DeepAR forecasting algorithm in Amazon SageMaker is specifically designed for time series forecasting tasks. Time series data consists of observations collected over time, often at regular intervals (e.g., daily, weekly, or monthly). This data i
</details>

---

### Question 115
`2.3 AWS GenAI Infrastructure, Services & Cost Tradeoffs` `High Frequency`

An AI practitioner is using an Amazon Bedrock base model to summarize session chats from the customer service department. The AI practitioner wants to store invocation logs to monitor model input and output data. Which strategy should the AI practitioner use?

- [ ] A) Configure AWS CloudTrail as the logs destination for the model.
- [ ] B) Enable model invocation logging in Amazon Bedrock.
- [ ] C) Configure AWS Audit Manager as the logs destination for the model.
- [ ] D) Configure model invocation logging in Amazon EventBridge.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 2.3 AWS GenAI Infrastructure, Services & Cost Tradeoffs
- **Explanation:** [-] 1e08a13 1 point 12 months ago Selected Answer: B B is the correct answer [-] 65703c1 1 point over 1 year ago Selected Answer: B B is the correct answer [-] Jessiii 6 points almost 2 years ago Selected Answer: B B. Enable invocation logging in Amazon Bedrock: Amazon Bedrock provides a built-in option to enable invocation logging. This feature allows you t
</details>

---

### Question 116
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `High Frequency`

A company is building an ML model to analyze archived data. The company must perform inference on large datasets that are multiple GBs in size. The company does not need to access the model predictions immediately. Which Amazon SageMaker inference option will meet these requirements?

- [ ] A) Batch transform
- [ ] B) Real-time inference
- [ ] C) Serverless inference
- [ ] D) Asynchronous inference

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** [-] 65703c1 1 point over 1 year ago Selected Answer: A A is the correct answer [-] Rcosmos 1 point over 1 year ago Selected Answer: U Explicação: A transformação em lote (batch transform) do Amazon SageMaker é ideal quando: Você precisa realizar inferência em grandes volumes de dados (vários GBs), Não há necessidade de resposta em tempo real, Os dados estão
</details>

---

### Question 117
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `High Frequency`

A company has developed a generative AI model for customer segmentation. The model has been deployed in the company's production environment for a long time. The company recently noticed some inconsistency in the model's responses. The company wants to evaluate model bias and drift. Which AWS service or feature meets these requirements?

- [ ] A) Amazon SageMaker Model Monitor
- [ ] B) Amazon SageMaker Clarify
- [ ] C) Amazon SageMaker Model Cards
- [ ] D) Amazon SageMaker Feature Store

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** SageMaker Model Monitor continuously collects inference and ground-truth data to automatically detect data drift, concept drift, and bias shifts in production models. By configuring baseline metrics and thresholds, the company can track inconsistencies in responses over time and receive alerts whenever bias or drift exceed acceptable limits.
</details>

---

### Question 118
`2.3 AWS GenAI Infrastructure, Services & Cost Tradeoffs` `High Frequency`

A company wants to use Amazon Bedrock. The company needs to review which security aspects the company is responsible for when using Amazon Bedrock. Which security aspect will the company be responsible for?

- [ ] A) Patching and updating the versions of Amazon Bedrock
- [ ] B) Protecting the infrastructure that hosts Amazon Bedrock
- [ ] C) Securing the company's data in transit and at rest
- [ ] D) Provisioning Amazon Bedrock within the company network

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 2.3 AWS GenAI Infrastructure, Services & Cost Tradeoffs
- **Explanation:** According to the AWS Shared Responsibility Model, AWS manages the security of the cloud, including the infrastructure and services like Amazon Bedrock. Customers are responsible for security in the cloud, which encompasses protecting their data, managing access controls, and configuring security settings for their applications. Reference:
</details>

---

### Question 119
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `High Frequency`

A company wants to create a new solution by using AWS Glue. The company has minimal programming experience with AWS Glue. Which AWS service can help the company use AWS Glue?

- [ ] A) Amazon Q Developer
- [ ] B) AWS Config
- [ ] C) Amazon Personalize
- [ ] D) Amazon Comprehend

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** Amazon Q Developer is a tool designed to help users with minimal programming experience to work with AWS Glue. It provides a graphical user interface and simplifies the creation of data transformation and extraction workflows, allowing users to perform tasks like querying and working with data without needing deep coding skills.
</details>

---

### Question 120
`2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP` `High Frequency`

A healthcare company wants to analyze patient data. The data was gathered over the previous year to detect patterns in disease outbreaks. The company needs to create a trend analysis report for each month to present to public health officials. The company must provide insights into patient data from the most recent month of the current year. Which inference method will meet these requirements MOST cost-effectively?

- [ ] A) Real-time inference
- [ ] B) Batch transform
- [ ] C) Serverless inference
- [ ] D) Asynchronous inference

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 2.1 Foundational GenAI, Context Engineering & Agentic AI/MCP
- **Explanation:** Batch transform is the most cost-effective inference method for analyzing large amounts of data collected over a period (such as monthly patient data). It allows you to process and generate reports on all historical data in batches, rather than incurring the higher costs of real-time or serverless inference.
</details>

---
