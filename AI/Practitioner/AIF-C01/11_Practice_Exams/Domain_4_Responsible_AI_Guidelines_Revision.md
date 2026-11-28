# Domain 4 Revision Questions: Guidelines for Responsible AI

> **Domain:** Domain 4: Guidelines for Responsible AI (14% Exam Weight)  
> **Exam Alignment:** Official AWS Certified AI Practitioner (`AIF-C01`) v1.2 (October 2026)  
> **Question Count:** 70 Curated, Non-Repetitive Scenario Questions  
> **Coverage Highlights:** 13 v1.2-Aligned Questions | 64 High-Frequency Corroborated Questions  
> **Format:** Multiple Choice & Multiple Response with Collapsible Answers & Rationales Below Each Question

---

## Topic Distribution

| Topic | Questions |
|:---|---:|
| 4.1 Responsible AI Principles, Bias Detection & Guardrails | 43 |
| 4.2 Transparent & Explainable AI Models | 27 |

---

### Question 1
`4.2 Transparent & Explainable AI Models` `v1.2 Focus` `High Frequency`

An AI practitioner wants to evaluate ML models. The AI practitioner wants to provide explanations of model predictions to customers and stakeholders. Which AWS service or feature will meet these requirements?

- [ ] A) Amazon QuickSight
- [ ] B) Amazon Comprehend
- [ ] C) AWS Trusted Advisor
- [ ] D) Amazon SageMaker Clarify

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `D`
- **Topic:** 4.2 Transparent & Explainable AI Models
- **Explanation:** Amazon SageMaker Clarify provides feature-attribution explanations for model predictions, so the practitioner can generate and share interpretability reports with customers and stakeholders. Amazon Quick is a business intelligence service, Amazon Comprehend performs natural language processing, and AWS Trusted Advisor checks accounts against best practices. None of these explains ML model predictions.
</details>

---

### Question 2
`4.1 Responsible AI Principles, Bias Detection & Guardrails` `High Frequency`

A company built a deep learning model for object detection and deployed the model to production.Which AI process occurs when the model analyzes a new image to identify objects?

- [ ] A) Training
- [ ] B) Inference
- [ ] C) Model deployment
- [ ] D) Bias correction

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 4.1 Responsible AI Principles, Bias Detection & Guardrails
- **Explanation:** Explanation: Inference is the correct answer because it is the AI process that occurs when a deployed model analyzes new data (such as an image) to make predictions or identify objects. Inference: In the context of machine learning, inference is the process of using a trained model to make predictions on new, unseen data. When the deep learning model is deployed to production and receives a new image for analysis, it uses the learned patterns from the training phase to identify objects in the image. This is known as inference. Why Option B is Correct: Inference Process: Involves applying the trained model to real-world data (the new image) to identify objects. Deployment Context: The model has already been trained, and the deployment to production indicates it is being used for inference. Why Other Options are Incorrect: A. Training: Refers to the process of teaching the model using historical data, not making predictions on new data. C. Model deployment: Refers to the process of making a trained model available for use in production. D. Bias correction: Is a process to adjust a model to minimize bias, not for analyzing new images.
</details>

---

### Question 3
`4.2 Transparent & Explainable AI Models` `High Frequency`

A company makes forecasts each quarter to decide how to optimize operations to meet expected demand. The company uses ML models to make these forecasts. An AI practitioner is writing a report about the trained ML models to provide transparency and explainability to company stakeholders. What should the AI practitioner include in the report to meet the transparency and explainability requirements?

- [ ] A) Code for model training
- [ ] B) Partial dependence plots (PDPs)
- [ ] C) Sample data for training
- [ ] D) Model convergence tables

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 4.2 Transparent & Explainable AI Models
- **Explanation:** Explanation: Partial dependence plots (PDPs) are visual tools used to show the relationship between a feature (or a set of features) in the data and the predicted outcome of a machine learning model. They are highly effective for providing transparency and explainability of the model's behavior to stakeholders by illustrating how different input variables impact the model's predictions. Option B (Correct): "Partial dependence plots (PDPs)": This is the correct answer because PDPs help to interpret how the model's predictions change with varying values of input features, providing stakeholders with a clearer understanding of the model's decision-making process. Option A: "Code for model training" is incorrect because providing the raw code for model training may not offer transparency or explainability to non-technical stakeholders. Option C: "Sample data for training" is incorrect as sample data alone does not explain how the model works or its decision-making process. Option D: "Model convergence tables" is incorrect. While convergence tables can show the training process, they do not provide insights into how input features affect the model's predictions. AWS AI Practitioner Reference: Explainability in AWS Machine Learning: AWS provides various tools for model explainability, such as Amazon SageMaker Clarify, which includes PDPs to help explain the impact of different features on the model’s predictions.
</details>

---

### Question 4
`4.2 Transparent & Explainable AI Models` `High Frequency`

A company wants to build an ML model by using Amazon SageMaker. The company needs to share and manage variables for model development across multiple teams.Which SageMaker feature meets these requirements?

- [ ] A) Amazon SageMaker Feature Store
- [ ] B) Amazon SageMaker Data Wrangler
- [ ] C) Amazon SageMaker Clarify
- [ ] D) Amazon SageMaker Model Cards

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 4.2 Transparent & Explainable AI Models
- **Explanation:** Explanation: Amazon SageMaker Feature Store is the correct solution for sharing and managing variables (features) across multiple teams during model development. Amazon SageMaker Feature Store: A fully managed repository for storing, sharing, and managing machine learning features across different teams and models. It enables collaboration and reuse of features, ensuring consistent data usage and reducing redundancy. Why Option A is Correct: Centralized Feature Management: Provides a central repository for managing features, making it easier to share them across teams. Collaboration and Reusability: Improves efficiency by allowing teams to reuse existing features instead of creating them from scratch. Why Other Options are Incorrect: B. SageMaker Data Wrangler: Helps with data preparation and analysis but does not provide a centralized feature store. C. SageMaker Clarify: Used for bias detection and explainability, not for managing variables across teams. D. SageMaker Model Cards: Provide model documentation, not feature management.
</details>

---

### Question 5
`4.2 Transparent & Explainable AI Models` `High Frequency`

A medical company is customizing a foundation model (FM) for diagnostic purposes. The company needs the model to be transparent and explainable to meet regulatory requirements.Which solution will meet these requirements?

- [ ] A) Configure security and compliance by using Amazon Inspector.
- [ ] B) Generate simple metrics, reports, and examples by using Amazon SageMaker Clarify.
- [ ] C) Encrypt and secure training data by using Amazon Macie.
- [ ] D) Gather more data. Use Amazon Rekognition to add custom labels to the data.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 4.2 Transparent & Explainable AI Models
- **Explanation:** Explanation: Amazon SageMaker Clarify provides transparency and explainability for machine learning models by generating metrics, reports, and examples that help to understand model predictions. For a medical company that needs a foundation model to be transparent and explainable to meet regulatory requirements, SageMaker Clarify is the most suitable solution. Amazon SageMaker Clarify: It helps in identifying potential bias in the data and model, and also explains model behavior by generating feature attributions, providing insights into which features are most influential in the model's predictions. These capabilities are critical in medical applications where regulatory compliance often mandates transparency and explainability to ensure that decisions made by the model can be trusted and audited. Why Option B is Correct: Transparency and Explainability: SageMaker Clarify is explicitly designed to provide insights into machine learning models' decision-making processes, helping meet regulatory requirements by explaining why a model made a particular prediction. Compliance with Regulations: The tool is suitable for use in sensitive domains, such as healthcare, where there is a need for explainable AI. Why Other Options are Incorrect: A. Amazon Inspector: Focuses on security assessments, not on explainability or model transparency. C. Amazon Macie: Provides data security by identifying and protecting sensitive data, but does not help in making models explainable. D. Amazon Rekognition: Used for image and video analysis, not relevant to making models explainable. Thus, B is the correct answer for meeting transparency and explainability requirements for the foundation model
</details>

---

### Question 6
`4.1 Responsible AI Principles, Bias Detection & Guardrails` `v1.2 Focus` `High Frequency`

A company is developing a new foundation model (FM) for multilingual text generation. The model must work across multiple languages and dialects. The model must adhere to the principles of responsible AI.Which model training process will meet these requirements?

- [ ] A) Include prompt management templates in Amazon Bedrock to ensure that the output meets the principles of responsible AI.
- [ ] B) Implement continued pre-training on a diverse multi-language and multi-dialect dataset.
- [ ] C) Fine-tune separate models for each language and combine the models by using an Amazon Bedrock API.
- [ ] D) Perform model distillation to use a single-language teacher model to teach each new language sequentially.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 4.1 Responsible AI Principles, Bias Detection & Guardrails
- **Explanation:** Continued pre-training extends the training of an existing foundation model by exposing it to additional datasets that improve its knowledge and capabilities. For multilingual text generation, a diverse dataset containing multiple languages and dialects helps the model learn different linguistic structures, expressions, and communication patterns. Including representative language variations also supports responsible AI objectives by reducing the risk that particular linguistic communities are underrepresented. Amazon Bedrock supports continued pre-training for compatible foundation models using additional unlabeled training data. Prompt management alone does not improve the model ' s underlying multilingual knowledge. Training separate models and combining them introduces unnecessary complexity. Model distillation from a single-language teacher may also restrict linguistic diversity. Therefore, continued pre-training on a representative multilingual dataset is the most appropriate strategy, although fairness and performance must still be evaluated separately.
</details>

---

### Question 7
`4.1 Responsible AI Principles, Bias Detection & Guardrails` `High Frequency`

A student at a university is copying content from generative AI to write essays.Which challenge of responsible generative AI does this scenario represent?

- [ ] A) Toxicity
- [ ] B) Hallucinations
- [ ] C) Plagiarism
- [ ] D) Privacy

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 4.1 Responsible AI Principles, Bias Detection & Guardrails
- **Explanation:** Explanation: The scenario where a student copies content from generative AI to write essays represents the challenge of plagiarism in responsible AI use. Plagiarism: Occurs when someone uses content generated by AI (or any source) without proper attribution, claiming it as their own. This is a key challenge with generative AI models, which can produce human-like text that might be misused for academic or other purposes. Why Option C is Correct: Represents Unauthorized Use: Copying content directly from AI without attribution is a clear case of plagiarism. Ethical Concern: Highlights the ethical considerations around using AI-generated content responsibly. Why Other Options are Incorrect: A. Toxicity: Refers to harmful or offensive content generation, not content copying. B. Hallucinations: When AI generates incorrect or nonsensical information, not plagiarism. D. Privacy: Involves the misuse or exposure of personal information, not copying content.
</details>

---

### Question 8
`4.1 Responsible AI Principles, Bias Detection & Guardrails` `High Frequency`

An AI practitioner is building a model to generate images of humans in various professions. The AI practitioner discovered that the input data is biased and that specific attributes affect the image generation and create bias in the model.Which technique will solve the problem?

- [ ] A) Data augmentation for imbalanced classes
- [ ] B) Model monitoring for class distribution
- [ ] C) Retrieval Augmented Generation (RAG)
- [ ] D) Watermark detection for images

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 4.1 Responsible AI Principles, Bias Detection & Guardrails
- **Explanation:** Explanation: Data augmentation for imbalanced classes is the correct technique to address bias in input data affecting image generation. Data Augmentation for Imbalanced Classes: Involves generating new data samples by modifying existing ones, such as flipping, rotating, or cropping images, to balance the representation of different classes. Helps mitigate bias by ensuring that the training data is more representative of diverse characteristics and scenarios. Why Option A is Correct: Balances Data Distribution: Addresses class imbalance by augmenting underrepresented classes, which reduces bias in the model. Improves Model Fairness: Ensures that the model is exposed to a more diverse set of training examples, promoting fairness in image generation. Why Other Options are Incorrect: B. Model monitoring for class distribution: Helps identify bias but does not actively correct it. C. Retrieval Augmented Generation (RAG): Involves combining retrieval and generation but is unrelated to mitigating bias in image generation. D. Watermark detection for images: Detects watermarks in images, not a technique for addressing bias.
</details>

---

### Question 9
`4.2 Transparent & Explainable AI Models` `High Frequency`

Which functionality does Amazon SageMaker Clarify provide?

- [ ] A) Integrates a Retrieval Augmented Generation (RAG) workflow
- [ ] B) Monitors the quality of ML models in production
- [ ] C) Documents critical details about ML models
- [ ] D) Identifies potential bias during data preparation

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `D`
- **Topic:** 4.2 Transparent & Explainable AI Models
- **Explanation:** Explanation: Exploratory data analysis (EDA) involves understanding the data by visualizing it, calculating statistics, and creating correlation matrices. This stage helps identify patterns, relationships, and anomalies in the data, which can guide further steps in the ML pipeline. Option C (Correct): "Exploratory data analysis": This is the correct answer as the tasks described (correlation matrix, calculating statistics, visualizing data) are all part of the EDA process. Option A: "Data pre-processing" is incorrect because it involves cleaning and transforming data, not initial analysis. Option B: "Feature engineering" is incorrect because it involves creating new features from raw data, not analyzing the data's existing structure. Option D: "Hyperparameter tuning" is incorrect because it refers to optimizing model parameters, not analyzing the data. AWS AI Practitioner Reference: Stages of the Machine Learning Pipeline: AWS outlines EDA as the initial phase of understanding and exploring data before moving to more specific preprocessing, feature engineering, and model training stages.
</details>

---

### Question 10
`4.1 Responsible AI Principles, Bias Detection & Guardrails` `v1.2 Focus` `High Frequency`

Which option is a characteristic of AI governance frameworks for building trust and deploying humancentered AI technologies?

- [ ] A) Expanding initiatives across business units to create long-term business value
- [ ] B) Ensuring alignment with business standards, revenue goals, and stakeholder expectations
- [ ] C) Overcoming challenges to drive business transformation and growth
- [ ] D) Developing policies and guidelines for data, transparency, responsible AI, and compliance

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `D`
- **Topic:** 4.1 Responsible AI Principles, Bias Detection & Guardrails
- **Explanation:** AI governance frameworks focus on building trust and ensuring the responsible deployment of AI technologies. They establish clear policies and guidelines to address critical aspects such as data management, transparency, ethical considerations, responsible AI practices, and regulatory compliance. These frameworks help organizations mitigate risks, promote fairness, and foster public trust in AI systems, making them essential for creating human-centered AI technologies.
</details>

---

### Question 11
`4.2 Transparent & Explainable AI Models` `v1.2 Focus` `High Frequency`

A hospital developed an AI system to provide personalized treatment recommendations for patients. The AI system must provide the rationale behind the recommendations and make the insights accessible to doctors and patients. Which human-centered design principle does this scenario present?

- [ ] A) Explainability
- [ ] B) Privacy and security
- [ ] C) Fairness
- [ ] D) Data governance

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 4.2 Transparent & Explainable AI Models
- **Explanation:** Explainability ensures that the AI system reveals the reasoning behind its recommendations in an understandable way, making insights transparent and accessible to both doctors and patients.
</details>

---

### Question 12
`4.1 Responsible AI Principles, Bias Detection & Guardrails` `High Frequency`

A financial company is developing a generative AI application for loan approval decisions. The company needs the application output to be responsible and fair.Which solution meets these requirements?

- [ ] A) Review the training data to check for biases. Include data from all demographics in the training data.
- [ ] B) Use a deep learning model with many hidden layers.
- [ ] C) Keep the model ' s decision-making process a secret to protect proprietary algorithms.
- [ ] D) Continuously monitor the model’s performance on a static test dataset.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 4.1 Responsible AI Principles, Bias Detection & Guardrails
- **Explanation:** The correct answer is A because ensuring responsibility and fairness in ML begins with bias detection in the training data. Including a balanced representation of all demographics ensures the model learns fairly across different groups, which is critical in regulated industries like finance. From AWS documentation: " A key principle of responsible AI is building models that do not propagate or amplify bias. Fairness begins with training data. Reviewing and augmenting data for representation is essential. " Explanation of other options: B. The number of hidden layers doesn’t inherently improve fairness or responsibility. C. Keeping decisions opaque violates explainability principles in responsible AI. D. A static dataset can become outdated and may not reflect real-world shifts, which limits fairness assessment over time. Referenced AWS AI/ML Documents and Study Guides: Amazon SageMaker Clarify Documentation – Bias Detection and Explainability AWS Responsible AI Guidelines AWS ML Specialty Study Guide – Fairness and Governance
</details>

---

### Question 13
`4.2 Transparent & Explainable AI Models` `High Frequency`

Which option is a benefit of using Amazon SageMaker Model Cards to document AI models?

- [ ] A) Providing a visually appealing summary of a model’s capabilities.
- [ ] B) Standardizing information about a model’s purpose, performance, and limitations.
- [ ] C) Reducing the overall computational requirements of a model.
- [ ] D) Physically storing models for archival purposes.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 4.2 Transparent & Explainable AI Models
- **Explanation:** Amazon SageMaker Model Cards standardize the documentation of a model's purpose, performance, and limitations, which supports transparency, governance, and easier tracking of models over time. Reducing computational requirements and physically storing models for archival are not functions of Model Cards. Providing a visually appealing summary is a presentation detail rather than the core benefit of standardized documentation.
</details>

---

### Question 14
`4.1 Responsible AI Principles, Bias Detection & Guardrails` `v1.2 Focus`

A company is deploying a generative AI (GenAI) assistant to explain policies to customers. The company wants to use Amazon Bedrock Guardrails to validate that the GenAI assistant ' s responses comply with company policies.Which Guardrails feature will meet this requirement?

- [ ] A) Content filters
- [ ] B) Automated Reasoning checks
- [ ] C) Contextual grounding checks
- [ ] D) Sensitive information filters

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 4.1 Responsible AI Principles, Bias Detection & Guardrails
- **Explanation:** Automated Reasoning checks are specifically designed to determine whether a foundation model ' s response is logically consistent with policies, rules, and requirements supplied by an organization. AWS states that Automated Reasoning checks “use mathematical techniques to validate natural language content against policies you define.” This directly matches the scenario. The organization has company policies, and the AI assistant generates explanations of those policies. The requirement is not simply to remove harmful language or verify that the response came from retrieved source material. Instead, the company needs to validate whether the generated answer conforms to its defined policy rules. Amazon Bedrock Automated Reasoning converts relevant natural-language content into formal logical representations and evaluates the model ' s claims against an Automated Reasoning policy. AWS explains that the resulting findings can identify statements that contradict policy rules, expose unstated assumptions, and provide verifiable reasoning about whether a response is consistent with the policy. The result can be classified as valid, invalid, satisfiable, or another logical outcome. Content filters primarily detect categories of undesirable or harmful content, including configurable prompt-attack detection. They do not formally prove compliance with a company ' s business rules. Contextual grounding checks determine whether responses are grounded in supplied source material and relevant to a user ' s query. This is particularly useful for detecting hallucination in RAG applications, but it is not the same as validating logical compliance with formal company policies. Sensitive information filters detect information such as personally identifiable information and configured sensitive data patterns. Therefore, because the organization specifically wants to validate AI-generated policy explanations against its defined policies, Automated Reasoning checks provide the purpose-built Amazon Bedrock Guardrails capability. ===========
</details>

---

### Question 15
`4.2 Transparent & Explainable AI Models` `High Frequency`

A company is using Amazon SageMaker to deploy a model that identifies if social media posts contain certain topics. The company needs to show how different input features influence model behavior.

- [ ] A) SageMaker Canvas
- [ ] B) SageMaker Clarify
- [ ] C) SageMaker Feature Store
- [ ] D) SageMaker Ground Truth

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 4.2 Transparent & Explainable AI Models
- **Explanation:** Amazon SageMaker Clarify offers model explainability, including feature attribution, so it can show how different input features influence the deployed model's behavior. SageMaker Ground Truth labels data, SageMaker Feature Store manages features, and SageMaker Canvas builds models without code. None of these explains how input features drive model behavior.
</details>

---

### Question 16
`4.1 Responsible AI Principles, Bias Detection & Guardrails` `v1.2 Focus`

A bank needs its generative AI chatbot to stay factual for regulatory reasons. Which solution helps stop the underlying foundation model (FM) from producing hallucinated answers?

- [ ] A) Use AWS Config to query compliance metadata using natural language
- [ ] B) Use AWS Audit Manager to prepare IT audit and compliance reports
- [ ] C) Configure Amazon Bedrock Guardrails to evaluate user inputs and model responses
- [ ] D) Use Amazon Inspector to scan workloads for vulnerabilities

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 4.1 Responsible AI Principles, Bias Detection & Guardrails
- **Explanation:** Amazon Bedrock Guardrails lets the bank define policies that evaluate user inputs and model responses, including contextual grounding checks, helping keep the chatbot's answers factual and reducing hallucinated content for compliance. AWS Config tracks resource configuration, AWS Audit Manager prepares audit and compliance reports, and Amazon Inspector scans workloads for vulnerabilities; none of these constrains a model's generated responses.
</details>

---

### Question 17
`4.2 Transparent & Explainable AI Models` `v1.2 Focus`

A financial institution is deploying an AI loan-eligibility assistant and wants to follow human-centered design principles for explainable AI. Which practice best supports this objective?

- [ ] A) Hiding all model confidence scores and decision factors from users
- [ ] B) Providing transparent explanations of AI decisions alongside clear user-feedback mechanisms
- [ ] C) Maximizing model parameter count regardless of interpretability
- [ ] D) Disabling audit logging to reduce storage overhead

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 4.2 Transparent & Explainable AI Models
- **Explanation:** Human-centered design for explainable AI emphasizes clear AI decision transparency (why a recommendation was made) and user-feedback mechanisms so humans can understand, contest, and improve system behavior.
</details>

---

### Question 18
`4.1 Responsible AI Principles, Bias Detection & Guardrails` `High Frequency`

A company has installed a security camera. The company uses an ML model to evaluate the security camera footage for potential thefts. The company has discovered that the model disproportionately flags people who are members of a specific ethnic group. Which type of bias is affecting the model output?

- [ ] A) Measurement bias
- [ ] B) Sampling bias
- [ ] C) Observer bias
- [ ] D) Confirmation bias

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 4.1 Responsible AI Principles, Bias Detection & Guardrails
- **Explanation:** Explanation: Sampling bias is the correct type of bias affecting the model output when it disproportionately flags people from a specific ethnic group. Sampling Bias: Occurs when the training data is not representative of the broader population, leading to skewed model outputs. In this case, if the model disproportionately flags people from a specific ethnic group, it likely indicates that the training data was not adequately balanced or representative. Why Option B is Correct: Reflects Data Imbalance: A biased sample in the training data could result in unfair outcomes, such as disproportionately flagging a particular group. Common Issue in ML Models: Sampling bias is a known problem that can lead to unfair or inaccurate model predictions. Why Other Options are Incorrect: A. Measurement bias: Involves errors in data collection or measurement, not sampling. C. Observer bias: Refers to bias introduced by researchers or data collectors, not the model's output. D. Confirmation bias: Involves favoring information that confirms existing beliefs, not relevant to model output bias.
</details>

---

### Question 19
`4.1 Responsible AI Principles, Bias Detection & Guardrails` `High Frequency`

A company is using large language models (LLMs) to develop online tutoring applications. The company needs to apply configurable safeguards to the LLMs. These safeguards must ensure that the LLMs follow standard safety rules when creating applications.Which solution will meet these requirements with the LEAST effort?

- [ ] A) Amazon Bedrock playgrounds
- [ ] B) Amazon SageMaker Clarify
- [ ] C) Amazon Bedrock Guardrails
- [ ] D) Amazon SageMaker JumpStart

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 4.1 Responsible AI Principles, Bias Detection & Guardrails
- **Explanation:** The correct answer is C because Amazon Bedrock Guardrails provides out-of-the-box configurable safety mechanisms to control the behavior of LLMs in generative AI applications. Guardrails can be configured with denylists, content filters, sensitive topics, and tone enforcement, all without retraining the model. From AWS documentation: " Amazon Bedrock Guardrails allows developers to define safety and responsible AI policies directly in the model inference layer, making it easy to prevent harmful, biased, or unsafe outputs with minimal configuration. " Explanation of other options: A. Bedrock playgrounds are interactive environments for testing prompts and models but do not provide production-grade safety enforcement. B. SageMaker Clarify focuses on bias detection and explainability for supervised ML models — it does not directly apply guardrails to LLM outputs. D. SageMaker JumpStart is for model fine-tuning and deployment, not for enforcing safety policies on LLM responses. Referenced AWS AI/ML Documents and Study Guides: Amazon Bedrock Documentation – Guardrails Overview AWS Responsible AI Whitepaper AWS Certified ML Specialty Study Guide – Safety in Generative AI
</details>

---

### Question 20
`4.1 Responsible AI Principles, Bias Detection & Guardrails` `High Frequency`

A loan company is building a generative AI-based solution to offer new applicants discounts based on specific business criteria. The company wants to build and use an AI model responsibly to minimize bias that could negatively affect some customers. Which actions should the company take to meet these requirements? (Select TWO.)

- [ ] A) Detect imbalances or disparities in the data.
- [ ] B) Ensure that the model runs frequently.
- [ ] C) Evaluate the model's behavior so that the company can provide transparency to stakeholders.
- [ ] D) Use the Recall-Oriented Understudy for Gisting Evaluation (ROUGE) technique to ensure that the model is 100% accurate.
- [ ] E) Ensure that the model's inference time is within the accepted limits.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A, C`
- **Topic:** 4.1 Responsible AI Principles, Bias Detection & Guardrails
- **Explanation:** Explanation: To build an AI model responsibly and minimize bias, it is essential to ensure fairness and transparency throughout the model development and deployment process. This involves detecting and mitigating data imbalances and thoroughly evaluating the model's behavior to understand its impact on different groups. Option A (Correct): "Detect imbalances or disparities in the data": This is correct because identifying and addressing data imbalances or disparities is a critical step in reducing bias. AWS provides tools like Amazon SageMaker Clarify to detect bias during data preprocessing and model training. Option C (Correct): "Evaluate the model's behavior so that the company can provide transparency to stakeholders": This is correct because evaluating the model's behavior for fairness and accuracy is key to ensuring that stakeholders understand how the model makes decisions. Transparency is a crucial aspect of responsible AI. Option B: "Ensure that the model runs frequently" is incorrect because the frequency of model runs does not address bias. Option D: "Use the Recall-Oriented Understudy for Gisting Evaluation (ROUGE) technique to ensure that the model is 100% accurate" is incorrect because ROUGE is a metric for evaluating the quality of text summarization models, not for minimizing bias. Option E: "Ensure that the model's inference time is within the accepted limits" is incorrect as it relates to performance, not bias reduction. AWS AI Practitioner Reference: Amazon SageMaker Clarify: AWS offers tools such as SageMaker Clarify for detecting bias in datasets and models, and for understanding model behavior to ensure fairness and transparency. Responsible AI Practices: AWS promotes responsible AI by advocating for fairness, transparency, and inclusivity in model development and deployment.
</details>

---

### Question 21
`4.1 Responsible AI Principles, Bias Detection & Guardrails` `High Frequency`

A social media company wants to use a large language model (LLM) for content moderation. The company wants to evaluate the LLM outputs for bias and potential discrimination against specific groups or individuals. Which data source should the company use to evaluate the LLM outputs with the LEAST administrative effort?

- [ ] A) User-generated content
- [ ] B) Moderation logs
- [ ] C) Content moderation guidelines
- [ ] D) Benchmark datasets

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `D`
- **Topic:** 4.1 Responsible AI Principles, Bias Detection & Guardrails
- **Explanation:** Explanation: Benchmark datasets are pre-validated datasets specifically designed to evaluate machine learning models for bias, fairness, and potential discrimination. These datasets are the most efficient tool for assessing an LLM’s performance against known standards with minimal administrative effort. Option D (Correct): "Benchmark datasets": This is the correct answer because using standardized benchmark datasets allows the company to evaluate model outputs for bias with minimal administrative overhead. Option A: "User-generated content" is incorrect because it is unstructured and would require significant effort to analyze for bias. Option B: "Moderation logs" is incorrect because they represent historical data and do not provide a standardized basis for evaluating bias. Option C: "Content moderation guidelines" is incorrect because they provide qualitative criteria rather than a quantitative basis for evaluation. AWS AI Practitioner Reference: Evaluating AI Models for Bias on AWS: AWS supports using benchmark datasets to assess model fairness and detect potential bias efficiently.
</details>

---

### Question 22
`4.1 Responsible AI Principles, Bias Detection & Guardrails` `High Frequency`

An accounting firm wants to implement a large language model (LLM) to automate document processing. The firm must proceed responsibly to avoid potential harms. What should the firm do when developing and deploying the LLM? (Choose 2)

- [ ] A) Include fairness metrics for model evaluation.
- [ ] B) Adjust the temperature parameter of the model.
- [ ] C) Modify the training data to mitigate bias.
- [ ] D) Avoid overfitting on the training data.
- [ ] E) Apply prompt engineering techniques.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A, C`
- **Topic:** 4.1 Responsible AI Principles, Bias Detection & Guardrails
- **Explanation:** Explanation: To implement a large language model (LLM) responsibly, the firm should focus on fairness and mitigating bias, which are critical for ethical AI deployment. A. Include Fairness Metrics for Model Evaluation: Fairness metrics help ensure that the model's predictions are unbiased and do not unfairly discriminate against any group. These metrics can measure disparities in model outcomes across different demographic groups, ensuring responsible AI practices. C. Modify the Training Data to Mitigate Bias: Adjusting training data to be more representative and balanced can help reduce bias in the model's predictions. Mitigating bias at the data level ensures that the model learns from a diverse and fair dataset, reducing potential harms in deployment. Why Other Options are Incorrect: B. Adjust the temperature parameter of the model: Controls randomness in outputs but does not directly address fairness or bias. D. Avoid overfitting on the training data: Important for model generalization but not directly related to responsible AI practices regarding fairness and bias. E. Apply prompt engineering techniques: Useful for improving model outputs but not specifically for mitigating bias or ensuring fairness.
</details>

---

### Question 23
`4.1 Responsible AI Principles, Bias Detection & Guardrails` `High Frequency`

A company built an AI-powered resume screening system. The company used a large dataset to train the model. The dataset contained resumes that were not representative of all demographics. Which core dimension of responsible AI does this scenario present?

- [ ] A) Fairness
- [ ] B) Explainability
- [ ] C) Privacy and security
- [ ] D) Transparency

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 4.1 Responsible AI Principles, Bias Detection & Guardrails
- **Explanation:** The scenario describes a dataset that is not representative of all demographics, which can lead to biased model predictions. This directly relates to fairness, a core dimension of responsible AI that ensures AI systems make unbiased and equitable decisions across different demographic groups. Addressing fairness involves techniques such as balanced dataset curation, bias detection, and mitigation strategies to ensure that the AI system does not discriminate against any group.
</details>

---

### Question 24
`4.2 Transparent & Explainable AI Models` `v1.2 Focus`

A company is building an AI tool to assist financial advisors. They want the model's recommendations to be explainable and easily trusted by users with varying levels of expertise. Which human-centered design principle is most important to prioritize in this case?

- [ ] A) Minimize the number of features to improve training speed.
- [ ] B) Allow only expert users to access detailed model explanations.
- [ ] C) Ensure explanations are understandable to non-expert users.
- [ ] D) Maximize technical model detail to build user trust.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 4.2 Transparent & Explainable AI Models
- **Explanation:** **Why "Ensure explanations are understandable to non-expert users"?** Human-centered design focuses on making AI outputs accessible and meaningful to all intended users. Especially in mixed-expertise environments (like financial advisors), explanations must be simple and interpretable without requiring technical expertise. ### Incorrect Options: - **Minimize the number of features to improve training speed** This is an engineering efficiency goal, not directly related to explainability for users. - **Allow only expert users to access detailed model explanations** Restricting explanations to experts can exclude many users and undermines trust, which is against human-centered design principles. - **Maximize technical model detail to build user trust** Overloading users with technical complexity often decreases trust rather than building it. Good explainability means the right level of detail for the audience, not maximum complexity.
</details>

---

### Question 25
`4.2 Transparent & Explainable AI Models` `v1.2 Focus`

A team designing a medical-triage chatbot wants to apply human-centered design principles for explainable AI. Which actions accomplish this? (Select TWO.)

- [ ] A) Display a confidence indicator with each recommendation so users can judge how much to trust it
- [ ] B) Add an in-app mechanism for clinicians to flag incorrect or confusing recommendations for review
- [ ] C) Increase the chatbot's response speed by removing the confidence indicator from the interface used
- [ ] D) Store all conversation logs within a single AWS Region to reduce ongoing storage costs
- [ ] E) Compress the model weights to reduce the size of the deployed chatbot artifact overall

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A, B`
- **Topic:** 4.2 Transparent & Explainable AI Models
- **Explanation:** A: Showing a confidence indicator gives users context about how much trust to place in a recommendation, which is a core AI-decision-transparency practice in human-centered design. | B: An in-app flagging mechanism is a direct user-feedback channel that lets clinicians surface problems, letting the team review and improve the system, matching the human-centered feedback principle. | C: Removing the confidence indicator to gain speed reduces decision transparency for users rather than supporting human-centered explainability. | D: Regional storage consolidation is a cost and data-residency decision that has no bearing on user feedback channels or decision transparency. | E: Weight compression is a model-optimization technique for deployment size, unrelated to giving users transparency or a feedback channel.
</details>

---

### Question 26
`4.2 Transparent & Explainable AI Models` `v1.2 Focus`

An AI development team is designing a system for healthcare professionals. They want the system’s decisions to be explainable while ensuring it supports trust, usability, and safety. Which approach best aligns with human-centered design for explainable AI?

- [ ] A) Provide context-specific explanations that relate to the user's goals.
- [ ] B) Focus explanations solely on the internal mechanics of the model.
- [ ] C) Offer a detailed list of all model parameters used during prediction.
- [ ] D) Limit explanations to reduce cognitive load, even if users are confused.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 4.2 Transparent & Explainable AI Models
- **Explanation:** **Why "Provide context-specific explanations that relate to the user's goals"?** Human-centered design ensures that explanations are not just technically accurate but also meaningful for the user's task. Tailoring explanations to user goals improves understanding, trust, and usefulness. ### Incorrect Options: - **Focus explanations solely on the internal mechanics of the model** Purely technical explanations without connection to user needs often confuse rather than help. - **Offer a detailed list of all model parameters used during prediction** Overwhelming users with technical details makes explanations less usable, especially in sensitive fields like healthcare. - **Limit explanations to reduce cognitive load, even if users are confused** While cognitive load matters, reducing information to the point of user confusion is harmful. Explanations should balance clarity and completeness.
</details>

---

### Question 27
`4.2 Transparent & Explainable AI Models` `v1.2 Focus`

Which of the following reflect human-centered design principles for explainable AI? (Select TWO.)

- [ ] A) Tailor the depth and format of an explanation to the knowledge level and needs of the person receiving it
- [ ] B) Provide a way for end users to give feedback on whether an explanation actually helped them understand a decision
- [ ] C) Present the exact same explanation format to every user regardless of their role or familiarity with the model
- [ ] D) Remove any mention of model limitations from user-facing explanations to keep the interface simple
- [ ] E) Optimize only for the shortest possible training time when designing the explanation interface

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A, B`
- **Topic:** 4.2 Transparent & Explainable AI Models
- **Explanation:** A: Human-centered explainable AI design calls for adapting explanation depth and format to the audience, since a regulator, a clinician, and an end user need different levels of detail. | B: Collecting user feedback on whether an explanation was actually understood is a core human-centered practice, since it lets the explanation interface be improved based on real user comprehension. | C: Using one fixed explanation format for every user ignores differences in expertise and needs, which runs counter to human-centered design rather than reflecting it. | D: Hiding known model limitations from users undermines trust and transparency, which is the opposite of what human-centered explainable AI design aims to achieve. | E: Training time is a model-development concern unrelated to how understandable an explanation is to the person receiving it, so it is not a human-centered design principle.
</details>

---

### Question 28
`4.2 Transparent & Explainable AI Models` `v1.2 Focus`

A team building a resume-screening AI assistant wants end users to understand why a specific candidate was ranked highly, and wants a way for users to flag rankings that seem wrong so the team can review them. Which design approach reflects human-centered design principles for explainable AI?

- [ ] A) Show the ranking factors to users and provide a feedback channel for reporting questionable results
- [ ] B) Hide all ranking logic from users to keep the scoring algorithm proprietary and unquestioned
- [ ] C) Increase the training dataset size substantially without changing anything users can ever see or report
- [ ] D) Replace the ranking model with a larger model that produces scores more quickly than before

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 4.2 Transparent & Explainable AI Models
- **Explanation:** A: Surfacing the factors behind a decision and offering a feedback mechanism directly reflects human-centered explainable AI: users get decision transparency and a way to influence future review. | B: Hiding the ranking logic removes decision transparency entirely, which works against the stated goal of helping users understand why a candidate was ranked highly. | C: A larger dataset may improve model quality but does nothing to give users visibility into ranking factors or a way to report concerns, so it does not address the stated goal. | D: Faster scoring changes latency, not what users can see about the decision or how they can provide feedback on it.
</details>

---

### Question 29
`4.2 Transparent & Explainable AI Models` `v1.2 Focus`

A financial company is creating an AI model for customer loan applications. The company wants to demonstrate the principles of human-centered design for explainable AI. Which Amazon SageMaker AI feature meets these requirements?

- [ ] A) Amazon SageMaker Model Registry
- [ ] B) Amazon SageMaker Clarify
- [ ] C) Amazon SageMaker Pipelines
- [ ] D) Amazon SageMaker Feature Store

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A, B, C, D`
- **Topic:** 4.2 Transparent & Explainable AI Models
- **Explanation:** A: Correct. Aligns with exam competency: Select Amazon SageMaker AI capabilities that provide model explainability. | B: Correct. Aligns with exam competency: Select Amazon SageMaker AI capabilities that provide model explainability. | C: Correct. Aligns with exam competency: Select Amazon SageMaker AI capabilities that provide model explainability. | D: Correct. Aligns with exam competency: Select Amazon SageMaker AI capabilities that provide model explainability.
</details>

---

### Question 30
`4.1 Responsible AI Principles, Bias Detection & Guardrails` `High Frequency`

A company wants to build an interactive application for children that generates new stories based on classic stories. The company wants to use Amazon Bedrock and needs to ensure that the results and topics are appropriate for children. Which AWS service or feature will meet these requirements?

- [ ] A) Amazon Rekognition
- [ ] B) Amazon Bedrock playgrounds
- [ ] C) Guardrails for Amazon Bedrock
- [ ] D) Agents for Amazon Bedrock

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 4.1 Responsible AI Principles, Bias Detection & Guardrails
- **Explanation:** Explanation: Amazon Bedrock is a service that provides foundational models for building generative AI applications. When creating an application for children, it is crucial to ensure that the generated content is appropriate for the target audience. "Guardrails" in Amazon Bedrock provide mechanisms to control the outputs and topics of generated content to align with desired safety standards and appropriateness levels. Option C (Correct): "Guardrails for Amazon Bedrock": This is the correct answer because guardrails are specifically designed to help users enforce content moderation, filtering, and safety checks on the outputs generated by models in Amazon Bedrock. For a children’s application, guardrails ensure that all content generated is suitable and appropriate for the intended audience. Option A: "Amazon Rekognition" is incorrect. Amazon Rekognition is an image and video analysis service that can detect inappropriate content in images or videos, but it does not handle text or story generation. Option B: "Amazon Bedrock playgrounds" is incorrect because playgrounds are environments for experimenting and testing model outputs, but they do not inherently provide safeguards to ensure content appropriateness for specific audiences, such as children. Option D: "Agents for Amazon Bedrock" is incorrect. Agents in Amazon Bedrock facilitate building AI applications with more interactive capabilities, but they do not provide specific guardrails for ensuring content appropriateness for children. AWS AI Practitioner Reference: Guardrails in Amazon Bedrock: Designed to help implement controls that ensure generated content is safe and suitable for specific use cases or audiences, such as children, by moderating and filtering inappropriate or undesired content. Building Safe AI Applications: AWS provides guidance on implementing ethical AI practices, including using guardrails to protect against generating inappropriate or biased content.
</details>

---

### Question 31
`4.1 Responsible AI Principles, Bias Detection & Guardrails` `High Frequency`

An ecommerce company is deploying a chatbot. The chatbot will give users the ability to ask questions about the company ' s products and receive details on users ' orders. The company must implement safeguards for the chatbot to filter harmful content from the input prompts and chatbot responses.Which AWS feature or resource meets these requirements?

- [ ] A) Amazon Bedrock Guardrails
- [ ] B) Amazon Bedrock Agents
- [ ] C) Amazon Bedrock inference APIs
- [ ] D) Amazon Bedrock custom models

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 4.1 Responsible AI Principles, Bias Detection & Guardrails
- **Explanation:** The ecommerce company is deploying a chatbot that needs safeguards to filter harmful content from input prompts and responses. Amazon Bedrock Guardrails provide mechanisms to ensure responsible AI usage by filtering harmful content, such as hate speech, violence, or misinformation, making it the appropriate feature for this requirement. Exact Extract from AWS AI Documents: From the AWS Bedrock User Guide: " Amazon Bedrock Guardrails enable developers to implement safeguards for generative AI applications, such as chatbots, by filtering harmful content in input prompts and model responses. Guardrails include content filters, word filters, and denied topics to ensure safe and responsible outputs. " (Source: AWS Bedrock User Guide, Guardrails for Responsible AI) Detailed Explanation: Option A: Amazon Bedrock GuardrailsThis is the correct answer. Amazon Bedrock Guardrails are specifically designed to filter harmful content from chatbot inputs and responses, ensuring safe interactions for users. Option B: Amazon Bedrock AgentsAmazon Bedrock Agents are used to automate tasks and integrate with external tools, not to filter harmful content. This option does not meet the requirement. Option C: Amazon Bedrock inference APIsAmazon Bedrock inference APIs allow users to invoke foundation models for generating responses, but they do not provide built-in content filtering mechanisms. Option D: Amazon Bedrock custom modelsCustom models on Amazon Bedrock allow users to fine-tune models, but they do not inherently include safeguards for filtering harmful content unless explicitly implemented.
</details>

---

### Question 32
`4.2 Transparent & Explainable AI Models` `High Frequency`

A company is developing an ML model to make loan approvals. The company must implement a solution to detect bias in the model. The company must also be able to explain the model ' s predictions.Which solution will meet these requirements?

- [ ] A) Amazon SageMaker Clarify
- [ ] B) Amazon SageMaker Data Wrangler
- [ ] C) Amazon SageMaker Model Cards
- [ ] D) AWS AI Service Cards

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 4.2 Transparent & Explainable AI Models
- **Explanation:** Amazon SageMaker Clarify is a tool that helps detect bias in machine learning models and provides explainability for model predictions. It allows users to understand the factors influencing a model's predictions and assess whether the model is fair across different demographic groups. This is exactly what the company needs for detecting bias and explaining model decisions, especially for high-stakes applications like loan approvals. Bias detection: SageMaker Clarify can analyze the training data and the model's predictions to identify and mitigate bias. Explainability: It provides features for explaining the predictions made by the model, which helps users understand the reasons behind the model's decisions.
</details>

---

### Question 33
`4.1 Responsible AI Principles, Bias Detection & Guardrails` `High Frequency`

A company wants to identify harmful language in the comments section of social media posts by using an ML model. The company will not use labeled data to train the model. Which strategy should the company use to identify harmful language?

- [ ] A) Use Amazon Rekognition moderation.
- [ ] B) Use Amazon Comprehend toxicity detection.
- [ ] C) Use Amazon SageMaker AI built-in algorithms to train the model.
- [ ] D) Use Amazon Polly to monitor comments.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 4.1 Responsible AI Principles, Bias Detection & Guardrails
- **Explanation:** Amazon Comprehend toxicity detection is a managed NLP service that can analyze text for harmful or toxic language using pre-trained models—no need for labeled data or custom training. B is correct: Comprehend’s toxicity detection API is designed for this use case, works out-of-the-box, and requires no data labeling or model training. A (Rekognition) is for image and video content moderation. C would require labeled data for training. D (Polly) is for text-to-speech, not content moderation. “Amazon Comprehend can detect toxicity in text with pre-trained models, requiring no labeled training data.” (Reference: Amazon Comprehend Toxicity Detection, AWS AI Practitioner Official Guide)
</details>

---

### Question 34
`4.1 Responsible AI Principles, Bias Detection & Guardrails` `High Frequency`

Which technique can a company use to lower bias and toxicity in generative AI applications during the post-processing ML lifecycle?

- [ ] A) Human-in-the-loop
- [ ] B) Data augmentation
- [ ] C) Feature engineering
- [ ] D) Adversarial training

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 4.1 Responsible AI Principles, Bias Detection & Guardrails
- **Explanation:** A: Incorrect. Does not fulfill the core requirement: Identify post-processing techniques that reduce bias and toxicity in generative AI applications. | B: Incorrect. Does not fulfill the core requirement: Identify post-processing techniques that reduce bias and toxicity in generative AI applications. | C: Incorrect. Does not fulfill the core requirement: Identify post-processing techniques that reduce bias and toxicity in generative AI applications. | D: Incorrect. Does not fulfill the core requirement: Identify post-processing techniques that reduce bias and toxicity in generative AI applications.
</details>

---

### Question 35
`4.1 Responsible AI Principles, Bias Detection & Guardrails` `High Frequency`

An AI practitioner has trained a model on a training dataset. The model performs well on the training data. However, the model does not perform well on evaluation data. What is the MOST likely cause of this issue?

- [ ] A) The model is underfit.
- [ ] B) The model requires prompt engineering.
- [ ] C) The model is biased.
- [ ] D) The model is overfit.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `D`
- **Topic:** 4.1 Responsible AI Principles, Bias Detection & Guardrails
- **Explanation:** When a model performs well on training data but poorly on evaluation/test data, it indicates overfitting. Overfitting: The model memorizes the training data patterns instead of generalizing. Underfitting (A) means the model performs poorly on both training and test data. Bias (C) refers to systemic errors in predictions, not this training/test mismatch. Prompt engineering (B) applies to generative AI, not general ML training models. ???? Reference: AWS ML Glossary – Overfitting and Underfitting
</details>

---

### Question 36
`4.2 Transparent & Explainable AI Models` `High Frequency`

A company wants to collaborate with several research institutes to develop an AI model. The company needs standardized documentation of model version tracking and a record of model development.Which solution meets these requirements?

- [ ] A) Track the model changes by using Git.
- [ ] B) Track the model changes by using Amazon Fraud Detector.
- [ ] C) Track the model changes by using Amazon SageMaker Model Cards.
- [ ] D) Track the model changes by using Amazon Comprehend.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 4.2 Transparent & Explainable AI Models
- **Explanation:** Amazon SageMaker Model Cards provide a standardized way to document and track model information, including versions and performance. According to AWS documentation: “SageMaker Model Cards provide a single source of truth for model information including intended use, training details, evaluation metrics, and ethical considerations to support governance and collaboration.”
</details>

---

### Question 37
`4.1 Responsible AI Principles, Bias Detection & Guardrails` `High Frequency`

A bank is fine-tuning a large language model (LLM) on Amazon Bedrock to assist customers with questions about their loans. The bank wants to ensure that the model does not reveal any private customer data. Which solution meets these requirements?

- [ ] A) Use Amazon Bedrock Guardrails.
- [ ] B) Remove personally identifiable information (PII) from the customer data before fine-tuning the LLM.
- [ ] C) Increase the Top-K parameter of the LLM.
- [ ] D) Store customer data in Amazon S3. Encrypt the data before fine-tuning the LLM.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 4.1 Responsible AI Principles, Bias Detection & Guardrails
- **Explanation:** Preprocessing your fine-tuning dataset to strip out names, account numbers, and other PII prevents the model from ever ingesting - or later regurgitating - private customer information. This data sanitization step is the most reliable way to guarantee that sensitive details aren’t embedded into the model.
</details>

---

### Question 38
`4.2 Transparent & Explainable AI Models` `High Frequency`

Which AWS feature records details about ML instance data for governance and reporting?

- [ ] A) Amazon SageMaker Model Cards
- [ ] B) Amazon SageMaker Debugger
- [ ] C) Amazon SageMaker Model Monitor
- [ ] D) Amazon SageMaker JumpStart

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 4.2 Transparent & Explainable AI Models
- **Explanation:** Explanation: Amazon SageMaker Model Cards provide a centralized and standardized repository for documenting machine learning models. They capture key details such as the model's intended use, training and evaluation datasets, performance metrics, ethical considerations, and other relevant information. This documentation facilitates governance and reporting by ensuring that all stakeholders have access to consistent and comprehensive information about each model. While Amazon SageMaker Debugger is used for real-time debugging and monitoring during training, and Amazon SageMaker Model Monitor tracks deployed models for data and prediction quality, neither offers the comprehensive documentation capabilities of Model Cards. Amazon SageMaker JumpStart provides pre-built models and solutions but does not focus on governance documentation. Reference: Amazon SageMaker Model Cards
</details>

---

### Question 39
`4.1 Responsible AI Principles, Bias Detection & Guardrails` `High Frequency`

A large retail bank wants to develop an ML system to help the risk management team decide on loan allocations for different demographics. What must the bank do to develop an unbiased ML model?

- [ ] A) Reduce the size of the training dataset.
- [ ] B) Ensure that the ML model predictions are consistent with historical results.
- [ ] C) Create a different ML model for each demographic group.
- [ ] D) Measure class imbalance on the training dataset. Adapt the training process accordingly.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `D`
- **Topic:** 4.1 Responsible AI Principles, Bias Detection & Guardrails
- **Explanation:** In machine learning, class imbalance occurs when certain classes are underrepresented in the training dataset, leading to biased model predictions. To develop an unbiased model, it's crucial to assess the class distribution and adjust the training process to address any imbalances. This can be achieved through techniques such as oversampling the minority class, undersampling the majority class, or applying class weights to ensure the model treats all classes equitably.
</details>

---

### Question 40
`4.1 Responsible AI Principles, Bias Detection & Guardrails` `High Frequency`

Which prompting technique can protect against prompt injection attacks?

- [ ] A) Adversarial prompting
- [ ] B) Zero-shot prompting
- [ ] C) Least-to-most prompting
- [ ] D) Chain-of-thought prompting

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 4.1 Responsible AI Principles, Bias Detection & Guardrails
- **Explanation:** Adversarial prompting is a technique used to defend against prompt injection attacks by crafting inputs that are specifically designed to identify and neutralize malicious prompts. This approach involves generating prompts that can detect and mitigate adversarial inputs, thereby enhancing the robustness of language models against such attacks.
</details>

---

### Question 41
`4.2 Transparent & Explainable AI Models` `High Frequency`

A company is deploying AI/ML models by using AWS services. The company wants to offer transparency into the models’ decision-making processes and provide explanations for the model outputs. Which AWS service or feature meets these requirements?

- [ ] A) Amazon SageMaker Model Cards
- [ ] B) Amazon Rekognition
- [ ] C) Amazon Comprehend
- [ ] D) Amazon Lex

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 4.2 Transparent & Explainable AI Models
- **Explanation:** Amazon SageMaker Model Cards help provide transparency into AI/ML models by documenting key details such as model purpose, training data, performance metrics, and limitations. This documentation enables organizations to explain model outputs and decision-making processes, ensuring accountability and compliance with responsible AI principles.
</details>

---

### Question 42
`4.1 Responsible AI Principles, Bias Detection & Guardrails` `High Frequency`

A company is integrating AI into its employee recruitment and hiring solution. The company wants to mitigate bias risks and ensure responsible AI practices while prioritizing equitable hiring decisions. Which core dimensions of responsible AI should the company consider? (Choose two.)

- [ ] A) Fairness
- [ ] B) Tolerance
- [ ] C) Flexibility
- [ ] D) Open source
- [ ] E) Transparency

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 4.1 Responsible AI Principles, Bias Detection & Guardrails
- **Explanation:** Fairness - Ensuring equitable outcomes across all demographic groups helps mitigate bias risks in hiring decisions. Transparency - Providing clear explanations of how the AI makes decisions builds trust and allows auditing for bias.
</details>

---

### Question 43
`4.2 Transparent & Explainable AI Models` `High Frequency`

An AI practitioner is building an ML model. The AI practitioner wants to provide model transparency and explainability to stakeholders. Which solution will meet these requirements?

- [ ] A) Present the model Shapley values.
- [ ] B) Provide the model accuracy measure.
- [ ] C) Provide the model confusion matrix.
- [ ] D) Provide a secure model inference endpoint.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 4.2 Transparent & Explainable AI Models
- **Explanation:** Presenting the model Shapley values provides transparency and explainability by showing how each feature contributes to individual predictions, helping stakeholders understand the reasoning behind the model’s outputs.
</details>

---

### Question 44
`4.1 Responsible AI Principles, Bias Detection & Guardrails` `High Frequency`

20. A company is building a contact center application and wants to gain insights from customer conversations. The company wants to analyze and extract key information from the audio of the customer calls. Which solution meets these requirements?

- [ ] A) {"correct": false, "label": "A", "text": "Build a conversational chatbot by using Amazon Lex."}
- [ ] B) {"correct": true, "label": "B", "text": "Transcribe call recordings by using Amazon Transcribe."}
- [ ] C) {"correct": false, "label": "C", "text": "Extract information from call recordings by using Amazon SageMaker Model Monitor."}
- [ ] D) {"correct": false, "label": "D", "text": "Create classification labels by using Amazon Comprehend."}

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 4.1 Responsible AI Principles, Bias Detection & Guardrails
- **Explanation:** Explanation: Amazon Transcribe is the correct solution for converting audio from customer calls into text, allowing the company to analyze and extract key information from the conversations. Amazon Transcribe: It is a fully managed automatic speech recognition (ASR) service that converts speech into text, making it easier to perform text-based analysis on audio data. After transcribing the audio, further analysis can be performed using other AWS services like Amazon Comprehend to extract insights such as sentiment, key phrases, or entities. Why Option B is Correct: Conversion to Text: Transcribing audio recordings is the first step in gaining insights from spoken conversations, allowing for further processing. Enables Further Analysis: Once the audio is transcribed into text, other tools and services can be used to analyze the content more deeply. Why Other Options are Incorrect: A. Amazon Lex: Is used for building conversational interfaces, not for transcribing or analyzing audio from customer calls. C. Amazon SageMaker Model Monitor: Monitors ML models for bias and data drift, not for audio analysis. D. Amazon Comprehend: Can analyze text but cannot transcribe audio; it would be used after transcription is completed.
</details>

---

### Question 45
`4.1 Responsible AI Principles, Bias Detection & Guardrails` `High Frequency`

A company is building an AI application to automate business processes. The company uses a foundation model (FM) to support the application.The company needs to select datasets to assess the quality of the AI model ' s behavior.Which type of datasets will meet these requirements?

- [ ] A) Curated datasets that have had all outliers and correlations removed
- [ ] B) Synthetic datasets that have been generated by the newest FM
- [ ] C) Diverse datasets that cover various use cases and usage scenarios
- [ ] D) Randomized datasets that have arbitrary features and skewed distributions

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 4.1 Responsible AI Principles, Bias Detection & Guardrails
- **Explanation:** Comprehensive and Detailed Explanation (AWS AI documents): AWS Responsible AI and generative AI evaluation guidance emphasizes that assessing the quality and behavior of a foundation model requires representative and diverse evaluation datasets. These datasets should reflect real-world usage patterns, edge cases, and multiple business scenarios to properly evaluate how the model behaves in production. Using diverse datasets that cover various use cases and usage scenarios allows organizations to: Evaluate robustness and generalization of the FM Identify failure modes, bias, and unsafe behavior across different inputs Validate that the model performs consistently across business workflows Why the other options are incorrect: A may remove meaningful real-world patterns and does not reflect realistic usage. B risks reinforcing model biases and does not provide independent evaluation. D does not reflect real or meaningful business scenarios and can distort evaluation results. AWS AI Study Guide References: AWS Responsible AI evaluation practices AWS guidance on foundation model testing and validation
</details>

---

### Question 46
`4.2 Transparent & Explainable AI Models` `High Frequency`

A company is using Amazon SageMaker AI to develop AI/ML solutions. The company must use only approved data for model training. The AI/ML solutions must comply with company policy and ethical guidelines.Which solution will meet these requirements?

- [ ] A) Amazon SageMaker Catalog
- [ ] B) Amazon SageMaker Clarify
- [ ] C) Amazon SageMaker Model Registry
- [ ] D) Amazon SageMaker Model Cards

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 4.2 Transparent & Explainable AI Models
- **Explanation:** Comprehensive and Detailed Explanation From Exact AWS AI documents: Amazon SageMaker Model Cards provide a structured way to document: Approved training datasets Intended use cases Ethical considerations and limitations Compliance with internal policies and governance standards Model Cards are a Responsible AI governance tool, enabling transparency and accountability throughout the model lifecycle. Why the other options are incorrect: Catalog (A) organizes ML assets but does not enforce ethical or policy documentation. Clarify (B) detects bias and explainability issues but does not govern approved data usage. Model Registry (C) manages model versions and approvals but does not document ethical intent. AWS AI document references: Amazon SageMaker Model Cards Documentation AWS Responsible AI Practices AI Governance on AWS
</details>

---

### Question 47
`4.2 Transparent & Explainable AI Models` `High Frequency`

A financial services company is deploying an AI customer support system to handle product inquiries. As the company adds new products and updates policies, the system must continue operating effectively without requiring rebuilding.Which AI characteristic is required for this use case?

- [ ] A) Consistency across interaction channels
- [ ] B) Adaptability to incorporate updated information
- [ ] C) Transparency in generating responses
- [ ] D) Reliability in handling high-volume requests

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 4.2 Transparent & Explainable AI Models
- **Explanation:** Adaptability is the ability of an AI system to respond effectively to changing information, requirements, and operating conditions without requiring complete reconstruction. In this scenario, the financial services company regularly introduces new products and modifies existing policies. Its customer support system must incorporate these changes to provide accurate and relevant responses. An adaptable AI solution can use updated knowledge sources, retrieval mechanisms, or appropriate model maintenance processes to remain aligned with current business information. Amazon Bedrock Knowledge Bases can support this requirement by retrieving information from maintained enterprise data sources without requiring foundation model retraining for every document update. Option A concerns consistency between communication channels. Option C focuses on explainability and transparency. Option D concerns scalability and service reliability. Therefore, adaptability to incorporate updated information is the required characteristic.
</details>

---

### Question 48
`4.1 Responsible AI Principles, Bias Detection & Guardrails` `High Frequency`

Which component of Amazon Bedrock Studio can help secure the content that AI systems generate?

- [ ] A) Access controls
- [ ] B) Function calling
- [ ] C) Guardrails
- [ ] D) Knowledge bases

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 4.1 Responsible AI Principles, Bias Detection & Guardrails
- **Explanation:** Amazon Bedrock Studio provides tools to build and manage generative AI applications, and the company needs a component to secure the content generated by AI systems. Guardrails in Amazon Bedrock are designed to ensure safe and responsible AI outputs by filtering harmful or inappropriate content, making them the key component for securing generated content. Exact Extract from AWS AI Documents: From the AWS Bedrock User Guide: " Guardrails in Amazon Bedrock provide mechanisms to secure the content generated by AI systems by filtering out harmful or inappropriate outputs, such as hate speech, violence, or misinformation, ensuring responsible AI usage. " (Source: AWS Bedrock User Guide, Guardrails for Responsible AI) Detailed Explanation: Option A: Access controlsAccess controls manage who can use or interact with the AI system but do not directly secure the content generated by the system. Option B: Function callingFunction calling enables AI models to interact with external tools or APIs, but it is not related to securing generated content. Option C: GuardrailsThis is the correct answer. Guardrails in Amazon Bedrock secure generated content by filtering out harmful or inappropriate material, ensuring safe outputs. Option D: Knowledge basesKnowledge bases provide data for AI models to generate responses but do not inherently secure the content that is generated.
</details>

---

### Question 49
`4.2 Transparent & Explainable AI Models` `High Frequency`

A financial institution is building an AI solution to make loan approval decisions by using a foundation model (FM). For security and audit purposes, the company needs the AI solution's decisions to be explainable. Which factor relates to the explainability of the AI solution's decisions?

- [ ] A) Model complexity
- [ ] B) Training time
- [ ] C) Number of hyperparameters
- [ ] D) Deployment time

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 4.2 Transparent & Explainable AI Models
- **Explanation:** Model complexity plays a significant role in the explainability of an AI solution. Simpler models tend to be more explainable because it is easier to understand how they make decisions. For example, linear regression or decision trees are generally easier to interpret compared to more complex models like deep neural networks. In contrast, highly complex models, such as deep learning models, may provide very accurate results but are often considered "black boxes," meaning their decision-making process is not easily interpretable. This lack of transparency makes it difficult to explain their decisions in a way that satisfies regulatory requirements or customer understanding.
</details>

---

### Question 50
`4.2 Transparent & Explainable AI Models` `High Frequency`

An ML research team develops custom ML models. The model artifacts are shared with other teams for integration into products and services. The ML team retains the model training code and data. The ML team wants to build a mechanism that the ML team can use to audit models. Which solution should the ML team use when publishing the custom ML models?

- [ ] A) Create documents with the relevant information. Store the documents in Amazon S3.
- [ ] B) Use AWS AI Service Cards for transparency and understanding models.
- [ ] C) Create Amazon SageMaker Model Cards with intended uses and training and inference details.
- [ ] D) Create model training scripts. Commit the model training scripts to a Git repository.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 4.2 Transparent & Explainable AI Models
- **Explanation:** Amazon SageMaker Model Cards are designed to document the essential details about machine learning models, including their intended uses, training datasets, training parameters, evaluation metrics, and inference environment. This provides a centralized mechanism to store and audit the metadata of the models, which is ideal for the ML team's need to share and audit models effectively. T Key benefits of Amazon Model Cards: SageMaker Standardized documentation of models' characteristics and intended use cases. for auditing purposes. Transparency and traceability Integration with other AWS services for lifecycle management.
</details>

---

### Question 51
`4.1 Responsible AI Principles, Bias Detection & Guardrails` `High Frequency`

A company uses Amazon Bedrock for its generative AI application. The company wants to use Amazon Bedrock Guardrails to detect and filter harmful user inputs and model-generated outputs. Which content categories can the guardrails filter? (Choose two.)

- [ ] A) Hate
- [ ] B) Politics
- [ ] C) Violence
- [ ] D) Gambling
- [ ] E) Religion

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 4.1 Responsible AI Principles, Bias Detection & Guardrails
- **Explanation:** Amazon Bedrock Guardrails provide configurable content filters to detect and block harmful content in generative AI applications. Specifically, they include filters for categories such as Hate and Violence, among others. These filters can be applied to both user inputs and model-generated outputs to ensure that the AI application adheres to responsible AI practices and organizational policies.
</details>

---

### Question 52
`4.1 Responsible AI Principles, Bias Detection & Guardrails` `High Frequency`

A medical company wants to modernize its onsite information processing application. The company wants to use generative AI to respond to medical questions from patients. Which AWS service should the company use to ensure responsible AI for the application?

- [ ] A) Guardrails for Amazon Bedrock
- [ ] B) Amazon Inspector
- [ ] C) Amazon Rekognition
- [ ] D) AWS Trusted Advisor

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 4.1 Responsible AI Principles, Bias Detection & Guardrails
- **Explanation:** Guardrails for Amazon Bedrock let you define and enforce safety, compliance, and bias controls on generative AI workloads. By embedding these guardrails into your application, you can ensure that patientfacing responses meet medical accuracy, privacy, and regulatory requirements without having to build custom monitoring or filtering pipelines yourself.
</details>

---

### Question 53
`4.1 Responsible AI Principles, Bias Detection & Guardrails` `High Frequency`

A financial company is using AI systems to obtain customer credit scores as part of the loan application process. The company wants to expand to a new market in a different geographic area. The company must ensure that it can operate in that geographic area. Which compliance laws should the company review?

- [ ] A) Local health data protection laws
- [ ] B) Local payment card data protection laws
- [ ] C) Local education privacy laws
- [ ] D) Local algorithm accountability laws

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `D`
- **Topic:** 4.1 Responsible AI Principles, Bias Detection & Guardrails
- **Explanation:** When deploying AI systems that affect individuals, such as credit scoring, companies must comply with local algorithm accountability laws. These laws regulate the fairness, transparency, and impact of automated decision-making, ensuring ethical use of AI in new geographic regions.
</details>

---

### Question 54
`4.1 Responsible AI Principles, Bias Detection & Guardrails` `High Frequency`

A company is building a new generative AI chatbot. The chatbot uses an Amazon Bedrock foundation model (FM) to generate responses. During testing, the company notices that the chatbot is prone to prompt injection attacks. What can the company do to secure the chatbot with the LEAST implementation effort?

- [ ] A) Fine-tune the FM to avoid harmful responses.
- [ ] B) Use Amazon Bedrock Guardrails content filters and denied topics.
- [ ] C) Change the FM to a more secure FM.
- [ ] D) Use chain-of-thought prompting to produce secure responses.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 4.1 Responsible AI Principles, Bias Detection & Guardrails
- **Explanation:** Using Amazon Bedrock Guardrails' content filters and denied topics is the quickest and least effort solution to mitigate prompt injection attacks. These guardrails can be configured without model retraining, helping to automatically filter or block unsafe prompts and responses.
</details>

---

### Question 55
`4.2 Transparent & Explainable AI Models` `High Frequency`

A company has developed an ML model to approve or reject loan applications. The model's decision-making process must be transparent and explainable to comply with regulatory requirements. The company must document the decision-making process for audit purposes. Which solution will meet these requirements?

- [ ] A) Amazon Textract
- [ ] B) Amazon SageMaker Model Card
- [ ] C) AWS Cloud Formation
- [ ] D) Amazon Comprehend

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 4.2 Transparent & Explainable AI Models
- **Explanation:** Amazon SageMaker Model Card enables you to document a model’s decision-making process, including transparency and explainability details, which helps meet regulatory and audit requirements for AI-driven decisions such as loan approvals.
</details>

---

### Question 56
`4.1 Responsible AI Principles, Bias Detection & Guardrails` `High Frequency`

A company is using AI to improve its services. The company needs to ensure that the AI system is fair and explainable. The company wants to require training for members of the AI system development team. Which training will meet these requirements?

- [ ] A) Training on advanced coding skills
- [ ] B) Training on data privacy and encryption protocols
- [ ] C) Training on bias awareness and responsible AI
- [ ] D) Training on advanced ML algorithms

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 4.1 Responsible AI Principles, Bias Detection & Guardrails
- **Explanation:** Training on bias awareness and responsible AI equips the development team with the knowledge and practices necessary to ensure that AI systems are fair, unbiased, and explainable, which aligns with the company’s requirements.
</details>

---

### Question 57
`4.2 Transparent & Explainable AI Models`

15. A company wants to use a pre-trained generative AI model to generate content for its marketing campaigns. The company needs to ensure that the generated content aligns with the company's brand voice and messaging requirements. Which solution meets these requirements?

- [ ] A) {"correct": false, "label": "A", "text": "Optimize the model's architecture and hyperparameters to improve the model's overall performance."}
- [ ] B) {"correct": false, "label": "B", "text": "Increase the model's complexity by adding more layers to the model's architecture."}
- [ ] C) {"correct": true, "label": "C", "text": "Create effective prompts that provide clear instructions and context to guide the model's generation."}
- [ ] D) {"correct": false, "label": "D", "text": "Select a large, diverse dataset to pre-train a new generative model."}

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 4.2 Transparent & Explainable AI Models
- **Explanation:** Explanation: Creating effective prompts is the best solution to ensure that the content generated by a pre-trained generative AI model aligns with the company's brand voice and messaging requirements. Effective Prompt Engineering: Involves crafting prompts that clearly outline the desired tone, style, and content guidelines for the model. By providing explicit instructions in the prompts, the company can guide the AI to generate content that matches the brand’s voice and messaging. Why Option C is Correct: Guides Model Output: Ensures the generated content adheres to specific brand guidelines by shaping the model's response through the prompt. Flexible and Cost-effective: Does not require retraining or modifying the model, which is more resource-efficient. Why Other Options are Incorrect: A. Optimize the model's architecture and hyperparameters: Improves model performance but does not specifically address alignment with brand voice. B. Increase model complexity: Adding more layers may not directly help with content alignment. D. Pre-training a new model: Is a costly and time-consuming process that is unnecessary if the goal is content alignment.
</details>

---

### Question 58
`4.1 Responsible AI Principles, Bias Detection & Guardrails`

17. A medical company deployed a disease detection model on Amazon Bedrock. To comply with privacy policies, the company wants to prevent the model from including personal patient information in its responses. The company also wants to receive notification when policy violations occur. Which solution meets these requirements?

- [ ] A) {"correct": false, "label": "A", "text": "Use Amazon Macie to scan the model's output for sensitive data and set up alerts for potential violations."}
- [ ] B) {"correct": false, "label": "B", "text": "Configure AWS CloudTrail to monitor the model's responses and create alerts for any detected personal information."}
- [ ] C) {"correct": true, "label": "C", "text": "Use Guardrails for Amazon Bedrock to filter content. Set up Amazon CloudWatch alarms for notification of policy violations."}
- [ ] D) {"correct": false, "label": "D", "text": "Implement Amazon SageMaker Model Monitor to detect data drift and receive alerts when model quality degrades."}

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 4.1 Responsible AI Principles, Bias Detection & Guardrails
- **Explanation:** Explanation: Guardrails for Amazon Bedrock provide mechanisms to filter and control the content generated by models to comply with privacy and policy requirements. Using guardrails ensures that sensitive or personal information is not included in the model's responses. Additionally, integrating Amazon CloudWatch alarms allows for real-time notification when a policy violation occurs. Option C (Correct): "Use Guardrails for Amazon Bedrock to filter content. Set up Amazon CloudWatch alarms for notification of policy violations": This is the correct answer because it directly addresses both the prevention of policy violations and the requirement to receive notifications when such violations occur. Option A: "Use Amazon Macie to scan the model's output for sensitive data" is incorrect because Amazon Macie is designed to monitor data in S3, not to filter real-time model outputs. Option B: "Configure AWS CloudTrail to monitor the model's responses" is incorrect because CloudTrail tracks API activity and is not suited for content moderation. Option D: "Implement Amazon SageMaker Model Monitor to detect data drift" is incorrect because data drift detection does not address content moderation or privacy compliance. AWS AI Practitioner Reference: Guardrails in Amazon Bedrock: AWS provides guardrails to ensure AI models comply with content policies, and using CloudWatch for alerting integrates monitoring capabilities.
</details>

---

### Question 59
`4.1 Responsible AI Principles, Bias Detection & Guardrails`

9. An AI practitioner is using a large language model (LLM) to create content for marketing campaigns. The generated content sounds plausible and factual but is incorrect. Which problem is the LLM having?

- [ ] A) {"correct": false, "label": "A", "text": "Data leakage"}
- [ ] B) {"correct": true, "label": "B", "text": "Hallucination"}
- [ ] C) {"correct": false, "label": "C", "text": "Overfitting"}
- [ ] D) {"correct": false, "label": "D", "text": "Underfitting"}

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 4.1 Responsible AI Principles, Bias Detection & Guardrails
- **Explanation:** Explanation: In the context of AI, "hallucination" refers to the phenomenon where a model generates outputs that are plausible-sounding but are not grounded in reality or the training data. This problem often occurs with large language models (LLMs) when they create information that sounds correct but is actually incorrect or fabricated. Option B (Correct): "Hallucination": This is the correct answer because the problem described involves generating content that sounds factual but is incorrect, which is characteristic of hallucination in generative AI models. Option A: "Data leakage" is incorrect as it involves the model accidentally learning from data it shouldn't have access to, which does not match the problem of generating incorrect content. Option C: "Overfitting" is incorrect because overfitting refers to a model that has learned the training data too well, including noise, and performs poorly on new data. Option D: "Underfitting" is incorrect because underfitting occurs when a model is too simple to capture the underlying patterns in the data, which is not the issue here. AWS AI Practitioner Reference: Large Language Models on AWS: AWS discusses the challenge of hallucination in large language models and emphasizes techniques to mitigate it, such as using guardrails and fine-tuning.
</details>

---

### Question 60
`4.1 Responsible AI Principles, Bias Detection & Guardrails`

A company created an AI voice model that is based on a popular presenter. The company is using the model to create advertisements. However, the presenter did not consent to the use of his voice for the model. The presenter demands that the company stop the advertisements.Which challenge of working with generative AI does this scenario demonstrate?

- [ ] A) Intellectual property (IP) infringement
- [ ] B) Lack of transparency
- [ ] C) Lack of fairness
- [ ] D) Privacy infringement

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 4.1 Responsible AI Principles, Bias Detection & Guardrails
- **Explanation:** This scenario demonstrates intellectual property (IP) infringement, where an AI-generated artifact (a cloned voice) uses the identifiable traits of a person without permission. According to AWS Responsible AI practices, using a person’s likeness, image, or voice in generative AI systems requires explicit rights and consent. Foundation models trained or applied without respecting these ownership boundaries violate ethical and legal frameworks under IP law. The AWS documentation emphasizes that generative AI must respect copyrighted or trademarked works and human likenesses. Responsible deployment requires consent-based data usage, license tracking, and content watermarking to prevent misappropriation. AWS Bedrock enforces such compliance principles through Guardrails and policy-based moderation to ensure content generation aligns with ethical and lawful standards. Referenced AWS AI/ML Documents and Study Guides: AWS Responsible AI Guidelines – Intellectual Property and Ethical Use Amazon Bedrock Documentation – Responsible Use of Generative AI
</details>

---

### Question 61
`4.1 Responsible AI Principles, Bias Detection & Guardrails`

A company is building an application. The application will use a large language model (LLM) to generate citations for documents and check for plagiarized content.Which risk is the company trying to mitigate by using this application?

- [ ] A) Intellectual property infringement
- [ ] B) Response manipulation
- [ ] C) Response bias
- [ ] D) Misinformation in responses

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 4.1 Responsible AI Principles, Bias Detection & Guardrails
- **Explanation:** Intellectual property infringement occurs when protected content, including copyrighted materials, is used or reproduced without appropriate authorization. Generative AI applications can introduce intellectual property risks when generated content reproduces protected material without proper attribution or necessary permissions. By generating citations and detecting potentially plagiarized text, the application helps identify source material and supports responsible content usage. Document attribution can improve transparency and traceability, while plagiarism analysis can highlight similarities between generated documents and existing publications. Response manipulation refers to unauthorized influence over model behavior. Response bias involves unfair or systematically distorted results. Misinformation concerns inaccurate or misleading information. These risks are distinct from the copyright and attribution concerns described in the question. Importantly, citations and plagiarism checks reduce intellectual property risks but do not automatically establish legal permission or guarantee copyright compliance.
</details>

---

### Question 62
`4.1 Responsible AI Principles, Bias Detection & Guardrails`

A company is developing a new image classification model by using a dataset of photos. The dataset must follow the AWS principles of responsible AI.Which characteristics should the dataset have to meet this requirement?

- [ ] A) The dataset should be diverse, sourced from reputable sources, and have balanced categories.
- [ ] B) The dataset should contain over 5 million photos, and 1% of photos should be labeled.
- [ ] C) The dataset should include photos from a limited source.
- [ ] D) The dataset should be curated entirely by the company ' s own engineers and researchers.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 4.1 Responsible AI Principles, Bias Detection & Guardrails
- **Explanation:** Comprehensive and Detailed Explanation (AWS AI documents): AWS Responsible AI principles stress the importance of fairness, robustness, and accountability, which begin with the quality of the data used to train models. A responsible dataset should: Be diverse, representing different populations, environments, and conditions to reduce bias Be sourced from reputable and appropriate sources, ensuring data quality and ethical use Have balanced categories, preventing the model from favoring one class over others and reducing the risk of discriminatory outcomes These characteristics help ensure that the resulting image classification model behaves fairly, performs reliably across groups, and aligns with AWS Responsible AI best practices. Why the other options are incorrect: B focuses on dataset size rather than quality, balance, or representativeness. C increases the risk of bias and poor generalization. D limits diversity and does not inherently ensure fairness or accountability. AWS AI Study Guide References: AWS Responsible AI principles: fairness and data quality AWS guidance on dataset selection and preparation for responsible ML
</details>

---

### Question 63
`4.1 Responsible AI Principles, Bias Detection & Guardrails`

A company wants to build a customer-facing generative AI application. The application must block or mask sensitive information. The application must also detect hallucinations.Which solution will meet these requirements with the LEAST operational overhead?

- [ ] A) Use AWS Lambda functions to build a policy evaluator.
- [ ] B) Select a foundation model (FM) that includes policies that remove harmful content by default.
- [ ] C) Use Amazon Bedrock Guardrails to implement safeguards for the application based on use cases.
- [ ] D) Host a custom-built policy evaluator on Amazon EC2 instances.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 4.1 Responsible AI Principles, Bias Detection & Guardrails
- **Explanation:** Comprehensive and Detailed Explanation (AWS AI documents): AWS recommends using managed, purpose-built services to enforce safety, compliance, and responsible AI controls in generative AI applications in order to minimize operational complexity and maintenance effort. Amazon Bedrock Guardrails are specifically designed to help customers: Block or mask sensitive information, such as personally identifiable information (PII) Detect and reduce hallucinations by enforcing grounding and response constraints Apply content filters, topic restrictions, and safety policies consistently across generative AI applications Configure safeguards without building or managing custom infrastructure Because Guardrails are fully managed and integrated directly with Amazon Bedrock, they require minimal setup, no custom code for policy enforcement, and no infrastructure management, resulting in the least operational overhead. Why the other options are less suitable: A. AWS Lambda policy evaluator requires custom logic, testing, monitoring, and ongoing maintenance. B. FM default policies alone are insufficient because they do not provide application-specific masking, hallucination detection, or configurable governance controls. D. Custom EC2-based policy evaluators introduce the highest operational overhead due to server management, scaling, patching, and monitoring. AWS AI Study Guide References: Amazon Bedrock overview and safety features Amazon Bedrock Guardrails for responsible generative AI AWS best practices for building secure and governed generative AI applications
</details>

---

### Question 64
`4.1 Responsible AI Principles, Bias Detection & Guardrails`

A company wants to use an AI model to generate labels for online news articles that the company publishes. The company selects a foundation model (FM) instead of a conventional ML model for this task.What is one advantage of using an FM instead of a conventional ML model to meet this requirement?

- [ ] A) An FM does not require training.
- [ ] B) An FM is smaller and faster.
- [ ] C) An FM is more transparent.
- [ ] D) An FM is not biased.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 4.1 Responsible AI Principles, Bias Detection & Guardrails
- **Explanation:** Option A is the intended answer because a foundation model is already pre-trained on a very large and diverse corpus and can often perform downstream tasks such as classification or labeling through prompting without the customer first training a model specifically for that task. AWS defines a foundation model as “a large pre-trained model that is adaptable to many downstream tasks.” AWS lists classification among the use cases supported by foundation models. AWS also recommends first attempting to customize foundation-model behavior through prompt engineering because well-designed prompts can achieve desired results without fine-tuning or changing model weights . Therefore, for classifying or generating labels for news articles, the organization can instruct a suitable FM to assign categories using zero-shot or few-shot prompting instead of collecting a large labeled training dataset and training a dedicated conventional classifier. The wording “does not require training” should be interpreted from the company ' s implementation perspective. The FM itself was certainly trained previously by its provider. The advantage is that the customer does not necessarily need to conduct task-specific model training before using the FM for this downstream labeling task. Option B is incorrect because FMs are generally substantially larger than conventional task-specific ML models and can require more compute during inference. Option C is incorrect because foundation models, particularly large neural models, are generally not inherently more transparent or interpretable than simpler traditional ML algorithms. Option D is also incorrect. Foundation models can exhibit biases arising from training data, model design, prompting, or deployment context. AWS responsible AI practices explicitly recognize fairness and bias as areas requiring evaluation and mitigation. Because a pre-trained FM can generalize to classification and other downstream tasks without the organization developing a newly trained task-specific model, the key advantage presented by these choices is A. An FM does not require training . ===========
</details>

---

### Question 65
`4.1 Responsible AI Principles, Bias Detection & Guardrails`

A machine learning team is performing a responsible-AI bias and fairness evaluation for a loan-approval model before and after it goes live. Arrange the following activities in the correct order, from first to last.

- [ ] A) Run bias metrics on the trained model's predictions to compare outcomes across the protected groups
- [ ] B) Inspect the training dataset for class imbalance and under-representation of protected groups
- [ ] C) Define the fairness criteria and choose which attributes, such as age or gender, count as sensitive
- [ ] D) Record the intended use, evaluation results, and residual risk in a model card for reviewers
- [ ] E) Monitor the deployed endpoint for bias and feature-attribution drift over time

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C, B, A, D, E`
- **Topic:** 4.1 Responsible AI Principles, Bias Detection & Guardrails
- **Explanation:** You must first define the fairness criteria and identify the sensitive attributes, because every later measurement depends on knowing which groups you are comparing and what fair means for this use case. With that settled you analyze the training data for imbalance (pre-training bias), then measure the trained model's predictions across groups (post-training bias), document the intended use and findings in a model card, and finally monitor the live endpoint for drift, which only exists once the model is in production. A learner should anchor the sequence to the lifecycle: criteria and definitions come before any data analysis, data bias is checked before model bias, governance documentation captures the results before release, and production monitoring is necessarily last. A tempting mistake is to analyze the training data first, but without agreed fairness criteria and a defined set of sensitive attributes you would not know which imbalances actually matter.
</details>

---

### Question 66
`4.2 Transparent & Explainable AI Models`

A software company has deployed an AI model to translate paragraphs of text into a user ' s chosen language. The model can produce a confidence score for the translations. The company wants to incorporate its employees into a review process to validate and improve the model ' s translations.Which AWS solution will meet these requirements?

- [ ] A) Amazon SageMaker Clarify
- [ ] B) Amazon Augmented AI (Amazon A2I)
- [ ] C) Amazon SageMaker Model Monitor
- [ ] D) Amazon Bedrock Agents

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 4.2 Transparent & Explainable AI Models
- **Explanation:** Amazon Augmented AI (Amazon A2I) is designed to enable human review workflows for machine learning predictions where human judgment is required. AWS documentation states that A2I allows organizations to integrate human reviewers into AI workflows to review low-confidence predictions or samples selected by business rules. This directly aligns with the requirement to involve employees in validating and improving translation outputs. In this scenario, the translation model produces a confidence score, which is a common trigger used by Amazon A2I to route predictions to human reviewers. AWS explicitly describes that A2I supports use cases such as natural language processing, translation, content moderation, and document processing, where automated models may need human oversight to ensure accuracy and quality. Amazon A2I provides managed workflows, reviewer task interfaces, and audit trails that allow employees to review, correct, and validate model outputs. The feedback collected through A2I can then be used to improve future model training, increasing translation quality over time. The other options do not meet the requirement. Amazon SageMaker Clarify focuses on bias detection and explainability, not human review workflows. Amazon SageMaker Model Monitor is used to detect data drift and model performance degradation in production, not to involve humans in validating predictions. Amazon Bedrock Agents are designed to orchestrate tasks and interactions with foundation models, not to manage human-in-the-loop review processes. AWS positions Amazon A2I as a core service for implementing human-in-the-loop machine learning, making it the correct solution for incorporating employees into a structured translation review process.
</details>

---

### Question 67
`4.1 Responsible AI Principles, Bias Detection & Guardrails`

An AI practitioner is using an Amazon SageMaker notebook to train an ML prediction model for fraud detection. The company wants the model to be accurate for an unseen dataset.Which two characteristics does the AI practitioner want the model to have?

- [ ] A) High variance / high bias
- [ ] B) High variance / low bias
- [ ] C) Low variance / high bias
- [ ] D) Low variance / low bias

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `D`
- **Topic:** 4.1 Responsible AI Principles, Bias Detection & Guardrails
- **Explanation:** Comprehensive and Detailed Explanation (AWS AI documents): AWS machine learning fundamentals emphasize the bias–variance tradeoff as a core concept in building models that generalize well to unseen data. A model that is accurate on unseen (test or production) data must balance these two properties effectively. Low bias means the model can capture the underlying patterns in the data and is not overly simplistic. Low variance means the model’s predictions are stable and not overly sensitive to fluctuations or noise in the training dataset. A model with low bias and low variance is best positioned to generalize well to new, unseen fraud data, which is critical in fraud detection systems where patterns evolve and false positives or false negatives can be costly. Why the other options are incorrect: High bias leads to underfitting and poor learning of fraud patterns. High variance leads to overfitting, where the model performs well on training data but poorly on unseen data. AWS AI Study Guide References: AWS Machine Learning concepts: bias, variance, and generalization AWS best practices for model training and evaluation in Amazon SageMaker
</details>

---

### Question 68
`4.1 Responsible AI Principles, Bias Detection & Guardrails`

Which term is an example of output vulnerability?

- [ ] A) Model misuse
- [ ] B) Data poisoning
- [ ] C) Data leakage
- [ ] D) Parameter stealing

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 4.1 Responsible AI Principles, Bias Detection & Guardrails
- **Explanation:** Model misuse is a key example of output vulnerability, where the output of a model can be intentionally or unintentionally used in ways that create harm or deviate from the model’s intended purpose. According to AWS Responsible AI guidance, output vulnerabilities refer to flaws or weaknesses in how a model’s predictions or generations are interpreted or used by external systems or users. This could involve using a generative model to produce harmful content, manipulate outputs to spread misinformation, or expose private information. AWS recommends that safeguards such as Guardrails, Human-in-the-Loop (HITL) validation, and ethical guidelines be enforced to mitigate these output risks. In contrast, data poisoning and data leakage are input-level vulnerabilities that corrupt model training, and parameter stealing is a model-level attack where internal configurations are extracted. Model misuse specifically reflects how outputs can be abused, making it a textbook example of output vulnerability. Referenced AWS AI/ML Documents and Study Guides: AWS Responsible AI Whitepaper – Output Vulnerabilities Amazon Bedrock Documentation – Guardrails for Responsible Generation
</details>

---

### Question 69
`4.1 Responsible AI Principles, Bias Detection & Guardrails`

A healthcare organization uses an ML model to flag abnormal lab results. To ensure responsible AI practices, it wants medical professionals to review any prediction the model is uncertain about before the result is sent to patients. Which AWS service meets this requirement?

- [ ] A) Amazon SageMaker Clarify
- [ ] B) Amazon Augmented AI (Amazon A2I)
- [ ] C) Amazon SageMaker Model Monitor
- [ ] D) Amazon Bedrock Guardrails

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 4.1 Responsible AI Principles, Bias Detection & Guardrails
- **Explanation:** Amazon Augmented AI (Amazon A2I) enables human review workflows where predictions below a confidence threshold are routed to qualified reviewers, so medical professionals can verify uncertain results before they reach patients, supporting responsible AI through human oversight. Amazon SageMaker Clarify detects bias and explains predictions but does not route uncertain predictions to human reviewers. Amazon SageMaker Model Monitor detects drift in deployed models rather than enabling human review of individual predictions. Amazon Bedrock Guardrails filter content from generative AI models but do not create human review loops for traditional ML predictions.
</details>

---

### Question 70
`4.1 Responsible AI Principles, Bias Detection & Guardrails`

A publishing company uses a generative AI model to create illustrations for its books. The company discovers that some generated images closely resemble copyrighted artwork from other publishers. Which responsible AI concern does this represent?

- [ ] A) Model hallucination
- [ ] B) Intellectual property infringement
- [ ] C) Data drift
- [ ] D) Overfitting

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 4.1 Responsible AI Principles, Bias Detection & Guardrails
- **Explanation:** When a generative AI model produces outputs that closely resemble copyrighted works, it raises the risk of intellectual property infringement, which is a legal risk of working with generative AI that companies must address through proper data curation and output review. Model hallucination refers to generating plausible but factually incorrect content, not reproducing existing copyrighted material. Data drift describes changes in input data patterns over time. Overfitting means a model memorizes training data too closely and generalizes poorly, which is a different technical problem from IP infringement.
</details>

---
