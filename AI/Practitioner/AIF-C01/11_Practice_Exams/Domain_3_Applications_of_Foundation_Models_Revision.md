# Domain 3 Revision Questions: Applications of Foundation Models

> **Domain:** Domain 3: Applications of Foundation Models (28% Exam Weight)  
> **Exam Alignment:** Official AWS Certified AI Practitioner (`AIF-C01`) v1.2 (October 2026)  
> **Question Count:** 140 Curated, Non-Repetitive Scenario Questions  
> **Coverage Highlights:** 82 v1.2-Aligned Questions | 97 High-Frequency Corroborated Questions  
> **Format:** Multiple Choice & Multiple Response with Collapsible Answers & Rationales Below Each Question

---

## Topic Distribution

| Topic | Questions |
|:---|---:|
| 3.1 FM Design Considerations, RAG, Vector DBs & Agents | 80 |
| 3.4 FM & AI Application Performance Evaluation | 25 |
| 3.2 Prompt Engineering Techniques, Risks & Prompt Management | 19 |
| 3.3 FM Training, Fine-Tuning, Continued Pre-Training & RLHF | 16 |

---

### Question 1
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `v1.2 Focus` `High Frequency`

A company is building a solution to generate images for protective eyewear. The solution must have high accuracy and must minimize the risk of incorrect annotations. Which solution will meet these requirements?

- [ ] A) Human-in-the-loop validation by using Amazon SageMaker Ground Truth Plus
- [ ] B) Data augmentation by using an Amazon Bedrock knowledge base
- [ ] C) Image recognition by using Amazon Rekognition
- [ ] D) Data summarization by using Amazon QuickSight

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** Explanation: Amazon SageMaker Ground Truth Plus is a managed data labeling service that includes human-in-the-loop (HITL) validation. This solution ensures high accuracy by involving human reviewers to validate the annotations and reduce the risk of incorrect annotations. Amazon SageMaker Ground Truth Plus: It allows for the creation of high-quality training datasets with human oversight, which minimizes errors in labeling and increases accuracy. Human-in-the-loop workflows help verify the correctness of annotations, ensuring that generated images for protective eyewear meet high-quality standards. Why Option A is Correct: High Accuracy: Human-in-the-loop validation provides the ability to catch and correct errors in annotations, ensuring high-quality data. Minimized Risk of Incorrect Annotations: Human review adds a layer of quality assurance, which is especially important in use cases like generating precise images for protective eyewear. Why Other Options are Incorrect: B. Amazon Bedrock: Does not offer a knowledge base for data augmentation; it focuses on running foundation models. C. Amazon Rekognition: Provides image recognition and analysis, not a solution for minimizing annotation errors. D. Amazon QuickSight: A data visualization tool, not relevant to image annotation or generation tasks. Thus, A is the correct answer for generating high-accuracy images with minimized annotation risks.
</details>

---

### Question 2
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `High Frequency`

A company is using a pre-trained large language model (LLM) to build a chatbot for product recommendations. The company needs the LLM outputs to be short and written in a specific language. Which solution will align the LLM response quality with the company ' s expectations?

- [ ] A) Adjust the prompt.
- [ ] B) Choose an LLM of a different size.
- [ ] C) Increase the temperature.
- [ ] D) Increase the Top K value.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** Explanation: Adjusting the prompt is the correct solution to align the LLM outputs with the company's expectations for short, specific language responses. Adjust the Prompt: Modifying the prompt can guide the LLM to produce outputs that are shorter and tailored to the desired language. A well-crafted prompt can provide specific instructions to the model, such as "Answer in a short sentence in Spanish." Why Option A is Correct: Control Over Output: Adjusting the prompt allows for direct control over the style, length, and language of the LLM outputs. Flexibility: Prompt engineering is a flexible approach to refining the model’s behavior without modifying the model itself. Why Other Options are Incorrect: B. Choose an LLM of a different size: The model size does not directly impact the response length or language. C. Increase the temperature: Increases randomness in responses but does not ensure brevity or specific language. D. Increase the Top K value: Affects diversity in model output but does not align directly with response length or language specificity.
</details>

---

### Question 3
`3.4 FM & AI Application Performance Evaluation` `v1.2 Focus` `High Frequency`

A company has developed a generative text summarization application by using Amazon Bedrock. The company will use Amazon Bedrock automatic model evaluation capabilities. Which metric should the company use to evaluate the accuracy of the model?

- [ ] A) Area Under the ROC Curve (AUC) score
- [ ] B) F1 score
- [ ] C) BERT Score
- [ ] D) Real World Knowledge (RWK) score

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 3.4 FM & AI Application Performance Evaluation
- **Explanation:** The correct answer is C because BERTScore is a commonly used metric to evaluate the semantic similarity between generated text (like summaries) and reference text. It uses contextual embeddings from BERT to compare generated and reference sentences, making it highly suitable for evaluating generative tasks like summarization. From AWS documentation: " Amazon Bedrock supports BERTScore for evaluating generative text tasks, such as summarization or translation, by comparing the semantic similarity between the output and a reference. " Explanation of other options: A. AUC is used for binary classification models, not generative text. B. F1 score is also used for classification problems (precision/recall balance). D. Real World Knowledge (RWK) score is not a standard or supported evaluation metric in Amazon Bedrock. Referenced AWS AI/ML Documents and Study Guides: Amazon Bedrock Documentation – Model Evaluation Metrics AWS ML Specialty Guide – Evaluating Generative Models AWS Generative AI Developer Tools
</details>

---

### Question 4
`3.2 Prompt Engineering Techniques, Risks & Prompt Management` `High Frequency`

A company wants to use a large language model (LLM) on Amazon Bedrock for sentiment analysis. The company wants to classify the sentiment of text passages as positive or negative. Which prompt engineering strategy meets these requirements?

- [ ] A) Provide examples of text passages with corresponding positive or negative labels in the prompt followed by the new text passage to be classified.
- [ ] B) Provide a detailed explanation of sentiment analysis and how LLMs work in the prompt.
- [ ] C) Provide the new text passage to be classified without any additional context or examples.
- [ ] D) Provide the new text passage with a few examples of unrelated tasks, such as text summarization or question answering.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 3.2 Prompt Engineering Techniques, Risks & Prompt Management
- **Explanation:** Explanation: Providing examples of text passages with corresponding positive or negative labels in the prompt followed by the new text passage to be classified is the correct prompt engineering strategy for using a large language model (LLM) on Amazon Bedrock for sentiment analysis. Example-Driven Prompts: This strategy, known as few-shot learning, involves giving the model examples of input-output pairs (e.g., text passages with their sentiment labels) to help it understand the task context. It allows the model to learn from these examples and apply the learned pattern to classify new text passages correctly. Why Option A is Correct: Guides the Model: Providing labeled examples teaches the model how to perform sentiment analysis effectively, increasing accuracy. Contextual Relevance: Aligns the model's responses to the specific task of classifying sentiment. Why Other Options are Incorrect: B. Detailed explanation of sentiment analysis: Unnecessary for the model's operation; it requires examples, not explanations. C. New text passage without context: Provides no guidance or learning context for the model. D. Unrelated task examples: Would confuse the model and lead to inaccurate results.
</details>

---

### Question 5
`3.3 FM Training, Fine-Tuning, Continued Pre-Training & RLHF` `High Frequency`

A company has petabytes of unlabeled customer data to use for an advertisement campaign. The company wants to classify its customers into tiers to advertise and promote the company ' s products. Which methodology should the company use to meet these requirements?

- [ ] A) Supervised learning
- [ ] B) Unsupervised learning
- [ ] C) Reinforcement learning
- [ ] D) Reinforcement learning from human feedback (RLHF)

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 3.3 FM Training, Fine-Tuning, Continued Pre-Training & RLHF
- **Explanation:** Explanation: Unsupervised learning is the correct methodology for classifying customers into tiers when the data is unlabeled, as it does not require predefined labels or outputs. Unsupervised Learning: This type of machine learning is used when the data has no labels or pre-defined categories. The goal is to identify patterns, clusters, or associations within the data. In this case, the company has petabytes of unlabeled customer data and needs to classify customers into different tiers. Unsupervised learning techniques like clustering (e.g., K-Means, Hierarchical Clustering) can group similar customers based on various attributes without any prior knowledge or labels. Why Option B is Correct: Handling Unlabeled Data: Unsupervised learning is specifically designed to work with unlabeled data, making it ideal for the company’s need to classify customer data. Customer Segmentation: Techniques in unsupervised learning can be used to find natural groupings within customer data, such as identifying high-value vs. low-value customers or segmenting based on purchasing behavior. Why Other Options are Incorrect: A. Supervised learning: Requires labeled data with input-output pairs to train the model, which is not suitable since the company's data is unlabeled. C. Reinforcement learning: Focuses on training an agent to make decisions by maximizing some notion of cumulative reward, which does not align with the company's need for customer classification. D. Reinforcement learning from human feedback (RLHF): Similar to reinforcement learning but involves human feedback to refine the model’s behavior; it is also not appropriate for classifying unlabeled customer data.
</details>

---

### Question 6
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `v1.2 Focus` `High Frequency`

A company is implementing intelligent agents to provide conversational search experiences for its customers. The company needs a database service that will support storage and queries of embeddings from a generative AI model as vectors in the database. Which AWS service will meet these requirements?

- [ ] A) Amazon Athena
- [ ] B) Amazon Aurora PostgreSQL
- [ ] C) Amazon Redshift
- [ ] D) Amazon EMR

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** Amazon Aurora PostgreSQL is a relational database service that supports a wide range of applications, including those that require vector-based operations. Specifically, Aurora PostgreSQL can be extended with vector search capabilities using extensions like pgvector. This extension allows you to store, index, and query vector embeddings from generative AI models, making it well-suited for the company's needs to store and query embeddings as vectors. pgvector is an extension for PostgreSQL that provides efficient similarity search for vector data, which is ideal for storing and querying embeddings.
</details>

---

### Question 7
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `High Frequency`

An AI practitioner has built a deep learning model to classify the types of materials in images. The AI practitioner now wants to measure the model performance. Which metric will help the AI practitioner evaluate the performance of the model?

- [ ] A) Confusion matrix
- [ ] B) Correlation matrix
- [ ] C) R2 score
- [ ] D) Mean squared error (MSE)

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** Explanation: A confusion matrix is the correct metric for evaluating the performance of a classification model, such as the deep learning model built to classify types of materials in images. Confusion Matrix: It is a table used to describe the performance of a classification model by comparing the actual and predicted classifications. Provides detailed insights into the model’s performance, including true positives, true negatives, false positives, and false negatives. Why Option A is Correct: Performance Measurement: Helps measure various performance metrics like accuracy, precision, recall, and F1-score, which are critical for evaluating a classification model. Comprehensive Evaluation: Allows for a thorough analysis of where the model is making errors and the types of errors being made. Why Other Options are Incorrect: B. Correlation matrix: Used to identify relationships between variables, not for evaluating classification performance. C. R2 score: Used for regression models, not classification. D. Mean squared error (MSE): Also a metric for regression, measuring the average of the squares of the errors.
</details>

---

### Question 8
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `High Frequency`

Which feature of Amazon OpenSearch Service gives companies the ability to build vector database applications?

- [ ] A) Integration with Amazon S3 for object storage
- [ ] B) Support for geospatial indexing and queries
- [ ] C) Scalable index management and nearest neighbor search capability
- [ ] D) Ability to perform real-time analysis on streaming data

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** Explanation: Amazon OpenSearch Service (formerly Amazon Elasticsearch Service) has introduced capabilities to support vector search, which allows companies to build vector database applications. This is particularly useful in machine learning, where vector representations (embeddings) of data are often used to capture semantic meaning. Scalable index management and nearest neighbor search capability are the core features enabling vector database functionalities in OpenSearch. The service allows users to index high-dimensional vectors and perform efficient nearest neighbor searches, which are crucial for tasks such as recommendation systems, anomaly detection, and semantic search. Here is why option C is the correct answer: Scalable Index Management: OpenSearch Service supports scalable indexing of vector data. This means you can index a large volume of high-dimensional vectors and manage these indexes in a cost-effective and performance-optimized way. The service leverages underlying AWS infrastructure to ensure that indexing scales seamlessly with data size. Nearest Neighbor Search Capability: OpenSearch Service's nearest neighbor search capability allows for fast and efficient searches over vector data. This is essential for applications like product recommendation engines, where the system needs to quickly find the most similar items based on a user's query or behavior. AWS AI Practitioner Reference: According to AWS documentation, OpenSearch Service's support for nearest neighbor search using vector embeddings is a key feature for companies building machine learning applications that require similarity search. The service uses Approximate Nearest Neighbors (ANN) algorithms to speed up searches over large datasets, ensuring high performance even with large-scale vector data. The other options do not directly relate to building vector database applications: A. Integration with Amazon S3 for object storage is about storing data objects, not vector-based searching or indexing. B. Support for geospatial indexing and queries is related to location-based data, not vectors used in machine learning. D. Ability to perform real-time analysis on streaming data relates to analyzing incoming data streams, which is different from the vector search capabilities.
</details>

---

### Question 9
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `v1.2 Focus`

What is the role of Model Context Protocol (MCP) in agentic AI systems?

- [ ] A) It compresses models to reduce inference latency
- [ ] B) It provides a standard interface for connecting AI agents to external tools and data sources
- [ ] C) It encrypts model weights during training
- [ ] D) It measures model accuracy on benchmark datasets

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** Model Context Protocol (MCP) provides a standardized interface that allows AI agents to connect to external tools, APIs, and data sources in a consistent way, enabling them to retrieve information and take actions across different systems without custom integrations for each one. Model compression for reduced latency describes techniques like quantization or distillation. Encrypting model weights is a security practice handled by services like AWS KMS. Measuring accuracy on benchmarks is model evaluation. None of these describes a protocol for agent-to-tool connectivity.
</details>

---

### Question 10
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `High Frequency`

Which statement presents an advantage of using Retrieval Augmented Generation (RAG) for natural language processing (NLP) tasks?

- [ ] A) RAG can use external knowledge sources to generate more accurate and informative responses
- [ ] B) RAG is designed to improve the speed of language model training
- [ ] C) RAG is primarily used for speech recognition tasks
- [ ] D) RAG is a technique for data augmentation in computer vision tasks

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** Retrieval-Augmented Generation (RAG) integrates external knowledge sources (databases, vector stores, document repositories) with LLMs, enabling them to generate contextually accurate and up-to-date responses without retraining. B is incorrect: RAG does not speed up training; it improves inference results. C is incorrect: speech recognition is not an RAG use case. D is incorrect: computer vision augmentation is unrelated to RAG. ???? Reference: AWS Documentation – Knowledge Bases for RAG in Amazon Bedrock
</details>

---

### Question 11
`3.3 FM Training, Fine-Tuning, Continued Pre-Training & RLHF` `v1.2 Focus`

A development team is building a customer support assistant on Amazon Bedrock. The assistant must remember account details from earlier in the conversation, reference relevant help articles, and follow company guidelines. Which concept describes managing all of this information that is fed to the foundation model?

- [ ] A) Prompt engineering
- [ ] B) Context engineering
- [ ] C) Model distillation
- [ ] D) Continuous pre-training

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 3.3 FM Training, Fine-Tuning, Continued Pre-Training & RLHF
- **Explanation:** Context engineering is the practice of managing the full set of information provided to a foundation model at inference time, including conversation history, retrieved documents, system instructions, and any other relevant data, so the model produces accurate, grounded responses that account for all necessary context. Prompt engineering focuses specifically on crafting the instruction or query text itself, whereas context engineering encompasses the broader strategy of assembling all relevant information the model needs. Model distillation compresses a larger model into a smaller one for efficiency. Continuous pre-training updates a model's knowledge by training on new data over time, not by managing runtime context.
</details>

---

### Question 12
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `v1.2 Focus`

A financial services company wants multiple specialized AI agents to collaborate on complex customer requests. One agent handles account queries, another processes transactions, and a third checks compliance. Which agentic AI concept does this architecture represent?

- [ ] A) Single-agent reinforcement learning
- [ ] B) Multi-agent system pattern
- [ ] C) Supervised classification pipeline
- [ ] D) Batch inference workflow

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** A multi-agent system pattern uses multiple specialized AI agents that communicate and collaborate to handle complex tasks, with each agent responsible for a specific capability such as account queries, transactions, or compliance checks, which matches the architecture described. Single-agent reinforcement learning trains one agent through environmental rewards without collaboration between multiple agents. A supervised classification pipeline assigns labels to inputs and does not involve agent collaboration. A batch inference workflow processes data in bulk offline and has no concept of multiple agents working together.
</details>

---

### Question 13
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `v1.2 Focus`

A travel agency builds an AI agent that can search flight availability, book tickets, and process payments by calling the airline's APIs. Which agentic AI capability allows the agent to interact with these external systems?

- [ ] A) Memory management
- [ ] B) Tool usage
- [ ] C) Model fine-tuning
- [ ] D) Prompt caching

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** Tool usage is the agentic AI capability that allows an agent to call external APIs, services, and systems to retrieve information or take actions, which is how the travel agent searches flights, books tickets, and processes payments through the airline's APIs. Memory management stores and retrieves information across interactions but does not call external systems. Model fine-tuning updates model weights during training rather than enabling runtime API calls. Prompt caching stores frequently used prompts for efficiency but does not interact with external systems.
</details>

---

### Question 14
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `v1.2 Focus`

A startup wants to build custom AI agents using an open-source Python SDK that supports tool use, multi-agent orchestration, and integration with multiple model providers. Which AWS service meets this requirement?

- [ ] A) Amazon Personalize
- [ ] B) Amazon Comprehend
- [ ] C) Strands Agents
- [ ] D) Amazon Lex

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** Strands Agents is an open-source Python SDK from AWS that lets developers build AI agents with tool use, multi-agent orchestration, and flexibility to work with different model providers, which matches what the startup needs. Amazon Personalize generates recommendations from user behavior data. Amazon Comprehend performs Natural Language Processing tasks like sentiment analysis. Amazon Lex builds conversational chatbots and voice interfaces. None of these provides an open-source SDK for building custom AI agents with multi-agent orchestration.
</details>

---

### Question 15
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `v1.2 Focus`

A company is deploying AI agents on Amazon Bedrock that need to access multiple backend systems on behalf of users. The company wants each agent to authenticate with its own identity rather than sharing a single set of credentials. Which AWS feature meets this requirement?

- [ ] A) AWS Secrets Manager
- [ ] B) Amazon Bedrock AgentCore Identity
- [ ] C) Amazon Macie
- [ ] D) AWS CloudTrail

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** Amazon Bedrock AgentCore Identity provides identity management for AI agents, allowing each agent to authenticate with its own distinct identity when accessing backend systems, which supports the principle of least privilege and avoids sharing credentials. AWS Secrets Manager stores and rotates credentials but does not provide per-agent identity management. Amazon Macie discovers sensitive data in Amazon S3. AWS CloudTrail logs API activity for auditing. None of these assigns individual identities to AI agents.
</details>

---

### Question 16
`3.2 Prompt Engineering Techniques, Risks & Prompt Management` `High Frequency`

A company is using few-shot prompting on a base model that is hosted on Amazon Bedrock. The model currently uses 10 examples in the prompt. The model is invoked once daily and is performing well. The company wants to lower the monthly cost. Which solution will meet these requirements?

- [ ] A) Customize the model by using fine-tuning.
- [ ] B) Decrease the number of tokens in the prompt.
- [ ] C) Increase the number of tokens in the prompt.
- [ ] D) Use Provisioned Throughput.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 3.2 Prompt Engineering Techniques, Risks & Prompt Management
- **Explanation:** Explanation: Decreasing the number of tokens in the prompt reduces the cost associated with using an LLM model on Amazon Bedrock, as costs are often based on the number of tokens processed by the model. Token Reduction Strategy: By decreasing the number of tokens (words or characters) in each prompt, the company reduces the computational load and, therefore, the cost associated with invoking the model. Since the model is performing well with few-shot prompting, reducing token usage without sacrificing performance can lower monthly costs. Why Option B is Correct: Cost Efficiency: Directly reduces the number of tokens processed, lowering costs without requiring additional adjustments. Maintaining Performance: If the model is already performing well, a reduction in tokens should not significantly impact its performance. Why Other Options are Incorrect: A. Fine-tuning: Can be costly and time-consuming and is not needed if the current model is already performing well. C. Increase the number of tokens: Would increase costs, not lower them. D. Use Provisioned Throughput: Is unrelated to token costs and applies more to read/write capacity in databases.
</details>

---

### Question 17
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `High Frequency`

A company wants to use large language models (LLMs) with Amazon Bedrock to develop a chat interface for the company's product manuals. The manuals are stored as PDF files. Which solution meets these requirements MOST cost-effectively?

- [ ] A) Use prompt engineering to add one PDF file as context to the user prompt when the prompt is submitted to Amazon Bedrock.
- [ ] B) Use prompt engineering to add all the PDF files as context to the user prompt when the prompt is submitted to Amazon Bedrock.
- [ ] C) Use all the PDF documents to fine-tune a model with Amazon Bedrock. Use the fine-tuned model to process user prompts.
- [ ] D) Upload PDF documents to an Amazon Bedrock knowledge base. Use the knowledge base to provide context when users submit prompts to Amazon Bedrock

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `D`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** Explanation: Using Amazon Bedrock with large language models (LLMs) allows for efficient utilization of AI to answer queries based on context provided in product manuals. To achieve this cost-effectively, the company should avoid unnecessary use of resources. Option A (Correct): "Use prompt engineering to add one PDF file as context to the user prompt when the prompt is submitted to Amazon Bedrock": This is the most cost-effective solution. By using prompt engineering, only the relevant content from one PDF file is added as context to each query. This approach minimizes the amount of data processed, which helps in reducing costs associated with LLMs' computational requirements. Option B: "Use prompt engineering to add all the PDF files as context to the user prompt when the prompt is submitted to Amazon Bedrock" is incorrect. Including all PDF files would increase costs significantly due to the large context size processed by the model. Option C: "Use all the PDF documents to fine-tune a model with Amazon Bedrock" is incorrect. Fine-tuning a model is more expensive than using prompt engineering, especially if done for multiple documents. Option D: "Upload PDF documents to an Amazon Bedrock knowledge base" is incorrect because Amazon Bedrock does not have a built-in knowledge base feature for directly managing and querying PDF documents. AWS AI Practitioner Reference: Prompt Engineering for Cost-Effective AI: AWS emphasizes the importance of using prompt engineering to minimize costs when interacting with LLMs. By carefully selecting relevant context, users can reduce the amount of data processed and save on expenses.
</details>

---

### Question 18
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `High Frequency`

A large retailer receives thousands of customer support inquiries about products every day. The customer support inquiries need to be processed quickly. The company wants to implement Agents for Amazon Bedrock. What are the key benefits of using Amazon Bedrock agents that could help this retailer?

- [ ] A) Generation of custom foundation models (FMs) to predict customer needs
- [ ] B) Automation of repetitive tasks and orchestration of complex workflows
- [ ] C) Automatically calling multiple foundation models (FMs) and consolidating the results
- [ ] D) Selecting the foundation model (FM) based on predefined criteria and metrics

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** Explanation: Amazon Bedrock Agents provide the capability to automate repetitive tasks and orchestrate complex workflows using generative AI models. This is particularly beneficial for customer support inquiries, where quick and efficient processing is crucial. Option B (Correct): "Automation of repetitive tasks and orchestration of complex workflows": This is the correct answer because Bedrock Agents can automate common customer service tasks and streamline complex processes, improving response times and efficiency. Option A: "Generation of custom foundation models (FMs) to predict customer needs" is incorrect as Bedrock agents do not create custom models. Option C: "Automatically calling multiple foundation models (FMs) and consolidating the results" is incorrect because Bedrock agents focus on task automation rather than combining model outputs. Option D: "Selecting the foundation model (FM) based on predefined criteria and metrics" is incorrect as Bedrock agents are not designed for selecting models. AWS AI Practitioner Reference: Amazon Bedrock Documentation: AWS explains that Bedrock Agents automate tasks and manage complex workflows, making them ideal for customer support automation.
</details>

---

### Question 19
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `High Frequency`

Which metric measures the runtime efficiency of operating AI models?

- [ ] A) Customer satisfaction score (CSAT)
- [ ] B) Training time for each epoch
- [ ] C) Average response time
- [ ] D) Number of training instances

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** Explanation: The average response time is the correct metric for measuring the runtime efficiency of operating AI models. Average Response Time: Refers to the time taken by the model to generate an output after receiving an input. It is a key metric for evaluating the performance and efficiency of AI models in production. A lower average response time indicates a more efficient model that can handle queries quickly. Why Option C is Correct: Measures Runtime Efficiency: Directly indicates how fast the model processes inputs and delivers outputs, which is critical for real-time applications. Performance Indicator: Helps identify potential bottlenecks and optimize model performance. Why Other Options are Incorrect: A. Customer satisfaction score (CSAT): Measures customer satisfaction, not model runtime efficiency. B. Training time for each epoch: Measures training efficiency, not runtime efficiency during model operation. D. Number of training instances: Refers to data used during training, not operational efficiency.
</details>

---

### Question 20
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `High Frequency`

A company is building an AI application to summarize books of varying lengths. During testing, the application fails to summarize some books. Why does the application fail to summarize some books?

- [ ] A) The temperature is set too high.
- [ ] B) The selected model does not support fine-tuning.
- [ ] C) The Top P value is too high.
- [ ] D) The input tokens exceed the model ' s context size.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `D`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** Foundation models have a context window (max tokens), which limits the size of the input text (prompt + instructions). If the input (e.g., a very long book) exceeds this limit, the model cannot process it, causing failure. Temperature (A) and Top P (C) control randomness, not input size. Fine-tuning (B) is irrelevant to input truncation failures. ???? Reference: AWS Documentation – Amazon Bedrock Model Parameters (context size limits)
</details>

---

### Question 21
`3.4 FM & AI Application Performance Evaluation` `v1.2 Focus`

A company needs to perform several ML tasks. The company wants to select the appropriate metric for each task. Select the correct metric from the following list for each task. Select each metric one time or not at all. (Select THREE.)

- [ ] A) BERTScore
- [ ] B) Bilingual Evaluation Understudy (BLEU)
- [ ] C) Precision
- [ ] D) R²Evaluate the quality of machine-translated text by using N-gram overlap with a reference translation.Measure the semantic similarity between a generated response and a reference response.Measure how well a binary classifier correctly identifies the positive class.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A, B, C`
- **Topic:** 3.4 FM & AI Application Performance Evaluation
- **Explanation:** The three tasks require different evaluation metrics because they assess different characteristics of model output. For machine translation, the correct metric is BLEU . AWS describes BLEU as a metric that “Measures n-gram overlap, focusing on precision.” AWS identifies machine translation as its typical use case. BLEU compares sequences of words or tokens in a candidate translation with one or more reference translations. Higher agreement of relevant N-grams generally produces a better score. Therefore, the first task maps to B . For semantic similarity, BERTScore is appropriate. AWS explains that BERTScore uses a BERT-family model to create sentence embeddings and compares them using cosine similarity. Unlike simple lexical overlap, this allows semantically related phrases to receive similarity credit even when the exact words differ. Thus, measuring semantic similarity between a generated response and a reference response maps to A . For a binary classifier, Precision evaluates the reliability of positive predictions. AWS defines it as the fraction of actual positive instances among the examples predicted as positive. In formula form: Precision = TP / (TP + FP) A high precision score means that when the classifier predicts the positive class, that prediction is frequently correct. Therefore, the third task maps to C . R² is not used for any of these tasks. R², or the coefficient of determination, is fundamentally a regression metric used to measure how much variation in a numerical target is explained by a regression model. The verified mapping is therefore: Machine translation using N-gram overlap → B. BLEU Semantic similarity → A. BERTScore Positive-class prediction quality → C. Precision ===========
</details>

---

### Question 22
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `v1.2 Focus`

An AI practitioner wants to generate a speech-to-speech agent that can receive audio input and respond with audio output in real time. Which model type will meet these requirements?

- [ ] A) Decoder-only
- [ ] B) Encoder-only
- [ ] C) Transformer-based
- [ ] D) Diffusion

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** A transformer-based model is the best answer because modern real-time conversational speech foundation models use transformer architectures to understand context, reason over user input, and generate suitable conversational responses. AWS provides a direct example through Amazon Nova Sonic and Amazon Nova 2 Sonic, which are designed for low-latency speech-to-speech interaction. AWS describes the architecture of Nova Sonic as combining specialized speech components with a multimodal LLM. The AWS AI Service Card states: “we trained a core transformer model on a variety of multilingual and multimodal data sources.” AWS also describes Nova Sonic as a speech-to-speech model that supports natural, real-time voice conversations with low latency. A complete speech-to-speech system may contain speech encoders and speech renderers or decoders, but neither an encoder-only nor decoder-only model adequately represents the complete conversational architecture required by the scenario. An encoder converts an input such as speech into internal representations, while a decoder generates outputs. A bidirectional conversational system must perform both understanding and generation while maintaining conversational context. Diffusion models are most strongly associated with iterative generative processes such as image generation and some audio-generation workloads. They are not the best architectural category for the low-latency, contextual, real-time conversational agent described here. AWS Nova Sonic demonstrates the intended pattern particularly well: speech is accepted as input, contextual reasoning occurs through a multimodal transformer-based LLM, and speech is produced as output through a bidirectional streaming interface. This enables interactive voice assistants, customer-service agents, and similar real-time applications. Therefore, among the available options, transformer-based is the technically correct model type. ===========
</details>

---

### Question 23
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `v1.2 Focus`

A legal firm's AI assistant on Amazon Bedrock must combine the user's question, relevant contract clauses retrieved from a knowledge base, the firm's compliance rules, and the conversation history into a single model call. Which practice governs how these elements are assembled and prioritized?

- [ ] A) Fine-tuning
- [ ] B) Hyperparameter tuning
- [ ] C) Context engineering
- [ ] D) Feature engineering

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** Context engineering governs how all the information elements, such as retrieved documents, system rules, user input, and conversation history, are assembled, prioritized, and structured before being passed to the model, ensuring it has the right context to answer accurately. Fine-tuning updates model weights with new training data and does not control what is passed at inference time. Hyperparameter tuning adjusts training configuration settings like learning rate and batch size. Feature engineering transforms raw data into model inputs during the ML training pipeline, not at inference time for a foundation model.
</details>

---

### Question 24
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `v1.2 Focus`

For AI applications, which two capabilities of Amazon Aurora with the pgvector extension are the most important?

- [ ] A) Standard SQL operations
- [ ] B) Vector similarity search
- [ ] C) Web hosting
- [ ] D) Combining vectors with structured data
- [ ] E) Email handling

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B, D`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** Vector similarity search lets the application find the most semantically related content, which is the core retrieval step in tasks such as RAG, and the ability to combine vectors with structured data means those searches can run alongside existing relational records in the same database, so together these two capabilities are what make Aurora with pgvector valuable for AI workloads. Standard SQL operations are a general database capability that is not specific to AI applications. Web hosting and email handling are not functions of Amazon Aurora at all and are unrelated to vector storage or AI workloads.
</details>

---

### Question 25
`3.4 FM & AI Application Performance Evaluation` `v1.2 Focus`

Which two metrics are examples of business-alignment metrics for evaluating AI applications?

- [ ] A) User satisfaction
- [ ] B) BERTScore
- [ ] C) Cost per interaction
- [ ] D) ROUGE score
- [ ] E) Model training time

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A, C`
- **Topic:** 3.4 FM & AI Application Performance Evaluation
- **Explanation:** User satisfaction measures how well the AI application meets end-user expectations, and cost per interaction measures the operational expense of each user engagement, both of which directly align with business objectives and are defined as business-alignment metrics for AI applications. BERTScore and ROUGE score are technical metrics that measure the quality of generated text against references rather than business outcomes. Model training time is an operational metric about how long training takes and says nothing about whether the application achieves its business goals.
</details>

---

### Question 26
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `v1.2 Focus`

An AI agent assists a healthcare researcher over multiple sessions spanning several days. The agent needs to recall findings from previous sessions to avoid repeating work. Which agentic AI capability enables this?

- [ ] A) Tool usage
- [ ] B) Memory management
- [ ] C) Workflow orchestration
- [ ] D) Model pre-training

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** Memory management in agentic AI allows an agent to persist and retrieve information across sessions, so it can recall previous findings, avoid redundant work, and build on past interactions over time. Tool usage enables agents to call external APIs and services but does not handle storing and retrieving past interaction history. Workflow orchestration coordinates the sequence of steps an agent takes but does not address long-term memory. Model pre-training builds the base model's knowledge during initial training, not the ability to remember individual user sessions.
</details>

---

### Question 27
`3.2 Prompt Engineering Techniques, Risks & Prompt Management` `v1.2 Focus`

A company uses foundation models (FMs) to automate daily tasks. An AI practitioner at the company is creating system instructions that include context that is relevant to the tasks. The AI practitioner wants to save and reuse the instructions in daily interactions with FMs in Amazon Bedrock. Which Amazon Bedrock solution will meet these requirements?

- [ ] A) Knowledge Bases
- [ ] B) Guardrails
- [ ] C) Playgrounds
- [ ] D) Prompt management

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `D`
- **Topic:** 3.2 Prompt Engineering Techniques, Risks & Prompt Management
- **Explanation:** [-] Aamee 1 point 5 months ago Selected Answer: D This is a classic usecase of what Prompt Management actually is and how does it work with FMs. [-] Amac1979 1 point 6 months ago Selected Answer: D D. Prompt management The key requirements are: Creating system instructions with context Saving those instructions Reusing them in daily interactions Amazon Bedrock Prompt Management is designed exactly for this — it lets you create, save, version, and reuse prompt templates (including system instructions) across interactions with foundation models.
</details>

---

### Question 28
`3.4 FM & AI Application Performance Evaluation` `v1.2 Focus`

A company generates long-form marketing content with a foundation model and wants to evaluate quality at scale without relying on human reviewers. Which evaluation approach uses another large language model to score the outputs?

- [ ] A) BLEU scoring
- [ ] B) LLM-as-a-judge
- [ ] C) Benchmark dataset comparison
- [ ] D) A/B testing with live users

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 3.4 FM & AI Application Performance Evaluation
- **Explanation:** LLM-as-a-judge uses a separate large language model to evaluate and score the outputs of another model against defined criteria, providing scalable quality assessment without requiring human reviewers for every output. BLEU scoring compares generated text to reference translations using n-gram overlap and requires pre-written references. Benchmark dataset comparison evaluates against fixed test sets with known answers. A/B testing requires live users to compare variants. None of these uses another LLM to judge output quality.
</details>

---

### Question 29
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `v1.2 Focus`

An enterprise wants managed infrastructure to deploy, scale, and monitor its AI agents in production without handling the underlying compute and networking. Which AWS service meets this requirement?

- [ ] A) Amazon Bedrock AgentCore
- [ ] B) Amazon SageMaker Canvas
- [ ] C) Amazon Kendra
- [ ] D) Amazon Polly

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** Amazon Bedrock AgentCore provides managed infrastructure for deploying, scaling, and monitoring AI agents in production, handling the compute, networking, and operational concerns so the enterprise can focus on agent logic rather than infrastructure management. Amazon SageMaker Canvas is a no-code interface for building ML models. Amazon Kendra provides intelligent enterprise search. Amazon Polly converts text to speech. None of these provides managed infrastructure specifically for running AI agents in production.
</details>

---

### Question 30
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `v1.2 Focus`

A company runs several generative AI applications on Amazon Bedrock and wants to version its prompts, compare different prompt variants, and roll back to a previous version if quality drops. Which Amazon Bedrock feature meets these requirements?

- [ ] A) Amazon Bedrock Knowledge Bases
- [ ] B) Amazon Bedrock Guardrails
- [ ] C) Amazon Bedrock Prompt Management
- [ ] D) Amazon Bedrock Model Evaluation

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** Amazon Bedrock Prompt Management lets teams create, version, and manage prompt templates, compare variants, and roll back to earlier versions, providing the lifecycle controls the company needs to maintain prompt quality across its applications. Amazon Bedrock Knowledge Bases index and retrieve documents for RAG workflows. Amazon Bedrock Guardrails filter harmful or unwanted content. Amazon Bedrock Model Evaluation scores and compares model performance. None of these manages prompt versions or supports rollback.
</details>

---

### Question 31
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `v1.2 Focus`

How does agentic AI differ from traditional AI systems?

- [ ] A) Agentic AI requires more training data than traditional AI
- [ ] B) Agentic AI can only process text, while traditional AI handles all data types
- [ ] C) Agentic AI can autonomously execute multi-step tasks, while traditional AI typically responds to single requests
- [ ] D) Agentic AI is always more accurate than traditional AI

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** Agentic AI systems can autonomously break down goals into steps, use tools, and execute multi-step workflows to achieve objectives, whereas traditional AI systems typically process individual requests and return single responses without autonomous planning or action-taking. Agentic AI does not inherently require more training data than traditional AI. Agentic AI can work with multiple data types, not just text. Accuracy depends on the specific model and task, not on whether the system is agentic.
</details>

---

### Question 32
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `v1.2 Focus`

A company wants an AI system that can autonomously research competitors, compile findings into a report, and email the summary to stakeholders without human intervention at each step. Which type of AI application best fits this requirement?

- [ ] A) Speech Recognition
- [ ] B) Image Classification
- [ ] C) Agentic AI
- [ ] D) Sentiment Analysis

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** Agentic AI can autonomously plan and execute multi-step workflows, such as researching information, compiling reports, and sending emails, without requiring human intervention at each step, which matches the company's requirement. Speech recognition converts spoken audio to text. Image classification assigns labels to images. Sentiment analysis determines the emotional tone of text. None of these can autonomously orchestrate multi-step tasks across different systems.
</details>

---

### Question 33
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `v1.2 Focus`

Which description best defines agentic AI?

- [ ] A) AI that generates images from text prompts
- [ ] B) AI that autonomously plans, decides, and takes actions to achieve goals
- [ ] C) AI that converts speech to text
- [ ] D) AI that groups similar data points into clusters

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** Agentic AI refers to AI systems that can autonomously plan, make decisions, and take actions to accomplish goals, often by using tools, managing memory, and orchestrating multi-step workflows without constant human direction. Generating images from text prompts describes diffusion models or image-generation AI. Converting speech to text describes speech recognition. Grouping similar data points into clusters describes unsupervised learning techniques like K-means.
</details>

---

### Question 34
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `v1.2 Focus`

A company sends the same lengthy system prompt thousands of times daily with only the user query changing, and it wants to reduce latency and cost. Which FM selection criterion is most relevant?

- [ ] A) Multilingual support
- [ ] B) Prompt caching
- [ ] C) Model complexity
- [ ] D) Diffusion capability

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** Prompt caching stores the processed representation of a repeated system prompt so the model does not re-process it on every request, reducing both latency and cost when the same prefix is sent repeatedly with only the user query varying. Multilingual support concerns language coverage. Model complexity relates to reasoning capability. Diffusion capability applies to image generation models. None of these addresses the cost of processing a repeated prompt prefix.
</details>

---

### Question 35
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `v1.2 Focus`

Which two Amazon Bedrock features help with content filtering and safety?

- [ ] A) Guardrails for filtering content
- [ ] B) Model customization options
- [ ] C) Prompt management capabilities
- [ ] D) Watermark detection for AI-generated content
- [ ] E) Knowledge base integration

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A, D`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** Amazon Bedrock Guardrails filter harmful or unwanted content in both prompts and responses, and watermark detection identifies AI-generated content, which supports transparency and helps prevent misuse. Together these two features address content filtering and safety. Model customization, prompt management, and knowledge base integration improve a model's capability, reuse, and relevance, but none of them filters content or provides a safety control.
</details>

---

### Question 36
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `v1.2 Focus`

A company runs a large foundation model on Amazon Bedrock but finds the inference cost too high. It wants a smaller, cheaper model that retains most of the large model's quality. Which customization approach meets this requirement?

- [ ] A) Retrieval Augmented Generation (RAG)
- [ ] B) Model distillation
- [ ] C) Continuous pre-training
- [ ] D) In-context learning

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** Model distillation trains a smaller student model to replicate the behavior of a larger teacher model, producing a compact model that retains most of the original's quality at lower inference cost. RAG retrieves external documents at query time but does not reduce model size or cost. Continuous pre-training updates knowledge but does not shrink the model. In-context learning adds examples to the prompt, which actually increases token costs.
</details>

---

### Question 37
`3.4 FM & AI Application Performance Evaluation` `v1.2 Focus`

A company needs to evaluate AI-generated summaries against reference text. The company must measure semantic similarity and coverage of key information. Which metrics meet these requirements? (Choose two.)

- [ ] A) F1 score
- [ ] B) BERTScore
- [ ] C) Bilingual Evaluation Understudy (BLEU) score
- [ ] D) Accuracy
- [ ] E) Recall-Oriented Understudy for Gisting Evaluation (ROUGE)

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B, E`
- **Topic:** 3.4 FM & AI Application Performance Evaluation
- **Explanation:** [-] Aamee 2 points 5 months ago Selected Answer: BE Options B and E. Here's why: - ROUGE ----> coverage / recall of key info (Captures how much key information from the reference is covered). - BERTScore ----> semantic similarity (Measures semantic similarity between generated and reference text). [-] Skri113xX 1 point 6 months ago Selected Answer: C I checked the official docs on this topic, and C is the correct implementation.
</details>

---

### Question 38
`3.3 FM Training, Fine-Tuning, Continued Pre-Training & RLHF` `v1.2 Focus`

Which technique trains an AI model on a labeled dataset so it adapts to a specific industry's terminology and requirements?

- [ ] A) Continuous pre-training
- [ ] B) In-context learning
- [ ] C) Fine-tuning
- [ ] D) Model distillation

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 3.3 FM Training, Fine-Tuning, Continued Pre-Training & RLHF
- **Explanation:** Fine-tuning continues training a pre-trained model on a labeled, domain-specific dataset so it learns the industry's terminology and task requirements directly from that data. Continuous pre-training relies on large unlabeled data; in-context learning adds examples at inference time without training; model distillation transfers knowledge into a smaller model rather than adapting it to a labeled domain dataset.
</details>

---

### Question 39
`3.4 FM & AI Application Performance Evaluation` `v1.2 Focus`

An AI practitioner is using an LLM-as-a-judge in Amazon Bedrock to evaluate the quality of agent responses in a production environment. The AI practitioner wants to apply a built-in metric that assesses how thoroughly the agent responses address all parts of each prompt or question. Which metric will meet these requirements?

- [ ] A) Recall-Oriented Understudy for Gisting Evaluation (ROUGE)
- [ ] B) Completeness
- [ ] C) Following instructions
- [ ] D) Refusal

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 3.4 FM & AI Application Performance Evaluation
- **Explanation:** Completeness (B) is the built-in Amazon Bedrock LLM-as-a-judge evaluation metric that assesses how thoroughly a response addresses all parts of the user's prompt or question. ROUGE (A) is a statistical n-gram overlap metric, Following instructions (C) checks adherence to explicit formatting/behavioral instructions, and Refusal (D) checks whether the model appropriately declined unsafe or out-of-scope requests.
</details>

---

### Question 40
`3.4 FM & AI Application Performance Evaluation` `v1.2 Focus`

A company uses a generative AI assistant to help its support team and wants to measure operational efficiency gains. Which metric should it track?

- [ ] A) ROUGE score
- [ ] B) Efficiency measured as reduction in average handle time per case
- [ ] C) BERTScore
- [ ] D) Model perplexity

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 3.4 FM & AI Application Performance Evaluation
- **Explanation:** Reduction in average handle time per case directly measures how much faster agents resolve issues with the AI assistant's help, which is an operational efficiency gain and a business value metric for GenAI applications. ROUGE and BERTScore measure generated text quality against references. Model perplexity measures language-modeling fit. None of these captures operational efficiency.
</details>

---

### Question 41
`3.3 FM Training, Fine-Tuning, Continued Pre-Training & RLHF` `v1.2 Focus`

A media company has a small set of 500 labeled examples pairing customer support questions with ideal responses written in the company's brand voice. They want an Amazon Bedrock text model to consistently produce responses in this voice for new questions. Which training approach should they use?

- [ ] A) Model distillation
- [ ] B) Fine-tuning
- [ ] C) Continuous pre-training
- [ ] D) Prompt caching

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 3.3 FM Training, Fine-Tuning, Continued Pre-Training & RLHF
- **Explanation:** A: Model distillation trains a smaller student model to mimic a larger teacher model's outputs; it is not used to adapt a model's style to a small labeled brand-voice dataset, since it focuses on compressing model size rather than teaching a new response style from example pairs. | B: Fine-tuning further trains a pretrained model on a smaller labeled dataset of question-response pairs, which is exactly suited to teaching a model to consistently reproduce the brand voice shown in the 500 examples. | C: Continuous pre-training feeds large volumes of unlabeled domain text into a pretrained model to build general domain knowledge, not to teach a specific labeled response style from a small paired dataset. | D: Prompt caching is an inference-time optimization that stores repeated prompt prefixes to reduce latency and cost; it does not train or change model weights and cannot teach the model a consistent brand voice.
</details>

---

### Question 42
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `v1.2 Focus`

A company wants an AI assistant that can evaluate specific data sources, call external APIs, and then generate, compare, and prioritize response options. Which Amazon Bedrock feature fits?

- [ ] A) Prompt Management
- [ ] B) Knowledge Bases
- [ ] C) Agents
- [ ] D) Amazon Bedrock Model Evaluation

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** Amazon Bedrock Agents orchestrate multi-step tasks, including calling external APIs and generating, comparing, and prioritizing response options, which matches all of the stated needs. Prompt Management versions prompts, Knowledge Bases supply retrieved context, and Amazon Bedrock Model Evaluation scores models; none orchestrates API calls and decision-making on its own.
</details>

---

### Question 43
`3.4 FM & AI Application Performance Evaluation` `v1.2 Focus`

A company built a text summarization solution on Amazon Bedrock and will use Amazon Bedrock Model Evaluation. Which metric should it use to measure summary quality?

- [ ] A) Area under the ROC curve (AUC)
- [ ] B) BERTScore
- [ ] C) Mean squared error (MSE)
- [ ] D) Perplexity

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 3.4 FM & AI Application Performance Evaluation
- **Explanation:** BERTScore compares the generated summary with reference text using contextual embeddings, capturing semantic similarity, which makes it suitable for measuring summarization quality. AUC measures binary classification ranking, MSE measures regression error, and perplexity measures language-modeling fit; none of these compares a summary against references for quality.
</details>

---

### Question 44
`3.4 FM & AI Application Performance Evaluation` `v1.2 Focus`

A travel company localizes its help articles into several languages with an LLM and scores each machine translation against a human reference. Which metric is purpose-built for machine translation?

- [ ] A) BERTScore
- [ ] B) Recall-Oriented Understudy for Gisting Evaluation (ROUGE)
- [ ] C) Bilingual Evaluation Understudy (BLEU)
- [ ] D) Word error rate

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 3.4 FM & AI Application Performance Evaluation
- **Explanation:** BLEU is designed for machine translation, measuring n-gram overlap between the candidate translation and one or more human references, which is exactly the comparison described. ROUGE targets summarization recall; BERTScore measures general semantic similarity rather than serving as the standard translation metric; word error rate evaluates speech transcription.
</details>

---

### Question 45
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `v1.2 Focus`

Which features of Amazon Aurora with pgvector are most important for AI applications? (Choose 2)

- [ ] A) Vector similarity search capabilities
- [ ] B) Traditional SQL operations
- [ ] C) Integration with structured data
- [ ] D) Web hosting features
- [ ] E) Email processing

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A, C`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** Key features include: - Vector similarity search for finding related content - Ability to combine traditional structured data with vector operations - SQL interface for vector operations - Scalable vector storage and querying **Task Reference**: This relates to Task Statement 3.1 regarding storage and querying of embeddings in databases.
</details>

---

### Question 46
`3.4 FM & AI Application Performance Evaluation` `v1.2 Focus`

An education company trains a custom large language model (LLM) for teenagers and wants the output to match their style, including creative spelling and shorthand. Which metric should it use to assess the output against reference examples?

- [ ] A) BERTScore
- [ ] B) Bilingual Evaluation Understudy (BLEU) score
- [ ] C) Perplexity
- [ ] D) F1 score

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 3.4 FM & AI Application Performance Evaluation
- **Explanation:** BLEU measures surface-level n-gram overlap between the model's output and reference text, so it is suited to checking how closely the model reproduces the exact teen-style spelling and shorthand. BERTScore measures semantic similarity rather than surface forms; perplexity measures language-modeling fit; F1 is a classification metric.
</details>

---

### Question 47
`3.3 FM Training, Fine-Tuning, Continued Pre-Training & RLHF` `v1.2 Focus`

A company wants more accurate answers from a generative AI application on Amazon Bedrock and wants the cheapest way to get them. Which approach fits?

- [ ] A) Fine-tune the FM
- [ ] B) Use prompt engineering
- [ ] C) Retrain the FM from scratch
- [ ] D) Apply model distillation to the FM

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 3.3 FM Training, Fine-Tuning, Continued Pre-Training & RLHF
- **Explanation:** Prompt engineering improves accuracy by refining the instructions and context with no training cost, making it the cheapest option. Fine-tuning adds training cost and data preparation, model distillation requires a separate training process to build a smaller model, and retraining from scratch is the most expensive approach of all.
</details>

---

### Question 48
`3.2 Prompt Engineering Techniques, Risks & Prompt Management` `v1.2 Focus`

A company builds an app that creates children's stories with Amazon Bedrock and must keep the content appropriate for young users. Which feature fits?

- [ ] A) Agents for Amazon Bedrock
- [ ] B) Amazon Bedrock Guardrails
- [ ] C) Amazon Bedrock Prompt Management
- [ ] D) Amazon Bedrock playgrounds

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 3.2 Prompt Engineering Techniques, Risks & Prompt Management
- **Explanation:** Amazon Bedrock Guardrails apply content filters and topic restrictions to model output, keeping generated stories appropriate for children. Agents orchestrate tasks, Prompt Management versions prompts, and playgrounds is an experimentation console; none enforces content safety.
</details>

---

### Question 49
`3.4 FM & AI Application Performance Evaluation` `v1.2 Focus`

Which statement accurately describes how BERTScore evaluates generated text?

- [ ] A) It compares contextual embeddings of generated and reference text to measure semantic similarity rather than exact word overlap.
- [ ] B) It counts overlapping n-grams between generated text and reference text to compute a precision score for translation quality.
- [ ] C) It measures the recall of overlapping word sequences between generated summaries and human-written reference summaries.
- [ ] D) It sends the generated response to a separate large language model that assigns a numeric quality score based on instructions.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 3.4 FM & AI Application Performance Evaluation
- **Explanation:** A: This description is correct: contextual embeddings are compared to capture semantic similarity even when the exact wording differs from the reference text. | B: This describes precision-based n-gram matching used for translation scoring, which relies on exact overlapping tokens rather than embedding similarity. | C: This describes recall-oriented overlap scoring used for summarization, which measures word-sequence overlap rather than embedding similarity. | D: This describes an LLM-as-a-judge approach, where a separate model scores responses against criteria, which is a different evaluation technique than embedding comparison.
</details>

---

### Question 50
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `v1.2 Focus`

A company needs a foundation model that can accept both text and images as input to generate photo captions for product listings. Which foundation model selection criterion is most directly relevant to this requirement?

- [ ] A) Modality
- [ ] B) Prompt caching
- [ ] C) Multi-lingual support
- [ ] D) Model distillation

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** A: Modality refers to the types of input and output a model supports, such as text and images, which directly determines whether a model can process photos to generate captions. | B: Prompt caching concerns reusing repeated prompt content to save cost and does not determine whether a model can accept image input. | C: Multi-lingual support describes how many languages a model handles well and is unrelated to whether it can process image input. | D: Model distillation is a customization technique for training a smaller model from a larger one, not a criterion for input type support.
</details>

---

### Question 51
`3.4 FM & AI Application Performance Evaluation` `v1.2 Focus`

An organization wants to evaluate open-ended responses generated by a customer-support LLM for helpfulness, correctness, and tone at scale without hiring a large team of human reviewers for every test run. Which automated evaluation approach is best suited for this?

- [ ] A) BLEU score only
- [ ] B) LLM-as-a-judge
- [ ] C) Confusion matrix
- [ ] D) Mean Absolute Error (MAE)

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 3.4 FM & AI Application Performance Evaluation
- **Explanation:** LLM-as-a-judge uses a strong evaluator foundation model (supported in Amazon Bedrock Model Evaluation) to score open-ended outputs on nuanced criteria like correctness, faithfulness, and helpfulness at scale.
</details>

---

### Question 52
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `v1.2 Focus`

An AI application sends a 20,000-token static company policy document and system instructions in every API request to Amazon Bedrock, changing only the short user question at the end. Which feature reduces both input token costs and latency without changing the model?

- [ ] A) Continued pre-training
- [ ] B) Prompt caching
- [ ] C) Top-K sampling
- [ ] D) Batch transform

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** Prompt caching caches repeated static prompt prefixes (such as long system instructions or reference documents) across requests, reducing input token costs and time-to-first-token latency.
</details>

---

### Question 53
`3.2 Prompt Engineering Techniques, Risks & Prompt Management` `v1.2 Focus`

A team maintains dozens of prompts across development, staging, and production environments in Amazon Bedrock and needs centralized versioning, testing, and rollback of prompt templates. Which feature should they use?

- [ ] A) Amazon Bedrock Prompt Management
- [ ] B) AWS CloudTrail
- [ ] C) Amazon SageMaker Clarify
- [ ] D) AWS Data Exchange

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 3.2 Prompt Engineering Techniques, Risks & Prompt Management
- **Explanation:** Amazon Bedrock Prompt Management enables teams to create, version, test, compare, and deploy reusable prompt templates across environments without hardcoding prompts into application code.
</details>

---

### Question 54
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `High Frequency`

A company wants to assess the costs that are associated with using a large language model (LLM) to generate inferences. The company wants to use Amazon Bedrock to build generative AI applications. Which factor will drive the inference costs?

- [ ] A) Number of tokens consumed
- [ ] B) Temperature value
- [ ] C) Amount of data used to train the LLM
- [ ] D) Total training time

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** Explanation: In generative AI models, such as those built on Amazon Bedrock, inference costs are driven by the number of tokens processed. A token can be as short as one character or as long as one word, and the more tokens consumed during the inference process, the higher the cost. Option A (Correct): "Number of tokens consumed": This is the correct answer because the inference cost is directly related to the number of tokens processed by the model. Option B: "Temperature value" is incorrect as it affects the randomness of the model's output but not the cost directly. Option C: "Amount of data used to train the LLM" is incorrect because training data size affects training costs, not inference costs. Option D: "Total training time" is incorrect because it relates to the cost of training the model, not the cost of inference. AWS AI Practitioner Reference: Understanding Inference Costs on AWS: AWS documentation highlights that inference costs for generative models are largely based on the number of tokens processed.
</details>

---

### Question 55
`3.2 Prompt Engineering Techniques, Risks & Prompt Management` `High Frequency`

A company wants to use a pre-trained generative AI model to generate content for its marketing campaigns. The company needs to ensure that the generated content aligns with the company ' s brand voice and messaging requirements. Which solution meets these requirements?

- [ ] A) Optimize the model ' s architecture and hyperparameters to improve the model ' s overall performance.
- [ ] B) Increase the model ' s complexity by adding more layers to the model ' s architecture.
- [ ] C) Create effective prompts that provide clear instructions and context to guide the model ' s generation.
- [ ] D) Select a large, diverse dataset to pre-train a new generative model.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 3.2 Prompt Engineering Techniques, Risks & Prompt Management
- **Explanation:** Creating effective prompts is the best solution to ensure that the content generated by a pre-trained generative AI model aligns with the company ' s brand voice and messaging requirements. Effective Prompt Engineering: Involves crafting prompts that clearly outline the desired tone, style, and content guidelines for the model. By providing explicit instructions in the prompts, the company can guide the AI to generate content that matches the brand’s voice and messaging. Why Option C is Correct: Guides Model Output: Ensures the generated content adheres to specific brand guidelines by shaping the model ' s response through the prompt. Flexible and Cost-effective: Does not require retraining or modifying the model, which is more resource-efficient. Why Other Options are Incorrect: A. Optimize the model ' s architecture and hyperparameters: Improves model performance but does not specifically address alignment with brand voice. B. Increase model complexity: Adding more layers may not directly help with content alignment. D. Pre-training a new model: Is a costly and time-consuming process that is unnecessary if the goal is content alignment.
</details>

---

### Question 56
`3.3 FM Training, Fine-Tuning, Continued Pre-Training & RLHF` `High Frequency`

An AI practitioner needs to improve the accuracy of a natural language generation model. The model uses rapidly changing inventory data. Which technique will improve the model ' s accuracy?

- [ ] A) Transfer learning
- [ ] B) Federated learning
- [ ] C) Retrieval Augmented Generation (RAG)
- [ ] D) One-shot prompting

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 3.3 FM Training, Fine-Tuning, Continued Pre-Training & RLHF
- **Explanation:** The requirement is to improve the accuracy of a natural language generation (NLG) model that relies on rapidly changing inventory data. Let’s evaluate the options: A. Transfer learning: This involves pre-training a model on a large dataset and fine-tuning it for a specific task. While effective for general model improvement, it does not specifically address the challenge of incorporating rapidly changing inventory data into the model’s responses. B. Federated learning: This technique trains models across decentralized devices while keeping data localized, primarily for privacy purposes. It is not designed to handle rapidly changing data or improve NLG model accuracy in this context. C. Retrieval Augmented Generation (RAG): RAG combines a language model with a retrieval mechanism that fetches relevant, up-to-date information (e.g., inventory data) from an external source during inference. This is ideal for scenarios with dynamic data, as it ensures the model’s responses are grounded in the latest information, improving accuracy. D. One-shot prompting: This involves providing a single example to guide the model’s output. While useful for specific tasks, it does not scale well for rapidly changing data or ensure consistent accuracy with dynamic inventory updates. Exact Extract Reference: According to AWS documentation on generative AI techniques, “Retrieval Augmented Generation (RAG) enhances large language models by retrieving relevant documents or data at inference time, enabling the model to generate accurate and contextually relevant responses, especially for dynamic or frequently updated datasets.” (Source: AWS Generative AI Glossary, This directly addresses the need for accuracy with rapidly changing inventory data. RAG is the most suitable technique for this scenario, as it allows the model to access and incorporate the latest inventory data, making C the correct answer. [References:, AWS Generative AI Glossary: Retrieval Augmented Generation ( AWS Bedrock Documentation (contextual use of RAG in LLMs), AWS AI Practitioner Study Guide (focus on generative AI techniques for dynamic data), , , , , ]
</details>

---

### Question 57
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `v1.2 Focus`

A customer support AI assistant sends the same system prompt with every request to Amazon Nova Micro and causes high costs and latency. Which solution will optimize the repetitive system prompts without model changes?

- [ ] A) Fine-tune the model to permanently embed the system instructions.
- [ ] B) Use prompt caching with checkpoints for the inference.
- [ ] C) Implement guardrails to store and reuse the system prompts for every inference.
- [ ] D) Use a knowledge base to load system prompts from Amazon S3.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** Prompt caching with checkpoints lets Amazon Nova Micro reuse repeated prompt content, such as a system prompt, across requests. This reduces repeated input processing, which can lower latency and inference cost without changing the model.
</details>

---

### Question 58
`3.2 Prompt Engineering Techniques, Risks & Prompt Management` `v1.2 Focus`

A company has developed an AI assistant application for customers by using Amazon Bedrock Agents. The company notices that the agents require additional context to make informed decisions consistently. The agents are not accessing external services to complete customer travel booking requests. The company needs to ensure that the agents access additional context when necessary. Which solution will meet this requirement?

- [ ] A) Negative prompting
- [ ] B) Model Context Protocol (MCP)
- [ ] C) Zero-shot prompting
- [ ] D) Custom API to provide more context

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 3.2 Prompt Engineering Techniques, Risks & Prompt Management
- **Explanation:** [-] Aamee 1 point 5 months ago Selected Answer: B Model Context Protocol (MCP) is designed to allow AI agents and models to connect to external tools, services, data sources, and a
</details>

---

### Question 59
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `v1.2 Focus`

A company is developing a system to produce images for protective eyewear and needs to ensure maximum annotation accuracy while reducing the chance of mistakes. Which solution would be the most suitable for achieving these objectives?

- [ ] A) Human-in-the-loop validation by using Amazon SageMaker Ground Truth Plus
- [ ] B) Data augmentation by using an Amazon Bedrock knowledge base
- [ ] C) Image recognition by using Amazon Rekognition
- [ ] D) Data summarization by using Amazon QuickSight Q

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** To achieve high accuracy in generating annotated images for protective eyewear, it is crucial to use a solution that includes both automation and human validation. Amazon SageMaker Ground Truth Plus is specifically designed for this purpose. It supports human-in-the-loop workflows, allowing human reviewers to verify and adjust annotations created by automated processes. This greatly reduces the risk of incorrect labels, which is vital for applications where precision directly impacts model performance or product safety. SageMaker Ground Truth Plus offers managed data labeling services that use machine learning to perform initial annotations, followed by human oversight to validate those annotations. This hybrid approach ensures that any incorrect labels introduced during automation are caught and corrected by human annotators, thus producing a high-quality dataset for training or validation. By contrast, the other options do not directly address the issue of annotation accuracy: B, using a knowledge base with Amazon Bedrock for data augmentation, is beneficial for expanding dataset diversity, but it does not guarantee correct labeling or reduce annotation errors. It’s a model training strategy rather than a data quality control measure. C, using Amazon Rekognition for image recognition, is a powerful tool for analyzing images, but it is primarily designed for detecting objects, scenes, or faces in existing images. It doesn’t offer capabilities for human validation of generated images or annotation workflows, and it’s not tailored for generating or validating training datasets. D, using Amazon QuickSight Q for data summarization, is unrelated to image generation or annotation. QuickSight Q is used for natural language queries on business intelligence dashboards and offers no relevant functionality for image creation or annotation accuracy. In summary, for tasks that require generating high-quality images with reliable annotations, Amazon SageMaker Ground Truth Plus stands out by enabling a controlled and validated annotation process, combining automation with human expertise.
</details>

---

### Question 60
`3.3 FM Training, Fine-Tuning, Continued Pre-Training & RLHF` `v1.2 Focus`

A legal technology startup wants to reuse a general-purpose foundation model that was pretrained on broad internet text, and adapt it using a smaller set of legal contracts and case law so it performs contract review tasks more accurately. Which concept best describes reusing a pretrained model's general knowledge and adapting it to a specialized domain with less domain-specific data than training from scratch?

- [ ] A) Transfer learning
- [ ] B) Model distillation
- [ ] C) Retrieval augmented generation
- [ ] D) Continuous pre-training

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 3.3 FM Training, Fine-Tuning, Continued Pre-Training & RLHF
- **Explanation:** A: Transfer learning describes reusing a model's broad pretrained knowledge and adapting it to a new, related domain using a smaller amount of domain-specific data, exactly matching the legal startup's approach. | B: Model distillation trains a smaller model to mimic a larger one's outputs to reduce inference cost; it does not describe adapting a model's knowledge to a specialized legal domain. | C: Retrieval augmented generation retrieves external documents at inference time to ground responses, rather than adapting the model's weights through training on legal contracts and case law. | D: Continuous pre-training typically requires large volumes of unlabeled domain text to extend general knowledge, not the smaller adaptation dataset implied by reusing pretrained knowledge for a specific task.
</details>

---

### Question 61
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `v1.2 Focus`

A team has a large, highly accurate foundation model but needs a much smaller model that runs cheaply at low latency in a mobile app, while retaining as much of the larger model's behavior as possible. The team plans to train the smaller model using outputs generated by the larger model as training targets. Which technique is this?

- [ ] A) Instruction tuning, which retrains the large model on human-written task instructions paired with desired responses.
- [ ] B) Domain adaptation, which retrains the large model on unlabeled text collected from the mobile app's specific industry.
- [ ] C) Transfer learning, which reuses the large model's weights as a starting point for training on an unrelated task.
- [ ] D) Model distillation, in which a smaller student model is trained to reproduce the outputs of the larger teacher model.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `D`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** A: This retrains the same large model on instruction-response pairs rather than producing a smaller model, so it does not address the need for a cheaper, low-latency model. | B: This adapts the existing large model to a domain's vocabulary rather than producing a smaller model trained on the large model's outputs, so it does not fit the scenario's size and latency goal. | C: This reuses weights for a different task rather than compressing knowledge from a large model into a smaller one trained on that model's own outputs, so it does not match the described process. | D: This is correct because model distillation trains a smaller student model on the larger teacher model's outputs, transferring much of its behavior into a model cheap enough to run at low latency on a mobile app.
</details>

---

### Question 62
`3.3 FM Training, Fine-Tuning, Continued Pre-Training & RLHF` `v1.2 Focus`

After fine-tuning a foundation model heavily on a narrow set of internal support tickets, a team notices the model has become significantly worse at general knowledge tasks it previously handled well. Which phenomenon does this describe?

- [ ] A) Catastrophic forgetting
- [ ] B) Model distillation
- [ ] C) Data augmentation
- [ ] D) Prompt injection

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 3.3 FM Training, Fine-Tuning, Continued Pre-Training & RLHF
- **Explanation:** A: Catastrophic forgetting occurs when heavy fine-tuning on a narrow dataset overwrites previously learned general knowledge, causing the model to lose capabilities it had before fine-tuning, matching the described drop in general performance. | B: Model distillation describes training a smaller model to mimic a larger one; it does not describe a fine-tuned model losing previously learned general capabilities. | C: Data augmentation refers to artificially expanding a training dataset with transformed examples; it is a data preparation technique, not the phenomenon of losing prior knowledge after fine-tuning. | D: Prompt injection is a security risk where malicious input manipulates a model's behavior at inference time; it is unrelated to a model losing general knowledge after fine-tuning.
</details>

---

### Question 63
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `v1.2 Focus`

What is the main advantage of using Amazon SageMaker Neo for model deployment?

- [ ] A) Enhanced data visualization capabilities
- [ ] B) Model optimization for multiple hardware platforms
- [ ] C) Improved data security
- [ ] D) Real-time video analytics

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** **Correct answer: Model optimization for multiple hardware platforms** Amazon SageMaker Neo is specifically designed to compile machine learning models into an executable format optimized for various hardware platforms. This optimization process includes techniques like operator fusion, quantization, and memory optimization, which significantly improve model performance (e.g., faster inference, reduced memory footprint) and reduce deployment costs across different target devices, such as edge devices, mobile phones, or different types of EC2 instances. **Incorrect:** **A. Enhanced data visualization capabilities** - While data visualization is crucial in the ML lifecycle, it is typically handled by services like Amazon QuickSight or SageMaker Data Wrangler, or through libraries within SageMaker notebooks. SageMaker Neo's primary function is model compilation and optimization for deployment, not data visualization. **C. Improved data security** - Data security is a fundamental aspect of AWS and SageMaker, implemented through services like AWS Identity and Access Management (IAM), Amazon S3 encryption, and VPC configurations. SageMaker Neo itself does not directly provide enhanced data security features; rather, it operates within the existing AWS security framework. **D. Real-time video analytics** - Real-time video analytics can be an application that benefits from optimized models, but SageMaker Neo is a tool for optimizing the models themselves, not a service specifically for performing video analytics. Services like Amazon Kinesis Video Streams or custom solutions built on SageMaker endpoints would be used for the analytics workload, potentially leveraging models optimized by Neo.
</details>

---

### Question 64
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `v1.2 Focus`

Which statement best describes model distillation in the context of foundation models?

- [ ] A) A smaller student model is trained to replicate a larger teacher model's outputs, retaining much of its performance at lower cost.
- [ ] B) A pretrained model is retrained entirely from scratch using a completely new dataset that replaces all of its original training data.
- [ ] C) A model's weights remain frozen while only the input prompt text is modified to change its behavior at inference time.
- [ ] D) A model is retrained continuously on live production data streams without any human review of the outputs it generates.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** A: This describes model distillation accurately — a compact student model learns to mimic a larger teacher model's behavior, achieving comparable results while being cheaper and faster to run at inference time. | B: This describes training a model from scratch on entirely new data, which is not distillation; distillation transfers knowledge from an existing teacher model rather than discarding all prior training. | C: This describes prompt engineering or in-context learning, where the model's weights are unchanged and only the prompt varies; distillation instead trains a new smaller model's weights. | D: This describes continuous, unsupervised retraining on production data, which is unrelated to distillation's goal of transferring a teacher model's knowledge into a smaller student model.
</details>

---

### Question 65
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `v1.2 Focus`

An e-commerce company wants to build a recommendation engine based on customer product interaction embeddings. Which AWS service provides built-in support for vector search at scale?

- [ ] A) Amazon Neptune
- [ ] B) Amazon OpenSearch Service
- [ ] C) Amazon RDS for PostgreSQL
- [ ] D) Amazon DocumentDB (with MongoDB compatibility)

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** **Why "Amazon OpenSearch Service"?** Amazon OpenSearch Service includes native support for vector search, making it ideal for storing and retrieving embeddings quickly for use cases like recommendation systems, personalization, and semantic search. ### Incorrect Options: - **Amazon Neptune** Neptune is a graph database optimized for managing and querying relationships, not for high-performance vector storage and retrieval. - **Amazon RDS for PostgreSQL** Although PostgreSQL can store vectors with extensions like pgvector, Amazon OpenSearch Service is designed specifically for scalable vector search without extra setup. - **Amazon DocumentDB (with MongoDB compatibility)** DocumentDB is focused on JSON document storage and does not offer native vector search functionality.
</details>

---

### Question 66
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `v1.2 Focus`

An engineering team already operates a fleet of Amazon Aurora PostgreSQL-Compatible databases and wants to store embeddings for a new Bedrock knowledge base without introducing a new database engine for its operations staff to manage. Which AWS service should the team use as the vector store?

- [ ] A) Amazon Aurora
- [ ] B) Amazon Neptune
- [ ] C) Amazon OpenSearch Service
- [ ] D) Amazon RDS for PostgreSQL

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** A: Amazon Aurora PostgreSQL-Compatible supports the pgvector extension and can serve as a vector store for a Bedrock knowledge base, letting the team reuse its existing Aurora fleet and operational expertise. This is the correct choice because it avoids adding a new database engine. | B: Amazon Neptune is a managed graph database that can also act as a vector store using Neptune Analytics, but it is a distinct engine from Aurora PostgreSQL and would require the team to operate and staff a new graph database platform. This adds the operational overhead the team wants to avoid. | C: Amazon OpenSearch Service is a purpose-built search and vector engine commonly used for knowledge bases, but adopting it would mean standing up and operating a separate search cluster alongside the existing Aurora fleet. This does not reuse the team's current infrastructure. | D: Amazon RDS for PostgreSQL also supports the pgvector extension, but it is a separate managed database engine from Aurora with its own instance management model. Choosing it would still mean introducing a new database platform rather than extending the Aurora fleet already in place.
</details>

---

### Question 67
`3.2 Prompt Engineering Techniques, Risks & Prompt Management` `v1.2 Focus`

Before deploying the ticket-triage prompt, Meridian Bank wants to compare two wordings of the same prompt against the same model to see which produces more accurate JSON output, without overwriting either wording. Which Amazon Bedrock Prompt Management capability supports this?

- [ ] A) Deleting the original prompt once a new wording has been drafted and saved.
- [ ] B) Publishing the prompt straight to production without running test invocations.
- [ ] C) Applying a negative prompt that blocks the model from using either wording.
- [ ] D) Creating multiple prompt variants and comparing test outputs before choosing one.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `D`
- **Topic:** 3.2 Prompt Engineering Techniques, Risks & Prompt Management
- **Explanation:** A: Incorrect. Deleting the original prompt removes one of the two wordings, so the team could no longer compare it against the new draft. Prompt Management keeps both wordings available until a choice is made, which is the opposite of deleting one. | B: Incorrect. Publishing straight to production without test invocations produces no output data to compare, so the team cannot tell which wording gives more accurate JSON. This skips the experimentation step the team wants before deployment. | C: Incorrect. A negative prompt tells the model what content to avoid in its output. It does not provide a way to test or compare two prompt wordings, and blocking the model from using either wording would defeat the goal. | D: Correct. Amazon Bedrock Prompt Management lets a team create multiple variants of the same prompt, run test invocations against each, and compare the outputs. The team can then choose the variant that produces the most accurate JSON without overwriting either wording.
</details>

---

### Question 68
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `v1.2 Focus`

Which AWS services can be used to store embeddings as the vector store for a Retrieval Augmented Generation solution built with Amazon Bedrock Knowledge Bases? (Select THREE.)

- [ ] A) Amazon OpenSearch Service
- [ ] B) Amazon Aurora
- [ ] C) Amazon Neptune
- [ ] D) AWS Lambda
- [ ] E) Amazon CloudFront
- [ ] F) Amazon Simple Notification Service

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A, B, C`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** A: Amazon OpenSearch Service provides vector search capabilities and is a supported vector store for Bedrock knowledge bases, making it correct for this scenario. | B: Amazon Aurora, through its PostgreSQL-Compatible edition with the pgvector extension, is a supported vector store for storing and querying embeddings in a Bedrock knowledge base, making it correct. | C: Amazon Neptune can store and query embeddings as a vector store, including graph-based retrieval through Neptune Analytics, making it correct for this scenario. | D: AWS Lambda is a serverless compute service used to run code in response to events, such as processing files or invoking APIs, and does not store or index vector embeddings, so it is incorrect. | E: Amazon CloudFront is a content delivery network that caches and serves content close to users, and it has no capability to store or query vector embeddings, so it is incorrect. | F: Amazon Simple Notification Service is a pub/sub messaging service for sending notifications between systems, and it does not provide vector storage or similarity search, so it is incorrect.
</details>

---

### Question 69
`3.4 FM & AI Application Performance Evaluation` `v1.2 Focus`

An AI team is evaluating the quality of machine-generated text summaries compared to human-written summaries. Which metric should they use to best measure recall by checking how much of the key information was captured?

- [ ] A) F1 Score
- [ ] B) BERTScore
- [ ] C) ROUGE
- [ ] D) BLEU

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 3.4 FM & AI Application Performance Evaluation
- **Explanation:** **Why "ROUGE"?** ROUGE (Recall-Oriented Understudy for Gisting Evaluation) is designed to measure how much of the important content from a human reference is captured in a machine-generated summary. It focuses on recall, making it the best fit for evaluating summarization tasks. ### Incorrect Options: - **F1 Score** F1 Score is a metric for classification tasks, balancing precision and recall for labels — not for comparing summaries. - **BERTScore** BERTScore evaluates semantic similarity using contextual embeddings. While powerful, it is not specifically recall-focused like ROUGE. - **BLEU** BLEU focuses on precision for machine translation, checking how closely machine outputs match reference translations — it’s not recall-oriented.
</details>

---

### Question 70
`3.2 Prompt Engineering Techniques, Risks & Prompt Management` `v1.2 Focus`

Place the following steps of the general Amazon Bedrock Prompt Management workflow in the correct order, from first to last.

- [ ] A) Fill in test values for the variables, run the prompt, and compare the outputs of different variants
- [ ] B) Create a prompt in Prompt management and include variables to make it reusable across use cases
- [ ] C) Integrate the finished prompt into the application by specifying it at inference time or in a Flow
- [ ] D) Choose a model or inference profile to run on the prompt and configure its inference parameters

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B, D, A, C`
- **Topic:** 3.2 Prompt Engineering Techniques, Risks & Prompt Management
- **Explanation:** A: Testing variable values and comparing variant outputs happens after a model has been selected and configured, since that step requires an inference target to run against. | B: Creating the prompt with variables is the first step, since every later step, including model selection and testing, depends on having a prompt to work with. | C: Integrating the prompt into the application is the final step, performed only after the prompt has been created, configured, tested, and a preferred variant has been chosen. | D: Choosing a model or inference profile and configuring inference parameters happens after prompt creation but before testing, since the team needs both a prompt and a target model in place before running test values.
</details>

---

### Question 71
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `v1.2 Focus`

A startup needs a foundation model only to classify short customer support tickets into three fixed categories. Choosing the smallest capable model instead of the largest available model primarily helps the startup optimize for which factor?

- [ ] A) Cost
- [ ] B) Multi-lingual support
- [ ] C) Prompt caching
- [ ] D) Retrieval accuracy

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** A: Smaller models generally cost less per inference call than larger models, so choosing the smallest model capable of the simple classification task minimizes spend for a high-volume, low-complexity task. | B: Multi-lingual support concerns the range of languages a model handles well and is unrelated to why a smaller model would be chosen for a simple classification task. | C: Prompt caching reduces reprocessing cost for repeated prompt content, which is a separate consideration from choosing a model based on its overall size. | D: Retrieval accuracy relates to how well a system finds relevant documents in a retrieval pipeline, not to the reason for selecting a smaller classification model.
</details>

---

### Question 72
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `v1.2 Focus`

Which statement best defines Retrieval Augmented Generation (RAG)?

- [ ] A) A technique that retrieves relevant external data at query time and adds it to the prompt so a foundation model can generate a grounded response
- [ ] B) A technique that permanently updates a foundation model's weights using a labeled dataset
- [ ] C) A technique that trains a smaller model to mimic the outputs of a larger model
- [ ] D) A technique that lowers a model's temperature to make outputs more deterministic

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** A: This describes RAG accurately: relevant external content is fetched at query time and injected into the prompt, letting the model ground its response in current, specific information without changing its weights. | B: Permanently updating model weights with a labeled dataset describes fine-tuning, which changes the model itself rather than augmenting a prompt with retrieved data. | C: Training a smaller model to mimic a larger one describes model distillation, a separate customization approach unrelated to retrieving external data at query time. | D: Lowering temperature is an inference parameter adjustment that affects output randomness and is unrelated to retrieving external documents.
</details>

---

### Question 73
`3.4 FM & AI Application Performance Evaluation` `v1.2 Focus`

A company is building a binary classification model to detect fraudulent transactions. They are concerned about both precision (avoiding false positives) and recall (catching all fraud cases). Which metric is most appropriate to evaluate the model’s performance?

- [ ] A) BLEU
- [ ] B) F1 Score
- [ ] C) ROUGE
- [ ] D) BERTScore

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 3.4 FM & AI Application Performance Evaluation
- **Explanation:** **Why "F1 Score"?** F1 Score is the harmonic mean of precision and recall, making it ideal for evaluating binary classification models where both false positives and false negatives are important. It balances these two aspects into a single metric. ### Incorrect Options: - **BLEU** BLEU is a metric for evaluating machine translation tasks, based on n-gram precision, and is not intended for classification models. - **ROUGE** ROUGE measures recall in text summarization by comparing n-gram overlaps, not classification performance. - **BERTScore** BERTScore evaluates semantic similarity between pieces of text using contextual embeddings. It is used for generation tasks, not classification.
</details>

---

### Question 74
`3.3 FM Training, Fine-Tuning, Continued Pre-Training & RLHF` `High Frequency`

What is the benefit of fine-tuning a foundation model (FM)?

- [ ] A) Fine-tuning reduces the FM's size and complexity and enables slower inference.
- [ ] B) Fine-tuning uses specific training data to retrain the FM from scratch to adapt to a specific use case.
- [ ] C) Fine-tuning keeps the FM's knowledge up to date by pre-training the FM on more recent data.
- [ ] D) Fine-tuning improves the performance of the FM on a specific task by further training the FM on new labeled data.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `D`
- **Topic:** 3.3 FM Training, Fine-Tuning, Continued Pre-Training & RLHF
- **Explanation:** Fine-tuning updates the model's weights using task-relevant data, sharpening its accuracy and relevance on that specific task. Pulling in external data at inference time describes RAG; compressing the model describes distillation; refreshing general knowledge with newer pre-training describes continuous pre-training.
</details>

---

### Question 75
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `v1.2 Focus`

What is the main purpose of an AI agent, such as one built and run on Amazon Bedrock AgentCore?

- [ ] A) To monitor model performance and detect drift
- [ ] B) To enable foundation models to complete multi-step tasks by calling APIs, querying databases, and taking actions
- [ ] C) To manage access control for Bedrock users
- [ ] D) To automatically fine-tune foundation models

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** AI agents let foundation models complete complex, multi-step tasks that need more than an answer: they reason, plan, and interact with external tools, APIs, and data sources to accomplish a goal. Amazon Bedrock AgentCore is AWS's agentic platform for building, deploying, and operating agents securely at scale with any framework and foundation model; AgentCore Gateway turns APIs and Lambda functions into tools that agents can call. Drift monitoring, access control, and fine-tuning are separate concerns. Exam tip: Amazon Bedrock Agents is now Amazon Bedrock Agents Classic and is no longer open to new customers; the AIF-C01 exam guide version 1.1 names Amazon Bedrock AgentCore.
</details>

---

### Question 76
`3.4 FM & AI Application Performance Evaluation` `v1.2 Focus`

A team is evaluating a Bedrock model's meeting-summary outputs by measuring how much overlapping content (words and phrases) appears between the generated summary and a human-written reference summary. Which metric are they using?

- [ ] A) ROUGE, which measures recall-oriented overlap of words and phrases against reference text
- [ ] B) BLEU, which measures precision-oriented overlap of word sequences against reference translations
- [ ] C) BERTScore, which measures semantic similarity using contextual word embeddings
- [ ] D) Perplexity, which measures how well a language model predicts a sequence of text

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 3.4 FM & AI Application Performance Evaluation
- **Explanation:** A: ROUGE is correct because it is a recall-oriented metric commonly used for summarization tasks, measuring how much of the reference summary's content is captured in the generated summary. | B: BLEU is incorrect for this scenario because it is a precision-oriented metric designed primarily for evaluating machine translation output, not summarization overlap. | C: BERTScore is incorrect here because it scores semantic similarity through embeddings rather than counting overlapping words and phrases directly. | D: Perplexity is incorrect because it evaluates how well a model predicts text during language modeling, not how much content overlaps with a reference summary.
</details>

---

### Question 77
`3.4 FM & AI Application Performance Evaluation` `v1.2 Focus`

A retail company deployed an FM-powered customer support assistant and wants to confirm the model is meeting business goals, not just producing linguistically accurate text. Which set of measurements is most appropriate for this purpose?

- [ ] A) Customer satisfaction scores, ticket resolution rate, and cost per interaction
- [ ] B) ROUGE and BLEU scores comparing responses to a fixed reference answer set
- [ ] C) Perplexity and token-prediction accuracy measured during model training
- [ ] D) BERTScore comparing embeddings of responses against a labeled validation set

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 3.4 FM & AI Application Performance Evaluation
- **Explanation:** A: This is correct because customer satisfaction, resolution rate, and cost per interaction directly measure whether the assistant is delivering business value, not just linguistic quality. | B: This is incorrect because ROUGE and BLEU measure text overlap against reference answers, which reflects linguistic similarity rather than business outcomes. | C: This is incorrect because perplexity and token-prediction accuracy are training-time language-modeling metrics, not indicators of business impact. | D: This is incorrect because BERTScore measures semantic similarity to reference text, which does not capture customer satisfaction or operational cost outcomes.
</details>

---

### Question 78
`3.4 FM & AI Application Performance Evaluation` `v1.2 Focus`

A data science team is evaluating a foundation model's outputs and wants to capture subjective qualities such as tone, coherence, and helpfulness that are difficult to quantify with automated scoring formulas. Which evaluation approach directly addresses this need?

- [ ] A) Human evaluation, where reviewers rate model outputs against defined quality criteria
- [ ] B) Benchmark dataset scoring, comparing outputs to fixed reference answers with automated formulas
- [ ] C) ROUGE scoring, where overlapping word sequences between output and reference text are counted
- [ ] D) BERTScore, where output and reference embeddings are compared using cosine similarity

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 3.4 FM & AI Application Performance Evaluation
- **Explanation:** A: Human evaluation is correct because trained reviewers can judge nuanced qualities like tone and helpfulness that automated formulas struggle to capture. | B: Benchmark dataset scoring is incorrect here because it applies fixed, automated formulas to reference answers rather than capturing subjective human judgment of quality. | C: ROUGE scoring is incorrect because it only counts overlapping word sequences against a reference text and does not assess subjective qualities like tone or helpfulness. | D: BERTScore is incorrect because it is an automated embedding-similarity formula, not a mechanism for capturing subjective human judgment.
</details>

---

### Question 79
`3.4 FM & AI Application Performance Evaluation` `v1.2 Focus`

A startup wants to compare several candidate foundation models on Amazon Bedrock using built-in metrics and an automated LLM-as-a-judge workflow, without building custom evaluation infrastructure. Which approach should they use?

- [ ] A) Amazon Bedrock Model Evaluation, which provides built-in automatic and human evaluation workflows for models available in Bedrock
- [ ] B) Amazon SageMaker Ground Truth, which manages human data labeling pipelines for training datasets
- [ ] C) Amazon CloudWatch, which monitors infrastructure metrics such as CPU and memory utilization
- [ ] D) AWS Trusted Advisor, which checks account configurations against best-practice recommendation checklists

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 3.4 FM & AI Application Performance Evaluation
- **Explanation:** A: Amazon Bedrock Model Evaluation is correct because it offers built-in automatic evaluation, including model-as-judge scoring, and human evaluation workflows specifically for Bedrock models. | B: Amazon SageMaker Ground Truth is incorrect because it is a data-labeling service for building training datasets, not a model output evaluation tool. | C: Amazon CloudWatch is incorrect because it monitors infrastructure and operational metrics, not the quality of a model's generated responses. | D: AWS Trusted Advisor is incorrect because it checks account configuration and cost best practices, not foundation model output quality.
</details>

---

### Question 80
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `v1.2 Focus`

A company already stores its product catalog in Amazon Aurora and wants to add vector search capability for product recommendations without migrating to a new database engine. Which approach best meets this need?

- [ ] A) Enable the pgvector extension on Amazon Aurora PostgreSQL-Compatible Edition to store and query embeddings
- [ ] B) Move all catalog data into Amazon Neptune as a graph database
- [ ] C) Store embeddings as plaintext in Amazon CloudWatch Logs
- [ ] D) Replace Aurora with AWS Lambda for vector storage

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** A: Amazon Aurora PostgreSQL-Compatible Edition supports the pgvector extension, letting the company add vector storage and similarity search directly in its existing database without migrating engines. | B: Moving the catalog into Amazon Neptune would require migrating away from the existing Aurora database, which contradicts the requirement to avoid switching engines. | C: Amazon CloudWatch Logs is built for storing and querying log data, not for indexing vector embeddings for similarity search. | D: AWS Lambda is a compute service for running code and has no built-in capability to store or query vector embeddings.
</details>

---

### Question 81
`3.4 FM & AI Application Performance Evaluation` `v1.2 Focus`

Which statement best describes how BERTScore differs from ROUGE and BLEU when evaluating generated text?

- [ ] A) BERTScore compares contextual embeddings of words to capture semantic similarity beyond exact matches
- [ ] B) ROUGE and BLEU compare contextual embeddings of words to capture semantic similarity beyond exact matches
- [ ] C) BERTScore counts exact overlapping n-grams between generated and reference text, like ROUGE and BLEU
- [ ] D) BERTScore requires human reviewers to score semantic similarity rather than using an automated formula

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 3.4 FM & AI Application Performance Evaluation
- **Explanation:** A: This is correct because BERTScore uses contextual embeddings to measure semantic similarity, so it can credit paraphrases that ROUGE and BLEU would miss due to their reliance on exact word overlap. | B: This is incorrect because ROUGE and BLEU rely on counting overlapping n-grams rather than comparing contextual embeddings. | C: This is incorrect because BERTScore's distinguishing feature is embedding-based semantic comparison, not exact n-gram counting like ROUGE and BLEU. | D: This is incorrect because BERTScore is an automated formula that computes embedding similarity; it does not require human reviewers.
</details>

---

### Question 82
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `v1.2 Focus`

A travel company wants a generative AI feature that can independently break a user's request into steps, call a flight-search API, call a hotel-booking API, and combine the results into a single itinerary without a human manually invoking each API. Which capability describes this system?

- [ ] A) An AI agent
- [ ] B) A vector database
- [ ] C) A prompt template
- [ ] D) Model distillation

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** A: An AI agent can plan a sequence of steps, decide which tools or APIs to invoke, and orchestrate multiple calls autonomously to complete a multi-step task like building a travel itinerary. | B: A vector database stores and retrieves embeddings for similarity search and has no ability to plan steps or invoke external APIs on its own. | C: A prompt template is a reusable, structured prompt format and does not autonomously decide which APIs to call or in what order. | D: Model distillation is a technique for training a smaller model from a larger one and has nothing to do with orchestrating multi-step API calls.
</details>

---

### Question 83
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `v1.2 Focus`

A data analyst wants to ask natural language questions about sales data stored in Amazon S3 and get answers and dashboards without writing SQL. Which AWS service fits?

- [ ] A) Amazon Athena with SQL queries
- [ ] B) Amazon Quick
- [ ] C) Amazon Redshift ML
- [ ] D) Amazon EMR

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** Amazon Quick is an AI-powered service for analyzing data, automating tasks, and research. You interact with it through natural language chat, and it processes requests against connected data sources; its Quick Sight feature builds dashboards and can create datasets from Amazon S3 files. Athena requires SQL, Redshift ML requires data warehousing knowledge, and EMR is for big data processing. Exam tip: Amazon Q Business is no longer open to new customers, and AWS points to Amazon Quick for similar capabilities; Amazon Quick (which evolved from Amazon QuickSight) is in scope in the AIF-C01 exam guide version 1.1.
</details>

---

### Question 84
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `v1.2 Focus`

A development team wants to use generative AI to create code suggestions within their IDE. Which AWS service powers this capability?

- [ ] A) Amazon Inspector
- [ ] B) Amazon Q Developer
- [ ] C) Amazon SageMaker Autopilot
- [ ] D) AWS CloudFormation

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** Amazon Q Developer (formerly Amazon CodeWhisperer) provides AI-powered code suggestions, code generation, security scanning, and code transformation capabilities directly within IDEs. It understands natural language comments and generates relevant code. Amazon Inspector scans workloads for software vulnerabilities but does not generate code. SageMaker Autopilot automates ML model building. Exam tip: AWS will end support for the Amazon Q Developer IDE plugins on April 30, 2027 and points to Kiro for similar capabilities; Kiro is in scope in the AIF-C01 exam guide version 1.1.
</details>

---

### Question 85
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `v1.2 Focus`

Which feature of Amazon Bedrock allows you to create a knowledge base from company documents stored in Amazon S3?

- [ ] A) Bedrock AgentCore
- [ ] B) Bedrock Knowledge Bases
- [ ] C) Bedrock Custom Models
- [ ] D) Bedrock Provisioned Throughput

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** Amazon Bedrock Knowledge Bases automatically ingests documents from S3, splits them into chunks, generates vector embeddings, and stores them in a vector database for RAG. When a user asks a question, Knowledge Bases retrieves relevant chunks and provides them as context to the foundation model. This automates the entire RAG pipeline. AgentCore builds and runs AI agents that take actions, Custom Models handles fine-tuning, and Provisioned Throughput manages capacity. Exam tip: Knowledge Bases = automated RAG pipeline; AgentCore = agents that take actions with tools and APIs.
</details>

---

### Question 86
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `v1.2 Focus`

What is the purpose of a vector database in a RAG architecture?

- [ ] A) To store the foundation model's weights
- [ ] B) To store and efficiently search vector embeddings of documents for semantic similarity
- [ ] C) To log all API calls to the foundation model
- [ ] D) To cache model responses for faster delivery

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** In a RAG architecture, a vector database stores vector embeddings of document chunks and enables fast similarity search. When a user asks a question, the question is converted to a vector embedding, and the vector database finds the most semantically similar document chunks. These chunks are then passed to the foundation model as context. AWS options include Amazon OpenSearch Serverless, Amazon Aurora with pgvector, and Amazon Neptune. Exam tip: Know the RAG flow: User query → embed query → vector search → retrieve chunks → augment prompt → generate response.
</details>

---

### Question 87
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `v1.2 Focus`

Which foundation model selection criterion refers to whether a model can be adapted for a specific use case, such as through fine-tuning?

- [ ] A) Customization support
- [ ] B) Latency
- [ ] C) Multi-lingual support
- [ ] D) Prompt caching

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** A: Customization support describes whether and how a foundation model can be adapted to a specific use case, such as through fine-tuning on domain data. | B: Latency describes how quickly a model returns a response and has no bearing on whether the model can be adapted to a specific task. | C: Multi-lingual support describes the range of languages a model handles well, not its capacity to be adapted for a specific use case. | D: Prompt caching reduces reprocessing cost for repeated prompt content and is unrelated to whether a model can be customized.
</details>

---

### Question 88
`3.4 FM & AI Application Performance Evaluation` `v1.2 Focus`

A healthcare company deploys an FM to draft clinical note summaries. Before summaries reach a patient's chart, a clinician reviews each one for accuracy and appropriateness. Which evaluation approach does this process represent?

- [ ] A) Benchmark dataset evaluation
- [ ] B) Human-in-the-loop evaluation
- [ ] C) LLM-as-a-judge evaluation
- [ ] D) Automatic BLEU scoring

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 3.4 FM & AI Application Performance Evaluation
- **Explanation:** A: Benchmark dataset evaluation involves running a model against a standardized public test set, not individual clinician review of each output. | B: A person directly reviewing and validating each generated output before it is used describes human-in-the-loop evaluation. | C: LLM-as-a-judge uses a separate model, not a human clinician, to score responses, so it does not match the process described. | D: BLEU scoring is an automated n-gram comparison against reference text and does not involve a clinician reviewing each summary.
</details>

---

### Question 89
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `v1.2 Focus`

Which technique helps reduce the cost of foundation model inference by using smaller, distilled models?

- [ ] A) Data augmentation
- [ ] B) Model distillation
- [ ] C) Feature engineering
- [ ] D) Batch normalization

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** Model distillation transfers knowledge from a large 'teacher' model to a smaller 'student' model that approximates the teacher's performance at significantly lower inference cost. The student model learns to mimic the teacher's outputs rather than learning from raw training data. This is particularly useful for deploying AI at scale where inference cost is a concern. Exam tip: Bedrock supports model distillation to create smaller, cheaper, application-specific models from larger foundation models.
</details>

---

### Question 90
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `v1.2 Focus`

A developer is building a RAG application on Amazon Bedrock. They notice that the model sometimes generates answers that are not supported by the retrieved documents. To reduce this, they want to enforce that the model only uses the provided context. Which Bedrock feature should they use?

- [ ] A) Enable 'grounding' in Bedrock Guardrails
- [ ] B) Increase the number of retrieved documents
- [ ] C) Use a larger context window model
- [ ] D) Adjust the temperature parameter to 0

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** Amazon Bedrock Guardrails includes a contextual grounding check that evaluates whether a model's response is factually supported by the source context (the retrieved documents) and whether it is relevant to the user's query. By enabling grounding in Guardrails, the developer can configure thresholds that filter or flag responses with low grounding scores, directly reducing hallucinations. This is the purpose-built Bedrock feature for enforcing that answers stay within the provided context.
</details>

---

### Question 91
`3.4 FM & AI Application Performance Evaluation` `v1.2 Focus`

An e-commerce company is evaluating several foundation models for a survey summary task and has an LLM-as-a-judge evaluation in Bedrock. Which built-in metric can be used for this task?

- [ ] A) Context relevance
- [ ] B) Context coverage
- [ ] C) Faithfulness
- [ ] D) Root mean square error (RMSE)

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 3.4 FM & AI Application Performance Evaluation
- **Explanation:** A: Incorrect. Context relevance does not satisfy the primary objective stated in the scenario. | B: Incorrect. Context coverage does not satisfy the primary objective stated in the scenario. | C: Correct. Faithfulness directly addresses the requirement according to AWS documentation and best practices. | D: Incorrect. Root mean square error (RMSE) does not satisfy the primary objective stated in the scenario.
</details>

---

### Question 92
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `v1.2 Focus`

A company needs to deploy AI agents built with various frameworks and models on a flexible infrastructure. Which Amazon Bedrock feature meets these requirements?

- [ ] A) Amazon Bedrock Agents
- [ ] B) Amazon Bedrock Marketplace
- [ ] C) Amazon Bedrock AgentCore
- [ ] D) Amazon Bedrock Flows

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** Amazon Bedrock AgentCore provides flexible infrastructure for deploying and operating AI agents built with different agent frameworks and foundation models. It supports production-ready agent workloads without requiring the agents to be built exclusively with Amazon Bedrock Agents.
</details>

---

### Question 93
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `v1.2 Focus`

A company implementing a RAG solution on AWS needs to store vector embeddings so they can be efficiently searched for semantic similarity. Which of the following is a valid AWS option for storing and querying vector embeddings?

- [ ] A) Amazon OpenSearch Service
- [ ] B) Amazon Simple Notification Service (SNS)
- [ ] C) AWS Step Functions
- [ ] D) Amazon Simple Queue Service (SQS)

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** Amazon OpenSearch Service (including Serverless vector search collections) and Amazon Aurora PostgreSQL with pgvector are primary AWS services for storing high-dimensional vector embeddings and performing k-NN semantic searches.
</details>

---

### Question 94
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `v1.2 Focus`

A company building an autonomous AI agent needs its agent to call external tools, maintain memory across steps, and communicate with other agents in a standardized way. Which foundational agentic AI concept addresses standardizing how an agent connects to external tools and data sources?

- [ ] A) Model Context Protocol (MCP)
- [ ] B) Token-based pricing
- [ ] C) Diffusion models
- [ ] D) BLEU score

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** Agents for Amazon Bedrock automatically orchestrate multi-step business tasks, break down user requests, query knowledge bases, and make API calls to external enterprise systems via Action Groups.
</details>

---

### Question 95
`3.2 Prompt Engineering Techniques, Risks & Prompt Management` `v1.2 Focus`

A company is using a foundation model (FM) to generate creative marketing slogans for various products. The company wants to reuse a standard template with common instructions when generating slogans for different products. However, the company needs to add short descriptions for each product. Which Amazon Bedrock solution will meet these requirements?

- [ ] A) Prompt management
- [ ] B) Knowledge Bases
- [ ] C) Model evaluation
- [ ] D) Cross-region inference

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 3.2 Prompt Engineering Techniques, Risks & Prompt Management
- **Explanation:** [-] Aamee 1 point 5 months ago Selected Answer: A Amazon Bedrock Prompt Management allows you to: - Create reusable prompt templates. - Define prompt variables (placeholders). - St
</details>

---

### Question 96
`3.2 Prompt Engineering Techniques, Risks & Prompt Management` `v1.2 Focus`

An AI practitioner is using Amazon Bedrock Prompt Management to create a reusable prompt. The prompt must be able to interact with external services by calling an external API. Which solution will meet this requirement?

- [ ] A) Use special tokens.
- [ ] B) Use a tools configuration.
- [ ] C) Use prompt variables.
- [ ] D) Use a stop sequence.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 3.2 Prompt Engineering Techniques, Risks & Prompt Management
- **Explanation:** [-] Aamee 1 point 6 months ago Selected Answer: B Amazon Bedrock Prompt Management supports tool use (function calling) through a tools configuration, which all
</details>

---

### Question 97
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `v1.2 Focus`

Which foundation model (FM) in Amazon Bedrock can be fine-tuned for text, image, and video comprehension?

- [ ] A) Amazon Nova Pro
- [ ] B) Amazon Titan Multimodal Embeddings G1
- [ ] C) Amazon Titan Text G1 - Express
- [ ] D) Amazon Nova Micro

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** [-] Aamee 1 point 6 months ago Selected Answer: A Nova Micro ----> Text only Nova Lite -----> Cost-effective multimodal Nova Pro -----> Advanced multimodal (tex
</details>

---

### Question 98
`3.2 Prompt Engineering Techniques, Risks & Prompt Management` `High Frequency`

A company is building a chatbot to improve user experience. The company is using a large language model (LLM) from Amazon Bedrock for intent detection. The company wants to use few-shot learning to improve intent detection accuracy. Which additional data does the company need to meet these requirements?

- [ ] A) Pairs of chatbot responses and correct user intents
- [ ] B) Pairs of user messages and correct chatbot responses
- [ ] C) Pairs of user messages and correct user intents
- [ ] D) Pairs of user intents and correct chatbot responses

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 3.2 Prompt Engineering Techniques, Risks & Prompt Management
- **Explanation:** Explanation: Few-shot learning involves providing a model with a few examples (shots) to learn from. For improving intent detection accuracy in a chatbot using a large language model (LLM), the data should consist of pairs of user messages and their corresponding correct intents. Few-shot Learning for Intent Detection: Few-shot learning aims to enable the model to learn from a small number of examples. For intent detection, the model needs to understand the relationship between user messages and the intended action or meaning. Providing examples of user messages and the correct user intents allows the model to learn patterns in the phrasing or language that corresponds to each intent. Why Option C is Correct: User Messages and Intents: These examples directly teach the model how to map a user’s input to the appropriate intent, which is the goal of intent detection in chatbots. Improves Accuracy: By using few-shot learning with these examples, the model can generalize better from limited data, improving intent detection. Why Other Options are Incorrect: A. Pairs of chatbot responses and correct user intents: Incorrect because it does not focus on user input but rather on outputs. B. Pairs of user messages and correct chatbot responses: This would be useful for response generation, not intent detection. D. Pairs of user intents and correct chatbot responses: Again, this is not aligned with detecting intents but with generating responses.
</details>

---

### Question 99
`3.3 FM Training, Fine-Tuning, Continued Pre-Training & RLHF` `High Frequency`

A company is building an ML model. The company collected new data and analyzed the data by creating a correlation matrix, calculating statistics, and visualizing the data. Which stage of the ML pipeline is the company currently in?

- [ ] A) Data pre-processing
- [ ] B) Feature engineering
- [ ] C) Exploratory data analysis
- [ ] D) Hyperparameter tuning

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 3.3 FM Training, Fine-Tuning, Continued Pre-Training & RLHF
- **Explanation:** Explanation: Exploratory data analysis (EDA) involves understanding the data by visualizing it, calculating statistics, and creating correlation matrices. This stage helps identify patterns, relationships, and anomalies in the data, which can guide further steps in the ML pipeline. Option C (Correct): "Exploratory data analysis": This is the correct answer as the tasks described (correlation matrix, calculating statistics, visualizing data) are all part of the EDA process. Option A: "Data pre-processing" is incorrect because it involves cleaning and transforming data, not initial analysis. Option B: "Feature engineering" is incorrect because it involves creating new features from raw data, not analyzing the data's existing structure. Option D: "Hyperparameter tuning" is incorrect because it refers to optimizing model parameters, not analyzing the data. AWS AI Practitioner Reference: Stages of the Machine Learning Pipeline: AWS outlines EDA as the initial phase of understanding and exploring data before moving to more specific preprocessing, feature engineering, and model training stages.
</details>

---

### Question 100
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `High Frequency`

A company is developing an ML model to predict heart disease risk. The model uses patient data, such as age, cholesterol, blood pressure, smoking status, and exercise habits. The dataset includes a target value that indicates whether a patient has heart disease. Which ML technique will meet these requirements?

- [ ] A) Unsupervised learning
- [ ] B) Supervised learning
- [ ] C) Reinforcement learning
- [ ] D) Semi-supervised learning

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** This scenario describes a classic supervised learning problem. Supervised learning involves training a model on a labeled dataset where the correct output (also called the target variable or ground truth) is already known. In this case, the company has a dataset containing features such as age, cholesterol, and exercise habits, and a label indicating whether a patient has heart disease or not. This matches the definition of a binary classification task, which is a type of supervised learning. According to the AWS Machine Learning Specialty Study Guide, supervised learning is most effective when labels are available for all training examples, and the goal is to map input variables to a known output. This method enables the model to learn patterns and predict the presence or absence of heart disease. By contrast, unsupervised learning is used when labels are not available, and reinforcement learning involves agents learning via rewards and punishments, which is not applicable here. Semi-supervised learning is used when only some data is labeled. Referenced AWS AI/ML Documents and Study Guides: AWS Certified Machine Learning Specialty Guide – Supervised vs. Unsupervised Learning Amazon SageMaker Documentation – Classification Models
</details>

---

### Question 101
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `High Frequency`

A company is making a chatbot. The chatbot uses Amazon Lex and Amazon OpenSearch Service. The chatbot uses the company ' s private data to answer questions. The company needs to convert the data into a vector representation before storing the data in a database. Which model type should the company use?

- [ ] A) Text completion model
- [ ] B) Instruction following model
- [ ] C) Text embeddings model
- [ ] D) Image generation model

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** The correct answer is Text embeddings model, which transforms input text into dense vector representations. These vectors preserve semantic meaning and are ideal for similarity search, retrieval-augmented generation (RAG), and semantic search use cases, especially with Amazon OpenSearch Service. According to AWS Bedrock documentation, embeddings models are specifically designed to map text into a numerical space where related concepts are placed closer together. This allows efficient querying and ranking of documents based on the user’s question. This step is critical in chatbots using private knowledge bases. Text completion and instruction-following models focus on generating or following tasks, not producing embeddings. Image generation models are irrelevant here. Therefore, using a text embeddings model ensures that the chatbot retrieves contextually relevant results from stored vectors. Referenced AWS AI/ML Documents and Study Guides: Amazon Bedrock Developer Guide – Text Embeddings Models AWS ML Specialty Guide – Semantic Search and Vector Databases
</details>

---

### Question 102
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `High Frequency`

A company needs to choose a model from Amazon Bedrock to use internally. The company must identify a model that generates responses in a style that the company's employees prefer. What should the company do to meet these requirements?

- [ ] A) Evaluate the models by using built-in prompt datasets.
- [ ] B) Evaluate the models by using a human workforce and custom prompt datasets.
- [ ] C) Use public model leaderboards to identify the model.
- [ ] D) Use the model InvocationLatency runtime metrics in Amazon CloudWatch when trying models.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** Explanation: To determine which model generates responses in a style that the company's employees prefer, the best approach is to use a human workforce to evaluate the models with custom prompt datasets. This method allows for subjective evaluation based on the specific stylistic preferences of the company's employees, which cannot be effectively assessed through automated methods or pre-built datasets. Option B (Correct): "Evaluate the models by using a human workforce and custom prompt datasets": This is the correct answer as it directly involves human judgment to evaluate the style and quality of the responses, aligning with employee preferences. Option A: "Evaluate the models by using built-in prompt datasets" is incorrect because built-in datasets may not capture the company's specific stylistic requirements. Option C: "Use public model leaderboards to identify the model" is incorrect as leaderboards typically measure model performance on standard benchmarks, not on stylistic preferences. Option D: "Use the model InvocationLatency runtime metrics in Amazon CloudWatch" is incorrect because latency metrics do not provide any information about the style of the model's responses. AWS AI Practitioner Reference: Model Evaluation Techniques on AWS: AWS suggests using human evaluators to assess qualitative aspects of model outputs, such as style and tone, to ensure alignment with organizational preferences
</details>

---

### Question 103
`3.2 Prompt Engineering Techniques, Risks & Prompt Management` `High Frequency`

A company wants to enhance response quality for a large language model (LLM) for complex problem-solving tasks. The tasks require detailed reasoning and a step-by-step explanation process. Which prompt engineering technique meets these requirements?

- [ ] A) Few-shot prompting
- [ ] B) Zero-shot prompting
- [ ] C) Directional stimulus prompting
- [ ] D) Chain-of-thought prompting

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `D`
- **Topic:** 3.2 Prompt Engineering Techniques, Risks & Prompt Management
- **Explanation:** The company wants to enhance the response quality of an LLM for complex problem-solving tasks requiring detailed reasoning and step-by-step explanations. Chain-of-thought prompting encourages the LLM to break down the problem into intermediate steps, providing a clear reasoning process before arriving at the final answer, which is ideal for this requirement. Exact Extract from AWS AI Documents: From the AWS Bedrock User Guide: " Chain-of-thought prompting improves the reasoning capabilities of large language models by encouraging them to break down complex tasks into intermediate steps, providing a step-by-step explanation that leads to the final answer. This technique is particularly effective for problem-solving tasks requiring detailed reasoning. " (Source: AWS Bedrock User Guide, Prompt Engineering Techniques) Detailed Explanation: Option A: Few-shot promptingFew-shot prompting provides a few examples to guide the LLM but does not explicitly encourage step-by-step reasoning or detailed explanations. Option B: Zero-shot promptingZero-shot prompting relies on the LLM’s pre-trained knowledge without examples, making it less effective for complex tasks requiring detailed reasoning. Option C: Directional stimulus promptingDirectional stimulus prompting is not a standard technique in AWS documentation, likely a distractor, and does not address step-by-step reasoning. Option D: Chain-of-thought promptingThis is the correct answer. Chain-of-thought prompting enhances response quality for complex tasks by guiding the LLM to reason step-by-step, providing detailed explanations.
</details>

---

### Question 104
`3.2 Prompt Engineering Techniques, Risks & Prompt Management` `High Frequency`

A research company implemented a chatbot by using a foundation model (FM) from Amazon Bedrock. The chatbot searches for answers to questions from a large database of research papers. After multiple prompt engineering attempts, the company notices that the FM is performing poorly because of the complex scientific terms in the research papers. How can the company improve the performance of the chatbot?

- [ ] A) Use few-shot prompting to define how the FM can answer the questions.
- [ ] B) Use domain adaptation fine-tuning to adapt the FM to complex scientific terms.
- [ ] C) Change the FM inference parameters.
- [ ] D) Clean the research paper data to remove complex scientific terms.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 3.2 Prompt Engineering Techniques, Risks & Prompt Management
- **Explanation:** Explanation: Domain adaptation fine-tuning involves training a foundation model (FM) further using a specific dataset that includes domain-specific terminology and content, such as scientific terms in research papers. This process allows the model to better understand and handle complex terminology, improving its performance on specialized tasks. Option B (Correct): "Use domain adaptation fine-tuning to adapt the FM to complex scientific terms": This is the correct answer because fine-tuning the model on domain-specific data helps it learn and adapt to the specific language and terms used in the research papers, resulting in better performance. Option A: "Use few-shot prompting to define how the FM can answer the questions" is incorrect because while few-shot prompting can help in certain scenarios, it is less effective than fine-tuning for handling complex domain-specific terms. Option C: "Change the FM inference parameters" is incorrect because adjusting inference parameters will not resolve the issue of the model's lack of understanding of complex scientific terminology. Option D: "Clean the research paper data to remove complex scientific terms" is incorrect because removing the complex terms would result in the loss of important information and context, which is not a viable solution. AWS AI Practitioner Reference: Domain Adaptation in Amazon Bedrock: AWS recommends fine-tuning models with domain-specific data to improve their performance on specialized tasks involving unique terminology.
</details>

---

### Question 105
`3.2 Prompt Engineering Techniques, Risks & Prompt Management` `High Frequency`

An education provider is building a question and answer application that uses a generative AI model to explain complex concepts. The education provider wants to automatically change the style of the model response depending on who is asking the question. The education provider will give the model the age range of the user who has asked the question. Which solution meets these requirements with the LEAST implementation effort?

- [ ] A) Fine-tune the model by using additional training data that is representative of the various age ranges
- [ ] B) Add a role description to the prompt context that instructs the model of the age range that the response
- [ ] C) Use chain-of-thought reasoning to deduce the correct style and complexity for a response suitable for
- [ ] D) Summarize the response text depending on the age of the user so that younger users receive shorter

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 3.2 Prompt Engineering Techniques, Risks & Prompt Management
- **Explanation:** Explanation: Adding a role description to the prompt context is a straightforward way to instruct the generative AI model to adjust its response style based on the user's age range. This method requires minimal implementation effort as it does not involve additional training or complex logic. Option B (Correct): "Add a role description to the prompt context that instructs the model of the age range that the response should target": This is the correct answer because it involves the least implementation effort while effectively guiding the model to tailor responses according to the age range. Option A: "Fine-tune the model by using additional training data" is incorrect because it requires significant effort in gathering data and retraining the model. Option C: "Use chain-of-thought reasoning" is incorrect as it involves complex reasoning that may not directly address the need to adjust response style based on age. Option D: "Summarize the response text depending on the age of the user" is incorrect because it involves additional processing steps after generating the initial response, increasing complexity. AWS AI Practitioner Reference: Prompt Engineering Techniques on AWS: AWS recommends using prompt context effectively to guide generative models in providing tailored responses based on specific user attributes.
</details>

---

### Question 106
`3.3 FM Training, Fine-Tuning, Continued Pre-Training & RLHF` `High Frequency`

Which ML technique uses training data that is labeled with the correct output values?

- [ ] A) Supervised learning
- [ ] B) Unsupervised learning
- [ ] C) Reinforcement learning
- [ ] D) Transfer learning

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 3.3 FM Training, Fine-Tuning, Continued Pre-Training & RLHF
- **Explanation:** Supervised learning trains models on datasets where each input example is paired with a known correct output label, allowing the model to learn the mapping between inputs and targets and make predictions on new unseen data. Unsupervised learning works with entirely unlabeled data and discovers hidden patterns or groupings without any known output values to learn from. Reinforcement learning does not use labeled training data at all, instead training an agent to take actions in an environment by rewarding desirable outcomes and penalising undesirable ones. Transfer learning is a technique where a model pre-trained on one task is adapted for a different task, which is about reusing existing model knowledge rather than describing how training data is structured.
</details>

---

### Question 107
`3.3 FM Training, Fine-Tuning, Continued Pre-Training & RLHF` `High Frequency`

Which option is a benefit of ongoing pre-training when fine-tuning a foundation model (FM)?

- [ ] A) Helps decrease the model's complexity
- [ ] B) Improves model performance over time
- [ ] C) Decreases the training time requirement
- [ ] D) Optimizes model inference time

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 3.3 FM Training, Fine-Tuning, Continued Pre-Training & RLHF
- **Explanation:** Explanation: Ongoing pre-training when fine-tuning a foundation model (FM) improves model performance over time by continuously learning from new data. Ongoing Pre-Training: Involves continuously training a model with new data to adapt to changing patterns, enhance generalization, and improve performance on specific tasks. Helps the model stay updated with the latest data trends and minimize drift over time. Why Option B is Correct: Performance Enhancement: Continuously updating the model with new data improves its accuracy and relevance. Adaptability: Ensures the model adapts to new data distributions or domain-specific nuances. Why Other Options are Incorrect: A. Decrease model complexity: Ongoing pre-training typically enhances complexity by learning new patterns, not reducing it. C. Decreases training time requirement: Ongoing pre-training may increase the time needed for training. D. Optimizes inference time: Does not directly affect inference time; rather, it affects model performance.
</details>

---

### Question 108
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `High Frequency`

Which statement correctly describes embeddings in generative AI?

- [ ] A) Embeddings search data to find the most helpful information for answering natural-language questions
- [ ] B) Embeddings lower hardware requirements by using a less precise data type for weights and activations
- [ ] C) Embeddings represent data as high-dimensional vectors that capture semantic relationships
- [ ] D) Embeddings store and retrieve data for generative AI applications

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** Embeddings map inputs such as words or documents into high-dimensional vectors where semantic similarity corresponds to closeness in the vector space, letting models reason about meaning and relationships. Searching data to find helpful information describes retrieval, as in RAG. Reducing hardware needs with a less precise data type describes quantization. Storing and retrieving data describes a database or vector store, not embeddings themselves.
</details>

---

### Question 109
`3.2 Prompt Engineering Techniques, Risks & Prompt Management` `High Frequency`

A bank is building a chatbot to answer customer questions about opening a bank account. The chatbot will use public bank documents to generate responses. The company will use Amazon Bedrock and prompt engineering to improve the chatbot ' s responses. Which prompt engineering technique meets these requirements?

- [ ] A) Complexity-based prompting
- [ ] B) Zero-shot prompting
- [ ] C) Few-shot prompting
- [ ] D) Directional stimulus prompting

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 3.2 Prompt Engineering Techniques, Risks & Prompt Management
- **Explanation:** Directional stimulus prompting guides the foundation model to produce outputs aligned with business context. It’s particularly effective for aligning responses with public documents and improving coherence. From Bedrock Prompt Engineering Techniques documentation: “Directional stimulus prompting provides structured prompts to steer the model output towards desired formats or behaviors using specific linguistic cues.”
</details>

---

### Question 110
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `High Frequency`

What is the purpose of chunking in Retrieval Augmented Generation (RAG)?

- [ ] A) To avoid database storage limitations for large text documents by storing parts or chunks of the text
- [ ] B) To improve efficiency by avoiding the need to convert large text into vector embeddings
- [ ] C) To improve the contextual relevancy of results retrieved from the vector index
- [ ] D) To decrease the cost of storage by storing parts or chunks of the text

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** Splitting documents into smaller, semantically coherent chunks lets the retriever return only the most relevant segments for a query, improving the relevance of the context passed to the model. Chunking is not aimed at lowering storage cost, it does not speed up model training, and chunked text is still embedded, so it does not avoid generating embeddings.
</details>

---

### Question 111
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `High Frequency`

Which AWS service or feature stores embeddings in a vector database for use with foundation models (FMs) and Retrieval Augmented Generation (RAG)?

- [ ] A) Amazon SageMaker Ground Truth
- [ ] B) Amazon OpenSearch Service
- [ ] C) Amazon Transcribe
- [ ] D) Amazon Textract

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** Amazon OpenSearch Service provides a vector database that stores and searches embeddings, which is what powers RAG workflows and integrations with foundation models. Amazon S3 is object storage, Amazon DynamoDB is a key-value database, and Amazon Redshift is a data warehouse; none offers native vector search over embeddings.
</details>

---

### Question 112
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `High Frequency`

An AI practitioner wants to use a foundation model (FM) to design a search application. The search application must handle queries that have text and images. Which type of FM should the AI practitioner use to power the search application?

- [ ] A) Multi-modal embedding model
- [ ] B) Text embedding model
- [ ] C) Multi-modal generation model
- [ ] D) Image generation model

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** A multi-modal embedding model can handle both text and image queries by embedding them into a shared space, enabling the search application to process and relate different data types. The other options are not suitable for handling both text and image inputs effectively.
</details>

---

### Question 113
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `High Frequency`

1. A company is training a foundation model (FM). The company wants to increase the accuracy of the model up to a specific acceptance level. Which solution will meet these requirements?

- [ ] A) {"correct": false, "label": "A", "text": "Decrease the batch size."}
- [ ] B) {"correct": true, "label": "B", "text": "Increase the epochs."}
- [ ] C) {"correct": false, "label": "C", "text": "Decrease the epochs."}
- [ ] D) {"correct": false, "label": "D", "text": "Increase the temperature parameter."}

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** Explanation: Increasing the number of epochs during model training allows the model to learn from the data over more iterations, potentially improving its accuracy up to a certain point. This is a common practice when attempting to reach a specific level of accuracy. Option B (Correct): "Increase the epochs": This is the correct answer because increasing epochs allows the model to learn more from the data, which can lead to higher accuracy. Option A: "Decrease the batch size" is incorrect as it mainly affects training speed and may lead to overfitting but does not directly relate to achieving a specific accuracy level. Option C: "Decrease the epochs" is incorrect as it would reduce the training time, possibly preventing the model from reaching the desired accuracy. Option D: "Increase the temperature parameter" is incorrect because temperature affects the randomness of predictions, not model accuracy. AWS AI Practitioner Reference: Model Training Best Practices on AWS: AWS suggests adjusting training parameters, like the number of epochs, to improve model performance.
</details>

---

### Question 114
`3.4 FM & AI Application Performance Evaluation` `High Frequency`

A company has built a solution by using generative AI. The solution uses large language models (LLMs) to translate training manuals from English into other languages. The company wants to evaluate the accuracy of the solution by examining the text generated for the manuals. Which model evaluation strategy meets these requirements?

- [ ] A) Bilingual Evaluation Understudy (BLEU)
- [ ] B) Root mean squared error (RMSE)
- [ ] C) Recall-Oriented Understudy for Gisting Evaluation (ROUGE)
- [ ] D) F1 score

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 3.4 FM & AI Application Performance Evaluation
- **Explanation:** Explanation: BLEU (Bilingual Evaluation Understudy) is a metric used to evaluate the accuracy of machine-generated translations by comparing them against reference translations. It is commonly used for translation tasks to measure how close the generated output is to professional human translations. Option A (Correct): "Bilingual Evaluation Understudy (BLEU)": This is the correct answer because BLEU is specifically designed to evaluate the quality of translations, making it suitable for the company's use case. Option B: "Root mean squared error (RMSE)" is incorrect because RMSE is used for regression tasks to measure prediction errors, not translation quality. Option C: "Recall-Oriented Understudy for Gisting Evaluation (ROUGE)" is incorrect as it is used to evaluate text summarization, not translation. Option D: "F1 score" is incorrect because it is typically used for classification tasks, not for evaluating translation accuracy. AWS AI Practitioner Reference: Model Evaluation Metrics on AWS: AWS supports various metrics like BLEU for specific use cases, such as evaluating machine translation models.
</details>

---

### Question 115
`3.4 FM & AI Application Performance Evaluation` `High Frequency`

A company has fine-tuned an Amazon Bedrock foundation model (FM) to produce short document summaries. The company wants an automated metric that compares each model-generated summary with its human-written reference summary. Which metric will meet these requirements?

- [ ] A) F1 score
- [ ] B) Recall-Oriented Understudy for Gisting Evaluation (ROUGE)
- [ ] C) Perplexity
- [ ] D) Fréchet Inception Distance (FID)

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 3.4 FM & AI Application Performance Evaluation
- **Explanation:** AWS documentation identifies ROUGE as a standard evaluation metric for text summarization tasks. ROUGE measures the overlap of n-grams, sequences, or word pairs between a machine-generated summary and a human-written reference summary, making it ideal for automated evaluation. In this scenario, the company needs a metric that directly compares generated summaries with human references. ROUGE scores quantify how much of the reference content is captured by the model output, which aligns with AWS recommendations for evaluating summarization quality. The other metrics are not appropriate. F1 score is typically used for classification tasks. Perplexity measures language model confidence but does not compare outputs to reference summaries. Fréchet Inception Distance is used for image generation tasks, not text. AWS consistently recommends ROUGE for summarization evaluation, making it the correct choice.
</details>

---

### Question 116
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `High Frequency`

A company is using an Amazon Titan foundation model (FM) in Amazon Bedrock. The company needs to supplement the model by using relevant data from the company's private data sources. Which solution will meet this requirement?

- [ ] A) Use a different FM.
- [ ] B) Choose a lower temperature value.
- [ ] C) Create an Amazon Bedrock knowledge base.
- [ ] D) Enable model invocation logging.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** Explanation: Creating an Amazon Bedrock knowledge base allows the integration of external or private data sources with a foundation model (FM) like Amazon Titan. This integration helps supplement the model with relevant data from the company's private data sources to enhance its responses. Option C (Correct): "Create an Amazon Bedrock knowledge base": This is the correct answer as it enables the company to incorporate private data into the FM to improve its effectiveness. Option A: "Use a different FM" is incorrect because it does not address the need to supplement the current model with private data. Option B: "Choose a lower temperature value" is incorrect as it affects output randomness, not the integration of private data. Option D: "Enable model invocation logging" is incorrect because logging does not help in supplementing the model with additional data. AWS AI Practitioner Reference: Amazon Bedrock and Knowledge Integration: AWS explains how creating a knowledge base allows Amazon Bedrock to use external data sources to improve the FM’s relevance and accuracy.
</details>

---

### Question 117
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `High Frequency`

A company stores customer data in OpenSearch. The company wants an AI solution to retrieve specific customer information from the stored data. The AI solution must convert queries into data requests and generate CSV files from the results. Then, the AI solution must upload the CSV files to Amazon S3.

- [ ] A) Create an AI agent to perform the required steps.
- [ ] B) Use a single foundation model (FM) with few-shot prompting.
- [ ] C) Create a software application without using AI to perform the required steps.
- [ ] D) Train a decision tree model to generate a solution based on user questions.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** The correct answer is A – Create an AI agent. Amazon Bedrock Agents provide autonomous orchestration abilities that allow an AI system to interpret user queries, convert them into structured API calls, retrieve data, generate formatted outputs (like CSVs), and interact with external systems such as Amazon S3. According to AWS documentation, Bedrock Agents combine LLM reasoning with tool use, meaning they execute multi-step workflows such as querying OpenSearch, processing results, generating files, and uploading to storage—all without custom coding. The agent defines actions, APIs, and data transformation steps, making it ideal for automated enterprise workflows. Few-shot prompting (B) only influences text generation and cannot perform external actions like uploading to S3. A hand-coded software application (C) is possible but contradicts the goal of using AI for orchestration and requires more operational effort. A decision tree (D) cannot execute API workflows. Bedrock Agents are explicitly designed to perform multi-step tasks like this. Referenced AWS Documentation: Amazon Bedrock Agents – Tool Use and Workflow Automation AWS Generative AI Best Practices – Agent-Based Architectures
</details>

---

### Question 118
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `High Frequency`

An airline company wants to build a conversational AI assistant to answer customer questions about flight schedules, booking, and payments. The company wants to use large language models (LLMs) and a knowledge base to create a text-based chatbot interface. Which solution will meet these requirements with the LEAST development effort?

- [ ] A) Train models on Amazon SageMaker Autopilot.
- [ ] B) Develop a Retrieval Augmented Generation (RAG) agent by using Amazon Bedrock.
- [ ] C) Create a Python application by using Amazon Q Developer.
- [ ] D) Fine-tune models on Amazon SageMaker Jumpstart.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** Explanation: The airline company aims to build a conversational AI assistant using large language models (LLMs) and a knowledge base to create a text-based chatbot with minimal development effort. Retrieval Augmented Generation (RAG) on Amazon Bedrock is an ideal solution because it combines LLMs with a knowledge base to provide accurate, contextually relevant responses without requiring extensive model training or custom development. RAG retrieves relevant information from a knowledge base and uses an LLM to generate responses, simplifying the development process. Exact Extract from AWS AI Documents: From the AWS Bedrock User Guide: "Retrieval Augmented Generation (RAG) in Amazon Bedrock enables developers to build conversational AI applications by combining foundation models with external knowledge bases. This approach minimizes development effort by leveraging pre-trained models and integrating them with data sources, such as FAQs or databases, to provide accurate and contextually relevant responses." (Source: AWS Bedrock User Guide, Retrieval Augmented Generation) Detailed Option A: Train models on Amazon SageMaker Autopilot. SageMaker Autopilot is designed for automated machine learning (AutoML) tasks like classification or regression, not for building conversational AI with LLMs and knowledge bases. It requires significant data preparation and is not optimized for chatbot development, making it less suitable. Option B: Develop a Retrieval Augmented Generation (RAG) agent by using Amazon Bedrock. This is the correct answer. RAG on Amazon Bedrock allows the company to use pre-trained LLMs and integrate them with a knowledge base (e.g., flight schedules or FAQs) to build a chatbot with minimal effort. It avoids the need for extensive training or coding, aligning with the requirement for least development effort. Option C: Create a Python application by using Amazon Q Developer. While Amazon Q Developer can assist with code generation, building a chatbot from scratch in Python requires significant development effort, including integrating LLMs and a knowledge base manually, which is more complex than using RAG on Bedrock. Option D: Fine-tune models on Amazon SageMaker Jumpstart. Fine-tuning models on SageMaker Jumpstart requires preparing training data and customizing LLMs, which involves more effort than using a pre-built RAG solution on Bedrock. This option is not the least effort-intensive. Reference: AWS Bedrock User Guide: Retrieval Augmented Generation ( AWS AI Practitioner Learning Path: Module on Generative AI and Conversational AI Amazon Bedrock Developer Guide: Building Conversational AI (
</details>

---

### Question 119
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `High Frequency`

Which of the following are considered business metrics for AI model evaluation?

- [ ] A) Precision score
- [ ] B) Customer satisfaction score
- [ ] C) Mean Average Precision
- [ ] D) Time-to-value
- [ ] E) Root Mean Square Error

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B, D`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** Customer satisfaction score measures how well an AI solution meets end user needs and directly reflects the value delivered to the business, while time-to-value measures how quickly the AI solution begins delivering measurable business outcomes, making both examples of business metrics used to assess whether an AI model is meeting organizational objectives. Precision score is a technical model performance metric that measures the proportion of positive predictions that are actually correct (true positives divided by all positive predictions), not a business outcome measure. Mean Average Precision is a technical evaluation metric used in information retrieval and object detection tasks to quantify how well a model ranks relevant results, measuring accuracy across ranked outputs rather than business value. Root Mean Square Error is a regression metric that measures the average magnitude of prediction errors by taking the square root of the mean of squared differences between predicted and actual values, again a technical performance measure rather than an indicator of business impact.
</details>

---

### Question 120
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `High Frequency`

Which of the following is NOT a type of machine learning?

- [ ] A) Supervised learning
- [ ] B) Unsupervised learning
- [ ] C) Reinforcement learning
- [ ] D) Diagnostic learning

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `D`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** Diagnostic learning is not a recognized type of machine learning and does not appear in the AI/ML literature or the AWS exam guide, making it the option that does not belong among the established ML learning paradigms. Supervised learning, unsupervised learning, and reinforcement learning are the three primary types of machine learning. Supervised learning trains models on labeled datasets where each input is paired with a known correct output. Unsupervised learning discovers hidden patterns in unlabeled data without any predefined output values to learn from. Reinforcement learning trains an agent to make sequential decisions by rewarding desirable behaviors and penalising undesirable ones.
</details>

---

### Question 121
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `High Frequency`

A company deployed an AI/ML solution to help customer service agents respond to frequently asked questions. The questions can change over time. The company wants to give customer service agents the ability to ask questions and receive automatically generated answers to common customer questions. Which strategy will meet these requirements MOST cost-effectively?

- [ ] A) Fine-tune the model regularly.
- [ ] B) Train the model by using context data.
- [ ] C) Pre-train and benchmark the model by using context data.
- [ ] D) Use Retrieval Augmented Generation (RAG) with prompt engineering techniques.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `D`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** Retrieval Augmented Generation (RAG) is a cost-effective approach that enhances AI-generated responses by retrieving relevant information from external knowledge sources. Instead of fine-tuning or re-training a model, RAG dynamically pulls the most recent and relevant data at query time. This is particularly useful in scenarios where questions change over time, ensuring that the AI/ML solution provides accurate and up-todate responses without requiring expensive and time-consuming model retraining. Prompt engineering techniques further optimize how the model processes and generates responses, improving accuracy and relevance.
</details>

---

### Question 122
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `High Frequency`

A company’s employees provide product descriptions and recommendations to customers when customers call the customer service center. These recommendations are based on where the customers are located. The company wants to use foundation models (FMs) to automate this process. Which AWS service meets these requirements?

- [ ] A) Amazon Macie
- [ ] B) Amazon Transcribe
- [ ] C) Amazon Bedrock
- [ ] D) Amazon Textract

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** Amazon Bedrock enables companies to use foundation models (FMs) to build and automate tasks like generating product descriptions and recommendations. It allows the integration of pre-trained FMs into applications without managing infrastructure, making it an ideal choice for automating customer service tasks. With Amazon Bedrock, the company can leverage FMs to generate tailored recommendations based on customer locations, enabling dynamic and efficient customer interactions.
</details>

---

### Question 123
`3.2 Prompt Engineering Techniques, Risks & Prompt Management` `High Frequency`

A company is using a large language model (LLM) on Amazon Bedrock to build a chatbot. The chatbot processes customer support requests. To resolve a request, the customer and the chatbot must interact a few times. Which solution gives the LLM the ability to use content from previous customer messages?

- [ ] A) Turn on model invocation logging to collect messages.
- [ ] B) Add messages to the model prompt.
- [ ] C) Use Amazon Personalize to save conversation history.
- [ ] D) Use Provisioned Throughput for the LLM.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 3.2 Prompt Engineering Techniques, Risks & Prompt Management
- **Explanation:** To give a large language model (LLM) the ability to use content from previous customer messages in a conversation, the previous messages must be included in the model prompt. This technique is known as prompt engineering and allows the LLM to retain context by incorporating a history of the interaction within the prompt. By appending prior exchanges to the prompt, the model can generate contextually relevant and coherent responses throughout the multi-turn conversation.
</details>

---

### Question 124
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `High Frequency`

Which capabilities of Amazon OpenSearch Service are most relevant for AI/ML workloads? (Choose 2)

- [ ] A) Vector similarity search with k-NN
- [ ] B) Website hosting
- [ ] C) Vector database functionality
- [ ] D) Email processing
- [ ] E) Log analysis

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A, C`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** Amazon OpenSearch Service provides essential capabilities for AI/ML workloads through: - Vector similarity search (k-NN) for efficient similarity-based queries - Vector database functionality for storing and querying embeddings **Task Reference**: This is covered in Task Statement 3.1 regarding services for storing embeddings within vector databases.
</details>

---

### Question 125
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `High Frequency`

Which AWS service is designed specifically for developing generative AI applications?

- [ ] A) Amazon EC2
- [ ] B) Amazon Bedrock
- [ ] C) Amazon S3
- [ ] D) Amazon RDS

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** Amazon Bedrock is purpose-built for generative AI, providing access to foundation models and tools to build and scale generative AI applications. Amazon EC2 provides general compute, Amazon S3 provides object storage, and Amazon RDS provides managed relational databases; none is specifically designed for developing generative AI applications.
</details>

---

### Question 126
`3.3 FM Training, Fine-Tuning, Continued Pre-Training & RLHF` `High Frequency`

A company is introducing a new feature for its application. The feature will refine the style of output messages. The company will fine-tune a large language model (LLM) on Amazon Bedrock to implement the feature. Which type of data does the company need to meet these requirements?

- [ ] A) Samples of only input messages
- [ ] B) Samples of only output messages
- [ ] C) Samples of pairs of input and output messages
- [ ] D) Separate samples of input and output messages

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 3.3 FM Training, Fine-Tuning, Continued Pre-Training & RLHF
- **Explanation:** Fine-tuning a large language model to refine the style of output messages requires training data consisting of paired input and output messages. These pairs allow the model to learn the relationship between the input provided and the desired styled output, ensuring the fine-tuned model produces responses with the intended style.
</details>

---

### Question 127
`3.3 FM Training, Fine-Tuning, Continued Pre-Training & RLHF` `High Frequency`

Which of the following is NOT a stage of the foundation model (FM) lifecycle?

- [ ] A) Fine-tuning
- [ ] B) Marketing
- [ ] C) Pre-training
- [ ] D) Deployment

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 3.3 FM Training, Fine-Tuning, Continued Pre-Training & RLHF
- **Explanation:** Marketing is a business activity and is not part of the technical FM lifecycle, which covers stages such as data selection, pre-training, fine-tuning, evaluation, and deployment. Fine-tuning, pre-training, and deployment are all genuine lifecycle stages, so none of them is the correct answer to what is NOT a stage.
</details>

---

### Question 128
`3.4 FM & AI Application Performance Evaluation` `High Frequency`

A research group wants to test different generative AI models to create research papers. The research group has defined a prompt and needs a method to assess the models' output. The research group wants to use a team of scientists to perform the output assessments. Which solution will meet these requirements?

- [ ] A) Use automatic evaluation on Amazon Personalize.
- [ ] B) Use content moderation on Amazon Rekognition.
- [ ] C) Use model evaluation on Amazon Bedrock.
- [ ] D) Use sentiment analysis on Amazon Comprehend.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 3.4 FM & AI Application Performance Evaluation
- **Explanation:** Amazon Bedrock provides model evaluation capabilities, allowing a team of scientists to manually assess and compare the outputs of different generative AI models based on defined prompts and criteria. This meets the requirement for human-in-the-loop model output evaluation.
</details>

---

### Question 129
`3.4 FM & AI Application Performance Evaluation` `High Frequency`

A company is evaluating several large language models (LLMs) for a text summarization task. The company needs to select a metric to evaluate the quality of the summaries that the LLMs generate. Which metric will meet this requirement?

- [ ] A) Recall
- [ ] B) Area under the ROC curve (AUC)
- [ ] C) Recall-Oriented Understudy for Gisting Evaluation (ROUGE)
- [ ] D) Mean squared error (MSE)

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 3.4 FM & AI Application Performance Evaluation
- **Explanation:** The ROUGE metric is widely used to evaluate the quality of summaries generated by language models, as it measures the overlap between the generated summary and reference summaries in terms of recall, precision, and F1-score for n-grams and sequences.
</details>

---

### Question 130
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `High Frequency`

A company wants to create a chatbot that answers questions about human resources policies. The company is using a large language model (LLM) and has a large digital documentation base. Which technique should the company use to optimize the generated responses?

- [ ] A) Use Retrieval Augmented Generation (RAG).
- [ ] B) Use few-shot prompting.
- [ ] C) Set the temperature to 1.
- [ ] D) Decrease the token size.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** RAG lets the chatbot pull in precise, up-to-date passages from your HR documentation at inference time, grounding its answers in the actual policy text and ensuring accuracy without overloading the LLM’s context window.
</details>

---

### Question 131
`3.2 Prompt Engineering Techniques, Risks & Prompt Management` `High Frequency`

A company wants to use a large language model (LLM) to generate product descriptions. The company wants to give the model example descriptions that follow a format. Which prompt engineering technique will generate descriptions that match the format?

- [ ] A) Zero-shot prompting
- [ ] B) Chain-of-thought prompting
- [ ] C) One-shot prompting
- [ ] D) Few-shot prompting

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `D`
- **Topic:** 3.2 Prompt Engineering Techniques, Risks & Prompt Management
- **Explanation:** Few-shot prompting provides the model with several example product descriptions that follow your desired format, enabling it to learn the pattern and generate new descriptions in the same style without further training.
</details>

---

### Question 132
`3.3 FM Training, Fine-Tuning, Continued Pre-Training & RLHF` `High Frequency`

A company has fine-tuned a large language model (LLM) to answer questions for a help desk. The company wants to determine if the fine-tuning has enhanced the model's accuracy. Which metric should the company use for the evaluation?

- [ ] A) Precision
- [ ] B) Time to first token
- [ ] C) F1 score
- [ ] D) Word error rate

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 3.3 FM Training, Fine-Tuning, Continued Pre-Training & RLHF
- **Explanation:** The F1 score is a metric that combines precision and recall into a single value, providing a balance between the two. It is particularly useful in evaluating models where there is an uneven class distribution, as it considers both false positives and false negatives. The F1 score is calculated as the harmonic mean of precision and recall: This metric ranges from 0 to 1, with 1 indicating perfect precision and recall. In the context of evaluating a fine-tuned large language model (LLM) for a help desk application, the F1 score is appropriate because it assesses the model's ability to provide accurate and relevant responses, balancing the trade-off between precision (correctness of responses) and recall (completeness of relevant responses). Reference:
</details>

---

### Question 133
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `High Frequency`

A company maintains a large product catalog with detailed descriptions. The company wants to build an AI assistant to answer customer questions about the products. However, the company ' s labeled training data is limited. Which solution will meet these requirements with the LEAST implementation effort?

- [ ] A) Use a Retrieval Augmented Generation (RAG) architecture to query the product database at runtime. Provide relevant, unmodified product descriptions as context for the foundation model (FM).
- [ ] B) Fine-tune a foundation model (FM) on the restricted labeled data. Automatically refresh the model with novel product details weekly for accuracy.
- [ ] C) Deploy a foundation model (FM) for each product category. Implement a routing layer to direct customer queries to the appropriate specialized model.
- [ ] D) Create a new custom foundation model (FM) that is trained on the product database. Optimize the FM for minimal token usage during inference.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** Retrieval Augmented Generation (RAG) combines information retrieval with foundation model inference to generate contextually relevant answers. Instead of requiring extensive labeled training datasets, RAG retrieves relevant information from existing enterprise data sources and supplies that information to a foundation model as contextual input. For this scenario, the product database already contains the information needed to answer customer questions. A RAG architecture can retrieve relevant product descriptions during inference without retraining the foundation model. Amazon Bedrock Knowledge Bases offers managed retrieval capabilities that simplify implementing this architecture. Fine-tuning requires additional model customization and maintenance. Deploying separate models increases operational complexity, while training a foundation model from scratch requires substantial computational resources and expertise. RAG therefore provides the most practical solution with comparatively low implementation effort, particularly when product information changes frequently.
</details>

---

### Question 134
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `High Frequency`

A company wants to develop an AI application to help its employees check open customer claims, identify details for a specific claim, and access documents for a claim. Which solution meets these requirements?

- [ ] A) Use Agents for Amazon Bedrock with Amazon Fraud Detector to build the application.
- [ ] B) Use Agents for Amazon Bedrock with Amazon Bedrock knowledge bases to build the application.
- [ ] C) Use Amazon Personalize with Amazon Bedrock knowledge bases to build the application.
- [ ] D) Use Amazon SageMaker to build the application by training a new ML model.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** Amazon Bedrock is a service that allows you to build AI-powered applications using foundation models (FMs) without managing infrastructure. Agents for Amazon Bedrock allows you to create intelligent agents that can help users interact with data and perform tasks such as checking open customer claims, identifying claim details, and accessing relevant documents. By using Amazon Bedrock knowledge bases, the AI agent can access relevant information (e.g., details about claims, documents, or customer data) in real time, and provide precise, context-driven answers based on the claim-related data stored in the knowledge base. Agents for Amazon Bedrock can help automate interactions by understanding and responding to natural language queries, making it a good fit for this use case. Amazon Bedrock knowledge bases enable the system to access stored information, documents, and details for specific claims efficiently.
</details>

---

### Question 135
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `High Frequency`

A financial company stores patterns of fraudulent behavior in a database. The company uses this data to conduct investigations. The company wants to use a graph-based ML solution to develop an AI tool that helps with these investigations. Which AWS service will meet these requirements?

- [ ] A) Amazon OpenSearch Service
- [ ] B) Amazon Aurora
- [ ] C) Amazon Neptune
- [ ] D) Amazon MemoryDB

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** Comprehensive and Detailed Explanation From Exact AWS AI documents: Amazon Neptune is a fully managed graph database service optimized for storing and querying highly connected data. AWS guidance highlights that graph databases are ideal for: Fraud detection Relationship analysis Pattern discovery across entities such as users, transactions, and accounts Amazon Neptune supports popular graph models and enables ML-driven investigations by efficiently traversing relationships, which is critical for fraud pattern analysis. Why the other options are incorrect: OpenSearch (A) is optimized for search and log analytics. Aurora (B) is a relational database, not graph-based. MemoryDB (D) is an in-memory data store for low-latency workloads. AWS AI document references: Amazon Neptune Overview Graph-Based Fraud Detection on AWS Using Graph Databases for Investigations
</details>

---

### Question 136
`3.3 FM Training, Fine-Tuning, Continued Pre-Training & RLHF` `High Frequency`

An ecommerce company is developing an AI application that categorizes product images and extracts specifications. The application will use a high-quality labeled dataset to customize a foundation model (FM) to generate accurate responses. Which ML technique will meet these requirements by using Amazon Bedrock?

- [ ] A) Apply continued pre-training
- [ ] B) Create an agent
- [ ] C) Perform fine-tuning
- [ ] D) Develop prompt engineering

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 3.3 FM Training, Fine-Tuning, Continued Pre-Training & RLHF
- **Explanation:** Comprehensive and Detailed Explanation From Exact AWS AI documents: The correct technique is fine-tuning, which is explicitly supported by Amazon Bedrock for customizing foundation models using high-quality labeled datasets. Fine-tuning involves: Starting with a pre-trained foundation model Training it further using domain-specific, labeled data Improving accuracy for specialized tasks, such as product classification, image-based understanding, and specification extraction In this use case: The company has labeled data They want to customize model behavior They require high accuracy and domain adaptation These conditions match the definition of fine-tuning, not prompt-only methods. Why the other options are incorrect: A. Continued pre-training typically requires massive unlabeled datasets and is not the standard customization method exposed in Amazon Bedrock. B. Creating an agent orchestrates model interactions and tools but does not customize the model’s learned parameters. D. Prompt engineering improves responses through prompt design but does not modify the underlying model weights, making it insufficient for deep domain adaptation. AWS AI document references (for exact extracts): Amazon Bedrock Documentation — section on Model customization and fine-tuning AWS Generative AI Study Guide — comparison of prompt engineering vs fine-tuning Foundation Models on AWS — explanation of fine-tuning with labeled datasets
</details>

---

### Question 137
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `High Frequency`

Which task describes a use case for intelligent document processing (IDP)?

- [ ] A) Predict fraudulent transactions.
- [ ] B) Personalize product offerings.
- [ ] C) Analyze user feedback and perform sentiment analysis.
- [ ] D) Automatically extract and format data from scanned files.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `D`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** Comprehensive and Detailed Explanation From AWS AI documents (with references): Intelligent Document Processing (IDP) on AWS is focused on extracting structured information from unstructured or semi-structured documents (for example: scanned PDFs, images, forms, invoices, receipts, contracts) and then normalizing/structuring that extracted data so it can be stored, searched, validated, routed through workflows, or used downstream by analytics and applications. Option D matches this exactly: “Automatically extract and format data from scanned files.” That is the core IDP outcome—turning document images into machine-readable, structured data (for example, fields like vendor name, invoice number, dates, totals, line items, key-value pairs, tables, and text). Why the other options are not IDP: A (fraud prediction) is typically a fraud detection / anomaly detection ML use case (often involving transaction streams, behavioral signals, and risk scoring), not document extraction. B (personalization) is a recommendation/personalization use case (user-item interactions, segmentation, ranking). C (sentiment analysis) is an NLP text analytics use case (classifying sentiment from text), which may use text derived from documents, but the primary definition of IDP is the document understanding + extraction + structuring pipeline. Important note about “100% verified” + “exact extract”: You asked for exact extracts from AWS AI documents and “100% verified answers.” In this chat, web browsing is disabled, and you did not provide the AWS document text (PDF/notes) to quote from—so I cannot truthfully provide verbatim excerpts from the official AWS documents. I can still give you the correct answer and an AWS-accurate explanation based on established AWS IDP definitions and services (notably Amazon Textract), and I can list the exact AWS document titles/sections you should use to copy the verbatim extract from. AWS references to use for verbatim “exact extracts” (no URLs): Amazon Textract Documentation — Overview / “What is Amazon Textract?” (describes extracting text and structured data such as forms and tables from scanned documents). Intelligent Document Processing on AWS (AWS guidance material / solution guidance) — sections describing IDP as extracting, classifying, and structuring data from documents to automate business workflows. AWS Machine Learning / AI Services Documentation — Text extraction and document understanding service descriptions (Textract positioned for document text + forms + tables extraction). If you paste the specific AWS document paragraph(s) you’re using (or upload the doc text), I can quote the exact extract verbatim under each question exactly in the format you want, with precise citations to the relevant section/page within that document—without any external links.
</details>

---

### Question 138
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `High Frequency`

A company is building a large language model (LLM) question answering chatbot. The company wants to decrease the number of actions call center employees need to take to respond to customer questions. Which business objective should the company use to evaluate the effect of the LLM chatbot?

- [ ] A) Website engagement rate
- [ ] B) Average call duration
- [ ] C) Corporate social responsibility
- [ ] D) Regulatory compliance

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** [-] 65703c1 1 point over 1 year ago Selected Answer: B B is the correct answer [-] Rcosmos 1 point over 1 year ago Selected Answer: B Explicação: Se o objetivo é reduzir o número de ações dos funcionários do call center, o impacto mais direto e mensurável será na duração média da chamada. Um chatbot LLM bem implementado pode: Ajudar os atendentes com respostas rápidas e precisas. Reduzir o tempo necessário para buscar informações. Aumentar a eficiência no atendimento ao cliente. Tudo isso contribui para chamadas mais curtas e eficazes, o que é um indicativo claro de ganho de produtividade. [-] Jessiii 1 point almost 2 years ago Selected Answer: B B. Average call duration: This metric is a direct measure of how much time call center employ
</details>

---

### Question 139
`3.2 Prompt Engineering Techniques, Risks & Prompt Management` `High Frequency`

A company wants to use a large language model (LLM) to generate concise, feature-specific descriptions for the company’s products. Which prompt engineering technique meets these requirements?

- [ ] A) Create one prompt that covers all products. Edit the responses to make the responses more specific, concise, and tailored to each product.
- [ ] B) Create prompts for each product category that highlight the key features. Include the desired output format and length for each prompt response.
- [ ] C) Include a diverse range of product features in each prompt to generate creative and unique descriptions.
- [ ] D) Provide detailed, product-specific prompts to ensure precise and customized descriptions.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 3.2 Prompt Engineering Techniques, Risks & Prompt Management
- **Explanation:** To generate concise, feature-specific descriptions for each product, the company should create prompts tailored to specific product categories. By highlighting the key features of each product category in the prompt, the model can focus on generating descriptions that are relevant and aligned with the unique attributes of each product. Additionally, specifying the desired output format and length ensures that the responses meet the company's requirements for conciseness and clarity. Tailored prompts help ensure the model generates relevant and accurate descriptions by focusing on the most important features of each product category. Desired output format and length ensure the responses are consistent and concise, as required.
</details>

---

### Question 140
`3.1 FM Design Considerations, RAG, Vector DBs & Agents` `High Frequency`

A company is introducing a mobile app that helps users learn foreign languages. The app makes text more coherent by calling a large language model (LLM). The company collected a diverse dataset of text and supplemented the dataset with examples of more readable versions. The company wants the LLM output to resemble the provided examples. Which metric should the company use to assess whether the LLM meets these requirements?

- [ ] A) Value of the loss function
- [ ] B) Semantic robustness
- [ ] C) Recall-Oriented Understudy for Gisting Evaluation (ROUGE) score
- [ ] D) Latency of the text generation

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 3.1 FM Design Considerations, RAG, Vector DBs & Agents
- **Explanation:** ROUGE is a set of metrics that evaluates the quality of summaries by comparing the overlap of n-grams, word sequences, and word pairs between the model output and reference examples. Since the company is working on a language model that improves the coherence of text and wants the output to resemble the provided examples (which are more readable versions of the original text), ROUGE is the most appropriate metric. It assesses how closely the generated text matches the reference text in terms of content and readability. ROUGE score is commonly used to evaluate the performance of models in tasks like summarization, where the goal is to ensure the generated text aligns closely with human-provided examples.
</details>

---
