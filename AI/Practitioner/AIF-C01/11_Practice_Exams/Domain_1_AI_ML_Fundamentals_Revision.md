# Domain 1 Revision Questions: Fundamentals of AI and ML

> **Domain:** Domain 1: Fundamentals of AI and Machine Learning (20% Exam Weight)  
> **Exam Alignment:** Official AWS Certified AI Practitioner (`AIF-C01`) v1.2 (October 2026)  
> **Question Count:** 100 Curated, Non-Repetitive Scenario Questions  
> **Coverage Highlights:** 10 v1.2-Aligned Questions | 95 High-Frequency Corroborated Questions  
> **Format:** Multiple Choice & Multiple Response with Collapsible Answers & Rationales Below Each Question

---

## Topic Distribution

| Topic | Questions |
|:---|---:|
| 1.2 Practical AI Use Cases & AWS Managed AI Services | 43 |
| 1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms | 38 |
| 1.3 AI/ML Development Lifecycle, MLOps & ML Metrics | 19 |

---

### Question 1
`1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms` `v1.2 Focus` `High Frequency`

A company wants to display the total sales for its top-selling products across various retail locations in the past 12 months.Which AWS solution should the company use to automate the generation of graphs?

- [ ] A) Amazon Q in Amazon EC2
- [ ] B) Amazon Q Developer
- [ ] C) Amazon Q in Amazon QuickSight
- [ ] D) Amazon Q in AWS Chatbot

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms
- **Explanation:** Explanation: Amazon QuickSight is a fully managed business intelligence (BI) service that allows users to create and publish interactive dashboards that include visualizations like graphs, charts, and tables. "Amazon Q" is the natural language query feature within Amazon QuickSight. It enables users to ask questions about their data in natural language and receive visual responses such as graphs. Option C (Correct): "Amazon Q in Amazon QuickSight": This is the correct answer because Amazon QuickSight Q is specifically designed to allow users to explore their data through natural language queries, and it can automatically generate graphs to display sales data and other metrics. This makes it an ideal choice for the company to automate the generation of graphs showing total sales for its top-selling products across various retail locations. Option A, B, and D: These options are incorrect: A. Amazon Q in Amazon EC2: Amazon EC2 is a compute service that provides virtual servers, but it is not directly related to generating graphs or providing natural language querying features. B. Amazon Q Developer: This is not an existing AWS service or feature. D. Amazon Q in AWS Chatbot: AWS Chatbot is a service that integrates with Amazon Chime and Slack for monitoring and managing AWS resources, but it is not used for generating graphs based on sales data. AWS AI Practitioner Reference: Amazon QuickSight Q is designed to provide insights from data by using natural language queries, making it a powerful tool for generating automated graphs and visualizations directly from queried data. Business Intelligence (BI) on AWS: AWS services such as Amazon QuickSight provide business intelligence capabilities, including automated reporting and visualization features, which are ideal for companies seeking to visualize data like sales trends over time.
</details>

---

### Question 2
`1.2 Practical AI Use Cases & AWS Managed AI Services` `High Frequency`

A company has built an image classification model to predict plant diseases from photos of plant leaves. The company wants to evaluate how many images the model classified correctly.Which evaluation metric should the company use to measure the model ' s performance?

- [ ] A) R-squared score
- [ ] B) Accuracy
- [ ] C) Root mean squared error (RMSE)
- [ ] D) Learning rate

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 1.2 Practical AI Use Cases & AWS Managed AI Services
- **Explanation:** Explanation: Accuracy is the most appropriate metric to measure the performance of an image classification model. It indicates the percentage of correctly classified images out of the total number of images. In the context of classifying plant diseases from images, accuracy will help the company determine how well the model is performing by showing how many images were correctly classified. Option B (Correct): "Accuracy": This is the correct answer because accuracy measures the proportion of correct predictions made by the model, which is suitable for evaluating the performance of a classification model. Option A: "R-squared score" is incorrect as it is used for regression analysis, not classification tasks. Option C: "Root mean squared error (RMSE)" is incorrect because it is also used for regression tasks to measure prediction errors, not for classification accuracy. Option D: "Learning rate" is incorrect as it is a hyperparameter for training, not a performance metric. AWS AI Practitioner Reference: Evaluating Machine Learning Models on AWS: AWS documentation emphasizes the use of appropriate metrics, like accuracy, for classification tasks.
</details>

---

### Question 3
`1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms` `High Frequency`

A company is building an application that needs to generate synthetic data that is based on existing data. Which type of model can the company use to meet this requirement?

- [ ] A) Generative adversarial network (GAN)
- [ ] B) XGBoost
- [ ] C) Residual neural network
- [ ] D) WaveNet

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms
- **Explanation:** Explanation: Generative adversarial networks (GANs) are a type of deep learning model used for generating synthetic data based on existing datasets. GANs consist of two neural networks (a generator and a discriminator) that work together to create realistic data. Option A (Correct): "Generative adversarial network (GAN)": This is the correct answer because GANs are specifically designed for generating synthetic data that closely resembles the real data they are trained on. Option B: "XGBoost" is a gradient boosting algorithm for classification and regression tasks, not for generating synthetic data. Option C: "Residual neural network" is primarily used for improving the performance of deep networks, not for generating synthetic data. Option D: "WaveNet" is a model architecture designed for generating raw audio waveforms, not synthetic data in general. AWS AI Practitioner Reference: GANs on AWS for Synthetic Data Generation: AWS supports the use of GANs for creating synthetic datasets, which can be crucial for applications like training machine learning models in environments where real data is scarce or sensitive.
</details>

---

### Question 4
`1.2 Practical AI Use Cases & AWS Managed AI Services` `High Frequency`

A company has built a chatbot that can respond to natural language questions with images. The company wants to ensure that the chatbot does not return inappropriate or unwanted images.Which solution will meet these requirements?

- [ ] A) Implement moderation APIs.
- [ ] B) Retrain the model with a general public dataset.
- [ ] C) Perform model validation.
- [ ] D) Automate user feedback integration.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 1.2 Practical AI Use Cases & AWS Managed AI Services
- **Explanation:** Explanation: Moderation APIs, such as Amazon Rekognition’s Content Moderation API, can help filter and block inappropriate or unwanted images from being returned by a chatbot. These APIs are specifically designed to detect and manage undesirable content in images. Option A (Correct): "Implement moderation APIs": This is the correct answer because moderation APIs are designed to identify and filter inappropriate content, ensuring the chatbot does not return unwanted images. Option B: "Retrain the model with a general public dataset" is incorrect because retraining does not directly prevent inappropriate content from being returned. Option C: "Perform model validation" is incorrect as it ensures model correctness, not content moderation. Option D: "Automate user feedback integration" is incorrect because user feedback does not prevent inappropriate images in real-time. AWS AI Practitioner Reference: AWS Content Moderation Services: AWS provides moderation APIs for filtering unwanted content from applications.
</details>

---

### Question 5
`1.2 Practical AI Use Cases & AWS Managed AI Services` `High Frequency`

A company manually reviews all submitted resumes in PDF format. As the company grows, the company expects the volume of resumes to exceed the company ' s review capacity. The company needs an automated system to convert the PDF resumes into plain text format for additional processing.Which AWS service meets this requirement?

- [ ] A) Amazon Textract
- [ ] B) Amazon Personalize
- [ ] C) Amazon Lex
- [ ] D) Amazon Transcribe

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 1.2 Practical AI Use Cases & AWS Managed AI Services
- **Explanation:** Explanation: Amazon Textract is a service that automatically extracts text and data from scanned documents, including PDFs. It is the best choice for converting resumes from PDF format to plain text for further processing. Amazon Textract: Extracts text, forms, and tables from scanned documents accurately. Ideal for automating the process of converting PDF resumes into plain text format. Why Option A is Correct: Automation of Text Extraction: Textract is designed to handle large volumes of documents and convert them into machine-readable text, perfect for the company's need. Scalability and Efficiency: Supports scalability to handle a growing volume of resumes as the company expands. Why Other Options are Incorrect: B. Amazon Personalize: Used for creating personalized recommendations, not for text extraction. C. Amazon Lex: A service for building conversational interfaces, not for processing documents. D. Amazon Transcribe: Used for converting speech to text, not for extracting text from documents.
</details>

---

### Question 6
`1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms` `High Frequency`

A company wants to develop an educational game where users answer questions such as the following: "A jar contains six red, four green, and three yellow marbles. What is the probability of choosing a green marble from the jar?" Which solution meets these requirements with the LEAST operational overhead?

- [ ] A) Use supervised learning to create a regression model that will predict probability.
- [ ] B) Use reinforcement learning to train a model to return the probability.
- [ ] C) Use code that will calculate probability by using simple rules and computations.
- [ ] D) Use unsupervised learning to create a model that will estimate probability density.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms
- **Explanation:** Explanation: The problem involves a simple probability calculation that can be handled efficiently by straightforward mathematical rules and computations. Using machine learning techniques would introduce unnecessary complexity and operational overhead. Option C (Correct): "Use code that will calculate probability by using simple rules and computations": This is the correct answer because it directly solves the problem with minimal overhead, using basic probability rules. Option A: "Use supervised learning to create a regression model" is incorrect as it overcomplicates the solution for a simple probability problem. Option B: "Use reinforcement learning to train a model" is incorrect because reinforcement learning is not needed for a simple probability calculation. Option D: "Use unsupervised learning to create a model" is incorrect as unsupervised learning is not applicable to this task. AWS AI Practitioner Reference: Choosing the Right Solution for AI Tasks: AWS recommends using the simplest and most efficient approach to solve a given problem, avoiding unnecessary machine learning techniques for straightforward tasks.
</details>

---

### Question 7
`1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms` `High Frequency`

An AI practitioner has a database of animal photos. The AI practitioner wants to automatically identify and categorize the animals in the photos without manual human effort.Which strategy meets these requirements?

- [ ] A) Object detection
- [ ] B) Anomaly detection
- [ ] C) Named entity recognition
- [ ] D) Inpainting

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms
- **Explanation:** Explanation: Object detection is the correct strategy for automatically identifying and categorizing animals in photos. Object Detection: A computer vision technique that identifies and locates objects within an image and assigns them to predefined categories. Ideal for tasks such as identifying animals in photos, where the goal is to detect specific objects (animals) and categorize them accordingly. Why Option A is Correct: Automatic Identification: Object detection models can automatically identify different types of animals in the images without manual intervention. Categorization Capability: Assigns labels to detected objects, fulfilling the requirement for categorizing animals. Why Other Options are Incorrect: B. Anomaly detection: Identifies outliers or unusual patterns, not specific objects in images. C. Named entity recognition: Used in NLP to identify entities in text, not for image processing. D. Inpainting: Used for filling in missing parts of images, not for detecting or categorizing objects.
</details>

---

### Question 8
`1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms` `v1.2 Focus` `High Frequency`

A company is using an Amazon Nova Canvas model to generate images. The model generates images successfully. The company needs to prevent the model from including specific items in the generated images. Which solution will meet this requirement?

- [ ] A) Use a higher temperature value.
- [ ] B) Use a more detailed prompt.
- [ ] C) Use a negative prompt.
- [ ] D) Use another foundation model (FM).

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms
- **Explanation:** A negative prompt is used to specify items or characteristics that you want the image generation model to avoid including in the output, ensuring that specific items are excluded from generated images.
</details>

---

### Question 9
`1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms` `High Frequency`

A company wants to build a lead prioritization application for its employees to contact potential customers. The application must give employees the ability to view and adjust the weights assigned to different variables in the model based on domain knowledge and expertise.Which ML model type meets these requirements?

- [ ] A) Logistic regression model
- [ ] B) Deep learning model built on principal components
- [ ] C) K-nearest neighbors (k-NN) model
- [ ] D) Neural network

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms
- **Explanation:** A: Incorrect. Does not fulfill the core requirement: Select an interpretable machine learning model whose feature weights can be reviewed and adjusted by domain experts. | B: Incorrect. Does not fulfill the core requirement: Select an interpretable machine learning model whose feature weights can be reviewed and adjusted by domain experts. | C: Incorrect. Does not fulfill the core requirement: Select an interpretable machine learning model whose feature weights can be reviewed and adjusted by domain experts. | D: Incorrect. Does not fulfill the core requirement: Select an interpretable machine learning model whose feature weights can be reviewed and adjusted by domain experts.
</details>

---

### Question 10
`1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms` `High Frequency`

A company wants to build and deploy ML models on AWS without writing any code.Which AWS service or feature meets these requirements?

- [ ] A) Amazon SageMaker Canvas
- [ ] B) Amazon Rekognition
- [ ] C) AWS DeepRacer
- [ ] D) Amazon Comprehend

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms
- **Explanation:** Amazon SageMaker Canvas offers a no-code visual interface that lets users build, train, and deploy custom ML models without writing any code, which is exactly what the company needs. Amazon Rekognition (Computer Vision) and Amazon Comprehend (Natural Language Processing) are pre-built AI services that return predictions from their own models rather than letting you build and deploy your own. AWS DeepRacer is an educational tool for learning Reinforcement Learning through a simulated race car, not a service for building business ML models.
</details>

---

### Question 11
`1.2 Practical AI Use Cases & AWS Managed AI Services` `v1.2 Focus`

A media company wants to use an AWS-developed foundation model to generate marketing copy and images. Which AWS service provides first-party foundation models built by Amazon?

- [ ] A) Amazon Rekognition
- [ ] B) Amazon Nova
- [ ] C) Amazon Comprehend
- [ ] D) Amazon Polly

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 1.2 Practical AI Use Cases & AWS Managed AI Services
- **Explanation:** Amazon Nova is a family of foundation models developed by AWS that can generate text, images, and other content, making it the appropriate choice when a company wants to use first-party Amazon-built foundation models for content generation. Amazon Rekognition analyzes images and video for object detection and facial recognition but does not generate content. Amazon Comprehend extracts insights such as sentiment and entities from text. Amazon Polly converts text to speech. None of these is a generative foundation model built by Amazon.
</details>

---

### Question 12
`1.2 Practical AI Use Cases & AWS Managed AI Services` `v1.2 Focus`

An enterprise is modernizing legacy applications and wants an AWS service that helps transform and migrate workloads using AI-assisted tooling. Which AWS service meets this requirement?

- [ ] A) AWS Transform
- [ ] B) Amazon Textract
- [ ] C) Amazon Translate
- [ ] D) Amazon Transcribe

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 1.2 Practical AI Use Cases & AWS Managed AI Services
- **Explanation:** AWS Transform is an AWS service that uses AI-assisted tooling to help enterprises transform and modernize their legacy applications and workloads, which directly meets the company's requirement. Amazon Textract extracts text and data from documents. Amazon Translate converts text between languages. Amazon Transcribe converts speech to text. None of these is designed for application modernization and transformation.
</details>

---

### Question 13
`1.2 Practical AI Use Cases & AWS Managed AI Services` `v1.2 Focus`

A software team wants to use AI to help define requirements, generate design documents, and implement features based on specifications. Which AWS service supports this spec-driven development workflow?

- [ ] A) Amazon Personalize
- [ ] B) Amazon Rekognition
- [ ] C) Kiro
- [ ] D) Amazon Polly

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 1.2 Practical AI Use Cases & AWS Managed AI Services
- **Explanation:** Kiro is an AI-powered development environment that supports spec-driven development, helping teams define requirements, generate design documents, and implement features based on specifications. Amazon Personalize generates recommendations based on user behavior. Amazon Rekognition analyzes images and video. Amazon Polly converts text to speech. None of these supports spec-driven software development workflows.
</details>

---

### Question 14
`1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms` `High Frequency`

A company has developed an ML model for image classification. The company wants to deploy the model to production so that a web application can use the model. The company needs to implement a solution to host the model and serve predictions without managing any of the underlying infrastructure. Which solution will meet these requirements?

- [ ] A) Use Amazon SageMaker Serverless Inference to deploy the model.
- [ ] B) Use Amazon CloudFront to deploy the model.
- [ ] C) Use Amazon API Gateway to host the model and serve predictions.
- [ ] D) Use AWS Batch to host the model and serve predictions.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms
- **Explanation:** Explanation: Amazon SageMaker Serverless Inference is the correct solution for deploying an ML model to production in a way that allows a web application to use the model without the need to manage the underlying infrastructure. Amazon SageMaker Serverless Inference provides a fully managed environment for deploying machine learning models. It automatically provisions, scales, and manages the infrastructure required to host the model, removing the need for the company to manage servers or other underlying infrastructure. Why Option A is Correct: No Infrastructure Management: SageMaker Serverless Inference handles the infrastructure management for deploying and serving ML models. The company can simply provide the model and specify the required compute capacity, and SageMaker will handle the rest. Cost-Effectiveness: The serverless inference option is ideal for applications with intermittent or unpredictable traffic, as the company only pays for the compute time consumed while handling requests. Integration with Web Applications: This solution allows the model to be easily accessed by web applications via RESTful APIs, making it an ideal choice for hosting the model and serving predictions. Why Other Options are Incorrect: B. Use Amazon CloudFront to deploy the model: CloudFront is a content delivery network (CDN) service for distributing content, not for deploying ML models or serving predictions. C. Use Amazon API Gateway to host the model and serve predictions: API Gateway is used for creating, deploying, and managing APIs, but it does not provide the infrastructure or the required environment to host and run ML models. D. Use AWS Batch to host the model and serve predictions: AWS Batch is designed for running batch computing workloads and is not optimized for real-time inference or hosting machine learning models. Thus, A is the correct answer, as it aligns with the requirement of deploying an ML model without managing any underlying infrastructure.
</details>

---

### Question 15
`1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms` `High Frequency`

A company wants to build an ML model to detect abnormal patterns in sensor data. The company does not have labeled data for training. Which ML method will meet these requirements?

- [ ] A) Linear regression
- [ ] B) Classification
- [ ] C) Decision tree
- [ ] D) Autoencoders

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `D`
- **Topic:** 1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms
- **Explanation:** The correct answer is D because autoencoders are an unsupervised machine learning method commonly used for anomaly detection when labeled data is not available. From AWS documentation: " Autoencoders learn to compress and reconstruct input data. During anomaly detection, they learn normal patterns in data. Data points that the model cannot accurately reconstruct are flagged as anomalies. " This approach is ideal when there is no labeled data and when patterns must be learned based on normal behavior alone — a common situation in IoT sensor data environments. Explanation of other options: A. Linear regression requires labeled data and is used for predicting continuous values. B. Classification requires labeled data to assign inputs into categories. C. Decision trees are supervised learning models and also require labeled datasets. Referenced AWS AI/ML Documents and Study Guides: AWS Machine Learning Specialty Guide – Unsupervised Learning Techniques Amazon SageMaker Examples – Anomaly Detection Using Autoencoders
</details>

---

### Question 16
`1.3 AI/ML Development Lifecycle, MLOps & ML Metrics` `High Frequency`

A food service company wants to develop an ML model to help decrease daily food waste and increase sales revenue. The company needs to continuously improve the model ' s accuracy.Which solution meets these requirements?

- [ ] A) Use Amazon SageMaker AI and iterate with the most recent data.
- [ ] B) Use Amazon Personalize and iterate with historical data.
- [ ] C) Use Amazon CloudWatch to analyze customer orders.
- [ ] D) Use Amazon Rekognition to optimize the model.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 1.3 AI/ML Development Lifecycle, MLOps & ML Metrics
- **Explanation:** Amazon SageMaker is AWS’s fully managed ML service that supports retraining and deploying models with new, recent data for continuous improvement. This directly meets the requirement to iterate and continuously improve model accuracy. A is correct: " Amazon SageMaker enables teams to retrain models using the most recent data, ensuring ongoing improvement in model accuracy. " (Reference: Amazon SageMaker Overview) B (Amazon Personalize) is for recommendations, not general ML or waste reduction. C (CloudWatch) is for monitoring, not ML training or deployment. D (Rekognition) is for image/video analysis.
</details>

---

### Question 17
`1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms` `High Frequency`

A company is using domain-specific models. The company wants to avoid creating new models from the beginning. The company instead wants to adapt pre-trained models to create models for new, related tasks. Which ML strategy meets these requirements?

- [ ] A) Increase the number of epochs.
- [ ] B) Use transfer learning.
- [ ] C) Decrease the number of epochs.
- [ ] D) Use unsupervised learning.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms
- **Explanation:** A: Incorrect. Does not fulfill the core requirement: Identify transfer learning as the strategy for adapting a pretrained model to a related task. | B: Correct. Aligns with exam competency: Identify transfer learning as the strategy for adapting a pretrained model to a related task. | C: Incorrect. Does not fulfill the core requirement: Identify transfer learning as the strategy for adapting a pretrained model to a related task. | D: Correct. Aligns with exam competency: Identify transfer learning as the strategy for adapting a pretrained model to a related task.
</details>

---

### Question 18
`1.3 AI/ML Development Lifecycle, MLOps & ML Metrics` `v1.2 Focus`

A company has deployed a fraud-detection model and wants to track ongoing model quality metrics like accuracy and precision in production, in addition to business metrics like cost per transaction reviewed. Which concept does this practice belong to?

- [ ] A) Model Context Protocol (MCP)
- [ ] B) MLOps (ML Operations)
- [ ] C) Retrieval Augmented Generation (RAG)
- [ ] D) Prompt engineering

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 1.3 AI/ML Development Lifecycle, MLOps & ML Metrics
- **Explanation:** Data drift refers to the degradation of model performance over time caused by changes in the statistical distribution of input data compared to the original baseline training data.
</details>

---

### Question 19
`1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms` `High Frequency`

Sentiment analysis is a subset of which broader field of AI?

- [ ] A) Computer vision
- [ ] B) Robotics
- [ ] C) Natural language processing (NLP)
- [ ] D) Time series forecasting

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms
- **Explanation:** Sentiment analysis is the task of determining the emotional tone or intent behind a body of text (positive, negative, neutral). This falls under Natural Language Processing (NLP) because it deals with understanding and processing human language. Computer vision relates to images, robotics to autonomous machines, and time series forecasting to predicting values from sequential data. ???? Reference: AWS ML Glossary – NLP
</details>

---

### Question 20
`1.2 Practical AI Use Cases & AWS Managed AI Services` `High Frequency`

A company wants to find groups for its customers based on the customers’ demographics and buying patterns. Which algorithm should the company use to meet this requirement?

- [ ] A) K-nearest neighbors (k-NN)
- [ ] B) K-means
- [ ] C) Decision tree
- [ ] D) Support vector machine

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 1.2 Practical AI Use Cases & AWS Managed AI Services
- **Explanation:** K-means is a clustering algorithm used in unsupervised learning to group data points into clusters based on their similarities. It is well-suited for finding patterns in customer demographics and buying behavior. The algorithm identifies groups (clusters) of customers with similar characteristics, which can then be used for targeted marketing, personalized recommendations, or segmentation.
</details>

---

### Question 21
`1.3 AI/ML Development Lifecycle, MLOps & ML Metrics` `v1.2 Focus`

Which concept describes when the statistical properties of production data change compared to training data, causing model performance to degrade?

- [ ] A) Model overfitting
- [ ] B) Data drift
- [ ] C) Feature explosion
- [ ] D) Gradient vanishing

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 1.3 AI/ML Development Lifecycle, MLOps & ML Metrics
- **Explanation:** Data drift occurs when the statistical distribution of production (inference) data differs from the training data distribution. This can cause model predictions to become less accurate over time. For example, a customer behavior model trained on pre-pandemic data may experience drift when customer patterns change. AWS's managed drift monitor, Amazon SageMaker Model Monitor, is no longer open to new customers; its replacement guidance uses open-source SageMaker AI monitoring solutions, Amazon Quick Sight dashboards, and Amazon CloudWatch. Overfitting occurs during training, not production. Exam tip: Types of drift include data drift (input changes), concept drift (relationship between input and output changes), and prediction drift (output distribution changes).
</details>

---

### Question 22
`1.2 Practical AI Use Cases & AWS Managed AI Services` `v1.2 Focus`

An operations team is scoping AI projects and wants to identify which scenarios are better suited to agentic AI rather than a single-step prediction model. Which two scenarios below are best suited to agentic AI? (Select TWO.)

- [ ] A) An assistant that looks up account details, opens a support ticket, and emails a confirmation, adjusting its plan if a step fails
- [ ] B) A model that predicts a single numeric churn-risk score for each customer from account features
- [ ] C) A system that autonomously researches a topic across multiple internal tools, then drafts and sends a report without further instruction
- [ ] D) A model that classifies incoming support tickets into one of five predefined categories
- [ ] E) A model that groups customers into segments based on past purchase history

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A, C`
- **Topic:** 1.2 Practical AI Use Cases & AWS Managed AI Services
- **Explanation:** A: This scenario requires autonomously planning and executing a multi-step sequence of actions across tools and adapting when a step fails, which is the defining behavior of agentic AI. | B: Producing a single numeric score from a fixed set of features is a one-step prediction task, which is handled by a traditional regression model rather than an autonomous multi-step agent. | C: Autonomously chaining research, drafting, and sending actions across tools without further instruction matches the goal-directed, multi-step planning that defines agentic AI. | D: Assigning a ticket to one of a fixed set of categories is a single-step classification task and does not involve autonomous multi-step planning or tool use. | E: Grouping customers into segments from historical data is a single-step clustering task and does not involve autonomous planning or sequenced actions.
</details>

---

### Question 23
`1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms` `v1.2 Focus`

A travel company deploys a system that receives a traveler's goal, breaks it into sub-tasks such as searching flights and booking hotels, calls the relevant booking APIs on its own, and adjusts its plan when a flight becomes unavailable. Which term best describes this system?

- [ ] A) Agentic AI, because it autonomously plans, takes actions through external tools, and adapts to reach a goal.
- [ ] B) Generative AI, because it only produces new text describing possible travel itineraries for a human to book.
- [ ] C) Computer vision, because it processes airport camera footage to track traveler movement through terminals.
- [ ] D) Batch inferencing, because it processes a large queue of travel requests together on a fixed daily schedule.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms
- **Explanation:** A: This is correct because agentic AI describes systems that autonomously break a goal into sub-tasks, take actions through external tools such as booking APIs, and adapt their plan based on results. | B: This is incorrect because generative AI on its own only produces content for a human to act on, whereas this system independently calls booking APIs and adapts its plan without human execution. | C: This is incorrect because the scenario involves planning and calling booking APIs, not analyzing camera footage or visual data of travelers. | D: This is incorrect because the system reacts and adapts to a single traveler's changing plan in real time, rather than processing a large queue of requests together on a fixed schedule.
</details>

---

### Question 24
`1.3 AI/ML Development Lifecycle, MLOps & ML Metrics` `v1.2 Focus`

A deployed model's accuracy has dropped because customer behavior in production no longer matches the training data. Which MLOps practice addresses this?

- [ ] A) Raise the temperature setting so outputs vary more
- [ ] B) Monitor production data and retrain on recent data
- [ ] C) Move the endpoint to a larger instance type
- [ ] D) Delete older training data to reduce storage costs

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 1.3 AI/ML Development Lifecycle, MLOps & ML Metrics
- **Explanation:** When production inputs drift away from the training data, model quality degrades. The AIF-C01 exam guide lists model monitoring and model re-training among the fundamental MLOps concepts (objective 1.3.5): track prediction and data-quality metrics in production and retrain the model when they slip. Temperature is an inference setting for generative models, a larger instance changes speed rather than accuracy, and deleting data does not fix drift. Exam tip: Amazon SageMaker Model Monitor, AWS's managed drift monitor, is no longer open to new customers; AWS's replacement guidance uses open-source SageMaker AI monitoring solutions with Amazon Quick Sight dashboards and Amazon CloudWatch.
</details>

---

### Question 25
`1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms` `High Frequency`

A company wants to assess internet quality in remote areas of the world. The company needs to collect internet speed data and store the data in Amazon RDS. The company will analyze internet speed variation throughout each day. The company wants to create an AI model to predict potential internet disruptions.Which type of data should the company collect for this task?

- [ ] A) Tabular data
- [ ] B) Text data
- [ ] C) Time series data
- [ ] D) Audio data

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms
- **Explanation:** Time series data consists of measurements (such as internet speed) collected over time, which is essential for analyzing variations throughout the day and for building predictive models of potential internet disruptions.
</details>

---

### Question 26
`1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms` `High Frequency`

A company is building a customer service chatbot. The company wants the chatbot to improve its responses by learning from past interactions and online resources. Which AI learning strategy provides this self-improvement capability?

- [ ] A) Supervised learning with a manually curated dataset of good responses and bad responses
- [ ] B) Reinforcement learning with rewards for positive customer feedback
- [ ] C) Unsupervised learning to find clusters of similar customer inquiries
- [ ] D) Supervised learning with a continuously updated FAQ database

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms
- **Explanation:** Explanation: Reinforcement learning allows a model to learn and improve over time based on feedback from its environment. In this case, the chatbot can improve its responses by being rewarded for positive customer feedback, which aligns well with the goal of self-improvement based on past interactions and new information. Option B (Correct): "Reinforcement learning with rewards for positive customer feedback": This is the correct answer as reinforcement learning enables the chatbot to learn from feedback and adapt its behavior accordingly, providing self-improvement capabilities. Option A: "Supervised learning with a manually curated dataset" is incorrect because it does not support continuous learning from new interactions. Option C: "Unsupervised learning to find clusters of similar customer inquiries" is incorrect because unsupervised learning does not provide a mechanism for improving responses based on feedback. Option D: "Supervised learning with a continuously updated FAQ database" is incorrect because it still relies on manually curated data rather than self-improvement from feedback. AWS AI Practitioner Reference: Reinforcement Learning on AWS: AWS provides reinforcement learning frameworks that can be used to train models to improve their performance based on feedback.
</details>

---

### Question 27
`1.3 AI/ML Development Lifecycle, MLOps & ML Metrics` `High Frequency`

A company is training ML models on datasets. The datasets contain some classes that have more examples than other classes. The company wants to measure how well the model balances detecting and labeling the classes. Which metric should the company use?

- [ ] A) Accuracy
- [ ] B) Recall
- [ ] C) Precision
- [ ] D) F1 score

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `D`
- **Topic:** 1.3 AI/ML Development Lifecycle, MLOps & ML Metrics
- **Explanation:** The F1 score is the harmonic mean of precision and recall, making it the most appropriate metric for imbalanced datasets because it penalises models that perform well on one measure but poorly on the other, ensuring the model genuinely balances both detecting all instances of a class and labeling them correctly across all classes. Accuracy measures the overall percentage of correct predictions but is misleading on imbalanced datasets because a model that always predicts the majority class can achieve high accuracy while completely failing to detect minority classes. Recall measures how well the model detects all actual instances of each class, capturing the ability to find true positives, but it ignores the rate of false positives and so does not reflect how well the model balances detection and correct labeling simultaneously. Precision measures how often a positive prediction is actually correct but ignores false negatives, meaning a model that makes very few predictions can achieve high precision while missing most of the actual instances in underrepresented classes.
</details>

---

### Question 28
`1.2 Practical AI Use Cases & AWS Managed AI Services` `High Frequency`

A company needs to collect a large dataset to train an AI assistant in a specific content area. Which dataset will meet this requirement?

- [ ] A) Diverse conversations that use relevant terminology
- [ ] B) Time series data of general purpose historical sales
- [ ] C) Sentiment analysis of news articles
- [ ] D) Unique product IDs and corresponding user IDs

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 1.2 Practical AI Use Cases & AWS Managed AI Services
- **Explanation:** Diverse conversations that use relevant terminology provide the contextual, domain-specific language an AI assistant needs to learn how to understand and respond accurately within the targeted content area, making this the appropriate training dataset. Time series data of general purpose historical sales is structured numerical data suited to forecasting trends over time, not to training a conversational assistant in a specialized subject. Sentiment analysis of news articles produces classifications of positive or negative tone rather than the conversational examples needed to teach an assistant how to interact. Unique product IDs and corresponding user IDs are identifiers used for tasks such as recommendation systems, and contain no linguistic or contextual content from which an assistant could learn to converse.
</details>

---

### Question 29
`1.2 Practical AI Use Cases & AWS Managed AI Services` `High Frequency`

A customer service team is developing an application to analyze customer feedback and automatically classify the feedback into different categories. The categories include product quality, customer service, and delivery experience. Which AI concept does this scenario present?

- [ ] A) Computer vision
- [ ] B) Natural language processing (NLP)
- [ ] C) Recommendation systems
- [ ] D) Fraud detection

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 1.2 Practical AI Use Cases & AWS Managed AI Services
- **Explanation:** Explanation: The scenario involves analyzing customer feedback and automatically classifying it into categories such as product quality, customer service, and delivery experience. This task requires processing and understanding textual data, which is a core application of natural language processing (NLP). NLP encompasses techniques for analyzing, interpreting, and generating human language, including tasks like text classification, sentiment analysis, and topic modeling, all of which are relevant to this use case. Exact Extract from AWS AI Documents: From the AWS AI Practitioner Learning Path: "Natural Language Processing (NLP) enables machines to understand and process human language. Common NLP tasks include text classification, sentiment analysis, named entity recognition, and topic modeling. Services like Amazon Comprehend can be used to classify text into predefined categories based on content." (Source: AWS AI Practitioner Learning Path, Module on AI and ML Concepts) Detailed Option A: Computer visionComputer vision involves processing and analyzing visual data, such as images or videos. Since the scenario deals with textual customer feedback, computer vision is not applicable. Option B: Natural language processing (NLP)This is the correct answer. The task of classifying customer feedback into categories requires understanding and processing text, which is an NLP task. AWS services like Amazon Comprehend are specifically designed for such text classification tasks. Option C: Recommendation systemsRecommendation systems suggest items or content based on user preferences or behavior. The scenario does not involve recommending products or services but rather classifying feedback, so this option is incorrect. Option D: Fraud detectionFraud detection involves identifying anomalous or fraudulent activities, typically in financial or transactional data. The scenario focuses on text classification, not anomaly detection, making this option irrelevant. Reference: AWS AI Practitioner Learning Path: Module on AI and ML Concepts Amazon Comprehend Developer Guide: Text Classification ( AWS Documentation: Introduction to NLP (
</details>

---

### Question 30
`1.2 Practical AI Use Cases & AWS Managed AI Services` `High Frequency`

A digital devices company wants to predict customer demand for memory hardware. The company does not have coding experience or knowledge of ML algorithms and needs to develop a data-driven predictive model. The company needs to perform analysis on internal data and external data. Which solution will meet these requirements?

- [ ] A) Store the data in Amazon S3. Create ML models and demand forecast predictions by using Amazon SageMaker built-in algorithms that use the data from Amazon S3.
- [ ] B) Import the data into Amazon SageMaker Data Wrangler. Create ML models and demand forecast predictions by using SageMaker built-in algorithms.
- [ ] C) Import the data into Amazon SageMaker Data Wrangler. Build ML models and demand forecast predictions by using an Amazon Personalize Trending-Now recipe.
- [ ] D) Import the data into Amazon SageMaker Canvas. Build ML models and demand forecast predictions by selecting the values in the data from SageMaker Canvas.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `D`
- **Topic:** 1.2 Practical AI Use Cases & AWS Managed AI Services
- **Explanation:** Explanation: Amazon SageMaker Canvas is a visual, no-code machine learning interface that allows users to build machine learning models without having any coding experience or knowledge of machine learning algorithms. It enables users to analyze internal and external data, and make predictions using a guided interface. Option D (Correct): "Import the data into Amazon SageMaker Canvas. Build ML models and demand forecast predictions by selecting the values in the data from SageMaker Canvas": This is the correct answer because SageMaker Canvas is designed for users without coding experience, providing a visual interface to build predictive models with ease. Option A: "Store the data in Amazon S3 and use SageMaker built-in algorithms" is incorrect because it requires coding knowledge to interact with SageMaker's built-in algorithms. Option B: "Import the data into Amazon SageMaker Data Wrangler" is incorrect. Data Wrangler is primarily for data preparation and not directly focused on creating ML models without coding. Option C: "Use Amazon Personalize Trending-Now recipe" is incorrect as Amazon Personalize is for building recommendation systems, not for general demand forecasting. AWS AI Practitioner Reference: Amazon SageMaker Canvas Overview: AWS documentation emphasizes Canvas as a no-code solution for building machine learning models, suitable for business analysts and users with no coding experience.
</details>

---

### Question 31
`1.3 AI/ML Development Lifecycle, MLOps & ML Metrics` `High Frequency`

A financial company is developing a fraud detection system that flags potential fraud cases in credit card transactions. Employees will evaluate the flagged fraud cases. The company wants to minimize the amount of time the employees spend reviewing flagged fraud cases that are not actually fraudulent.Which evaluation metric meets these requirements?

- [ ] A) Recall
- [ ] B) Accuracy
- [ ] C) Precision
- [ ] D) Lift chart

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 1.3 AI/ML Development Lifecycle, MLOps & ML Metrics
- **Explanation:** Precision is the metric that measures the proportion of true positives (actual frauds) among all flagged positives (flagged frauds). High precision ensures that most of the flagged cases are truly fraudulent, minimizing the number of false positives employees must review. C is correct: " Precision is the ratio of true positives to all predicted positives, and it answers: ‘Of all the cases flagged as fraud, how many were actually fraud?’ High precision means fewer non-fraudulent cases are sent for manual review. " (Reference: AWS ML Concepts – Precision and Recall, AWS Certified AI Practitioner Study Guide) A (Recall) measures how many actual frauds are caught, but does not minimize false positives. B (Accuracy) can be misleading in imbalanced datasets (like fraud detection).
</details>

---

### Question 32
`1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms` `High Frequency`

A manufacturing company uses AI to inspect products and find any damages or defects. Which type of AI application is the company using?

- [ ] A) Recommendation system
- [ ] B) Natural language processing (NLP)
- [ ] C) Computer vision
- [ ] D) Image processing

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms
- **Explanation:** Computer Vision is the field of AI that enables machines to interpret and analyze visual information from images and videos, making it the technology behind automated inspection systems that detect product damage or defects on a production line. A recommendation system analyzes user behavior and preferences to suggest relevant products or content, which is unrelated to visual defect detection. Natural Language Processing (NLP) focuses on understanding and generating human language in text or speech, not on analyzing images. Image processing refers to low-level manipulation of images such as resizing, filtering, or enhancing them; while it can be part of a vision pipeline, it does not involve the AI-driven interpretation and classification required for defect detection.
</details>

---

### Question 33
`1.2 Practical AI Use Cases & AWS Managed AI Services` `High Frequency`

An ecommerce company wants to improve search engine recommendations by customizing the results for each user of the company ' s ecommerce platform. Which AWS service meets these requirements?

- [ ] A) Amazon Personalize
- [ ] B) Amazon Kendra
- [ ] C) Amazon Rekognition
- [ ] D) Amazon Transcribe

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 1.2 Practical AI Use Cases & AWS Managed AI Services
- **Explanation:** The ecommerce company wants to improve search engine recommendations by customizing results for each user. Amazon Personalize is a machine learning service that enables personalized recommendations, tailoring search results or product suggestions based on individual user behavior and preferences, making it the best fit for this requirement. Exact Extract from AWS AI Documents: From the Amazon Personalize Developer Guide: " Amazon Personalize enables developers to build applications with personalized recommendations, such as customized search results or product suggestions, by analyzing user behavior and preferences to deliver tailored experiences. " (Source: Amazon Personalize Developer Guide, Introduction to Amazon Personalize) Detailed Explanation: Option A: Amazon PersonalizeThis is the correct answer. Amazon Personalize specializes in creating personalized recommendations, ideal for customizing search results for each user on an ecommerce platform. Option B: Amazon KendraAmazon Kendra is an intelligent search service for enterprise data, focusing on retrieving relevant documents or answers, not on personalizing search results for individual users. Option C: Amazon RekognitionAmazon Rekognition is for image and video analysis, such as object detection or facial recognition, and is unrelated to search engine recommendations. Option D: Amazon TranscribeAmazon Transcribe converts speech to text, which is not relevant for improving search engine recommendations. [References:, Amazon Personalize Developer Guide: Introduction to Amazon Personalize ( AWS AI Practitioner Learning Path: Module on Recommendation Systems, AWS Documentation: Personalization with Amazon Personalize ( , , , , , , ]
</details>

---

### Question 34
`1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms` `High Frequency`

A company needs to train an ML model to classify images of different types of animals. The company has a large dataset of labeled images and will not label more data. Which type of learning should the company use to train the model?

- [ ] A) Supervised learning
- [ ] B) Unsupervised learning
- [ ] C) Reinforcement learning
- [ ] D) Active learning

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms
- **Explanation:** In supervised learning, the model is trained using a labeled dataset, where each image (input) has a corresponding label (the type of animal, in this case). Since the company already has a large dataset of labeled images, supervised learning is the most appropriate approach. The model learns to classify the images based on the features and labels in the training data.
</details>

---

### Question 35
`1.3 AI/ML Development Lifecycle, MLOps & ML Metrics` `High Frequency`

A company is developing an ML model to predict customer churn. Which evaluation metric will assess the model's performance on a binary classification task such as predicting chum?

- [ ] A) F1 score
- [ ] B) Mean squared error (MSE)
- [ ] C) R-squared
- [ ] D) Time used to train the model

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 1.3 AI/ML Development Lifecycle, MLOps & ML Metrics
- **Explanation:** For binary classification tasks like churn prediction, the F1 score balances precision and recall into a single metric, making it ideal for evaluating how well the model identifies churners without over- or under-predicting.
</details>

---

### Question 36
`1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms` `High Frequency`

Which option is an example of unsupervised learning?

- [ ] A) Clustering data points into groups based on their similarity
- [ ] B) Training a model to recognize images of animals
- [ ] C) Predicting the price of a house based on the house's features
- [ ] D) Generating human-like text based on a given prompt

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms
- **Explanation:** Grouping customers based on purchase history is an example of unsupervised learning, where the model discovers patterns or clusters in the data without using labeled outputs.
</details>

---

### Question 37
`1.2 Practical AI Use Cases & AWS Managed AI Services` `High Frequency`

10. A company wants to classify human genes into 20 categories based on gene characteristics. The company needs an ML algorithm to document how the inner mechanism of the model affects the output. Which ML algorithm meets these requirements?

- [ ] A) {"correct": true, "label": "A", "text": "Decision trees"}
- [ ] B) {"correct": false, "label": "B", "text": "Linear regression"}
- [ ] C) {"correct": false, "label": "C", "text": "Logistic regression"}
- [ ] D) {"correct": false, "label": "D", "text": "Neural networks"}

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 1.2 Practical AI Use Cases & AWS Managed AI Services
- **Explanation:** Explanation: Decision trees are an interpretable machine learning algorithm that clearly documents the decision-making process by showing how each input feature affects the output. This transparency is particularly useful when explaining how the model arrives at a certain decision, making it suitable for classifying genes into categories. Option A (Correct): "Decision trees": This is the correct answer because decision trees provide a clear and interpretable representation of how input features influence the model's output, making it ideal for understanding the inner mechanisms affecting predictions. Option B: "Linear regression" is incorrect because it is used for regression tasks, not classification. Option C: "Logistic regression" is incorrect as it does not provide the same level of interpretability in documenting decision-making processes. Option D: "Neural networks" is incorrect because they are often considered "black boxes" and do not easily explain how they arrive at their outputs. AWS AI Practitioner Reference: Interpretable Machine Learning Models on AWS: AWS supports using interpretable models, such as decision trees, for tasks that require clear documentation of how input data affects output decisions.
</details>

---

### Question 38
`1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms` `High Frequency`

A company has a database of petabytes of unstructured data from internal sources. The company wants to transform this data into a structured format so that its data scientists can perform machine learning (ML) tasks.Which service will meet these requirements?

- [ ] A) Amazon Lex
- [ ] B) Amazon Rekognition
- [ ] C) Amazon Kinesis Data Streams
- [ ] D) AWS Glue

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `D`
- **Topic:** 1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms
- **Explanation:** Explanation: AWS Glue is the correct service for transforming petabytes of unstructured data into a structured format suitable for machine learning tasks. AWS Glue: A fully managed extract, transform, and load (ETL) service that makes it easy to prepare and transform unstructured data into a structured format. Provides a range of tools for cleaning, enriching, and cataloging data, making it ready for data scientists to use in ML models. Why Option D is Correct: Data Transformation: AWS Glue can handle large volumes of data and transform unstructured data into structured formats efficiently. Integrated ML Support: Glue integrates with other AWS services to support ML workflows. Why Other Options are Incorrect: A. Amazon Lex: Used for building chatbots, not for data transformation. B. Amazon Rekognition: Used for image and video analysis, not for data transformation. C. Amazon Kinesis Data Streams: Handles real-time data streaming, not suitable for batch transformation of large volumes of unstructured data.
</details>

---

### Question 39
`1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms` `High Frequency`

A company is developing a new model to predict the prices of specific items. The model performed well on the training dataset. When the company deployed the model to production, the model's performance decreased significantly. What should the company do to mitigate this problem?

- [ ] A) Reduce the volume of data that is used in training.
- [ ] B) Add hyperparameters to the model.
- [ ] C) Increase the volume of data that is used in training.
- [ ] D) Increase the model training time.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms
- **Explanation:** Explanation: When a model performs well on the training data but poorly in production, it is often due to overfitting. Overfitting occurs when a model learns patterns and noise specific to the training data, which does not generalize well to new, unseen data in production. Increasing the volume of data used in training can help mitigate this problem by providing a more diverse and representative dataset, which helps the model generalize better. Option C (Correct): "Increase the volume of data that is used in training": Increasing the data volume can help the model learn more generalized patterns rather than specific features of the training dataset, reducing overfitting and improving performance in production. Option A: "Reduce the volume of data that is used in training" is incorrect, as reducing data volume would likely worsen the overfitting problem. Option B: "Add hyperparameters to the model" is incorrect because adding hyperparameters alone does not address the issue of data diversity or model generalization. Option D: "Increase the model training time" is incorrect because simply increasing training time does not prevent overfitting; the model needs more diverse data. AWS AI Practitioner Reference: Best Practices for Model Training on AWS: AWS recommends using a larger and more diverse training dataset to improve a model's generalization capability and reduce the risk of overfitting.
</details>

---

### Question 40
`1.2 Practical AI Use Cases & AWS Managed AI Services` `High Frequency`

A manufacturing company wants to create product descriptions in multiple languages.Which AWS service will automate this task?

- [ ] A) Amazon Translate
- [ ] B) Amazon Transcribe
- [ ] C) Amazon Kendra
- [ ] D) Amazon Polly

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 1.2 Practical AI Use Cases & AWS Managed AI Services
- **Explanation:** The manufacturing company needs to create product descriptions in multiple languages, which requires automated language translation. Amazon Translate is a fully managed service that uses machine learning to provide high-quality translation between languages, making it the ideal solution for this task.Exact Extract from AWS AI Documents:From the Amazon Translate Developer Guide:" Amazon Translate is a neural machine translation service that delivers fast, high-quality, and affordable language translation. It can be used to automatically translate text, such as product descriptions, into multiple languages to reach a global audience. "(Source: Amazon Translate Developer Guide, Introduction to Amazon Translate)Detailed Explanation:Option A: Amazon TranslateThis is the correct answer. Amazon Translate automates the translation of text into multiple languages, directly addressing the company’s need to create product descriptions in different languages.Option B: Amazon TranscribeAmazon Transcribe converts speech to text, which is unrelated to translating text into multiple languages. This option is incorrect.Option C: Amazon KendraAmazon Kendra is an intelligent search service that uses machine learning to provide answers from documents, not for translating text. This option is irrelevant.Option D: Amazon PollyAmazon Polly is a text-to-speech service that generates spoken audio from text, not for translating text into other languages. This option does not meet the requirements.
</details>

---

### Question 41
`1.2 Practical AI Use Cases & AWS Managed AI Services` `High Frequency`

Which AWS services can be used for document analysis and information extraction?

- [ ] A) Amazon Textract
- [ ] B) Amazon Comprehend
- [ ] C) Amazon Polly
- [ ] D) Amazon Translate
- [ ] E) Amazon Transcribe

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A, B`
- **Topic:** 1.2 Practical AI Use Cases & AWS Managed AI Services
- **Explanation:** Amazon Textract extracts text and structured data such as forms and tables directly from documents and images using optical character recognition, making it the primary service for the document analysis layer. Amazon Comprehend then applies natural language processing to extracted text to identify entities, key phrases, sentiment, and other insights, enabling information extraction from the content of documents. Amazon Polly converts text to synthesised speech, Amazon Translate performs language translation between languages, and Amazon Transcribe converts spoken audio into text transcripts. None of these services are designed for document analysis or information extraction.
</details>

---

### Question 42
`1.3 AI/ML Development Lifecycle, MLOps & ML Metrics` `High Frequency`

What does AUC stand for in the context of model performance metrics?

- [ ] A) Average User Cost
- [ ] B) Area Under the Curve
- [ ] C) Automated Universal Calculation
- [ ] D) Augmented Use Case

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 1.3 AI/ML Development Lifecycle, MLOps & ML Metrics
- **Explanation:** AUC stands for Area Under the Curve (specifically, the ROC curve). The study guide mentions AUC as one of the model performance metrics. AUC (Area Under the Curve) is a performance metric that measures the area under the ROC (Receiver Operating Characteristic) curve. It indicates how well a model can distinguish between classes, with values ranging from 0 to 1, where: - 1.0 represents perfect classification - 0.5 represents random chance - < 0.5 represents worse than random basically you are maximizing the area under the curve. if its a flat line at 0.5, you are doing no better than random guessing.
</details>

---

### Question 43
`1.3 AI/ML Development Lifecycle, MLOps & ML Metrics` `High Frequency`

Which strategy evaluates the accuracy of a foundation model (FM) that is used in image classification tasks?

- [ ] A) Calculate the total cost of resources used by the model.
- [ ] B) Measure the model's accuracy against a predefined benchmark dataset.
- [ ] C) Count the number of layers in the neural network.
- [ ] D) Assess the color accuracy of images processed by the model.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 1.3 AI/ML Development Lifecycle, MLOps & ML Metrics
- **Explanation:** [-] Rcosmos 1 point over 1 year ago Selected Answer: B Explicação: Em tarefas de classificação de imagens, a precisão (accuracy) é uma métrica comum que compara as previsões do modelo com os rótulos reais de um conjunto de dados de teste conhecido (conjunto de dados de referência). Por que as outras opções estão incorretas: A. Calcule o custo total dos recursos usados pelo modelo: Isso mede eficiê
</details>

---

### Question 44
`1.2 Practical AI Use Cases & AWS Managed AI Services` `High Frequency`

A medical company wants to develop an AI application that can access structured patient records, extract relevant information, and generate concise summaries. Which solution will meet these requirements?

- [ ] A) Use Amazon Comprehend Medical to extract relevant medical entities and relationships. Apply rulebased logic to structure and format summaries.
- [ ] B) Use Amazon Personalize to analyze patient engagement patterns. Integrate the output with a general
- [ ] C) Use Amazon Textract to convert scanned documents into digital text. Design a keyword extraction
- [ ] D) Implement Amazon Kendra to provide a searchable index for medical records. Use a template-based

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 1.2 Practical AI Use Cases & AWS Managed AI Services
- **Explanation:** Amazon Comprehend Medical is specifically designed to extract structured medical information (such as medication, condition, test results) from unstructured text. By applying rule-based logic afterward, relevant data can be formatted into concise summaries, meeting both the extraction and summarization needs.
</details>

---

### Question 45
`1.3 AI/ML Development Lifecycle, MLOps & ML Metrics` `High Frequency`

A company that uses multiple ML models wants to identify changes in original model quality so that the company can resolve any issues. Which AWS service or feature meets these requirements?

- [ ] A) Amazon SageMaker JumpStart
- [ ] B) Amazon SageMaker HyperPod
- [ ] C) Amazon SageMaker Data Wrangler
- [ ] D) Amazon SageMaker Model Monitor

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `D`
- **Topic:** 1.3 AI/ML Development Lifecycle, MLOps & ML Metrics
- **Explanation:** SageMaker Model Monitor continuously measures data and prediction quality in production, detects deviations from your model’s baseline (such as data drift or accuracy degradation), and alerts you so you can investigate and resolve issues promptly.
</details>

---

### Question 46
`1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms` `High Frequency`

15. A company is building an ML model to analyze archived data. The company must perform inference on large datasets that are multiple GBs in size. The company does not need to access the model predictions immediately. Which Amazon SageMaker inference option will meet these requirements?

- [ ] A) {"correct": true, "label": "A", "text": "Batch transform"}
- [ ] B) {"correct": false, "label": "B", "text": "Real-time inference"}
- [ ] C) {"correct": false, "label": "C", "text": "Serverless inference"}
- [ ] D) {"correct": false, "label": "D", "text": "Asynchronous inference"}

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms
- **Explanation:** Explanation: Batch transform in Amazon SageMaker is designed for offline processing of large datasets. It is ideal for scenarios where immediate predictions are not required, and the inference can be done on large datasets that are multiple gigabytes in size. This method processes data in batches, making it suitable for analyzing archived data without the need for real-time access to predictions. Option A (Correct): "Batch transform": This is the correct answer because batch transform is optimized for handling large datasets and is suitable when immediate access to predictions is not required. Option B: "Real-time inference" is incorrect because it is used for low-latency, real-time prediction needs, which is not required in this case. Option C: "Serverless inference" is incorrect because it is designed for small-scale, intermittent inference requests, not for large batch processing. Option D: "Asynchronous inference" is incorrect because it is used when immediate predictions are required, but with high throughput, whereas batch transform is more suitable for very large datasets. AWS AI Practitioner Reference: Batch Transform on AWS SageMaker: AWS recommends using batch transform for large datasets when real-time processing is not needed, ensuring cost-effectiveness and scalability.
</details>

---

### Question 47
`1.2 Practical AI Use Cases & AWS Managed AI Services` `High Frequency`

A company has thousands of customer support interactions per day and wants to analyze these interactions to identify frequently asked questions and develop insights.Which AWS service can the company use to meet this requirement?

- [ ] A) Amazon Lex
- [ ] B) Amazon Comprehend
- [ ] C) Amazon Transcribe
- [ ] D) Amazon Translate

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 1.2 Practical AI Use Cases & AWS Managed AI Services
- **Explanation:** Explanation: Amazon Comprehend is the correct service to analyze customer support interactions and identify frequently asked questions and insights. Amazon Comprehend: A natural language processing (NLP) service that uses machine learning to uncover insights and relationships in text. Capable of extracting key phrases, detecting entities, analyzing sentiment, and identifying topics from text data, making it ideal for analyzing customer support interactions. Why Option B is Correct: Text Analysis Capabilities: Can process large volumes of text to identify common topics, phrases, and sentiment, providing valuable insights. Suitable for Customer Support Analysis: Specifically designed to understand the content and meaning of text, which is key for identifying frequently asked questions. Why Other Options are Incorrect: A. Amazon Lex: Used for building conversational interfaces, not for text analysis. C. Amazon Transcribe: Converts speech to text but does not perform text analysis. D. Amazon Translate: Used for translating text between languages, not for analyzing content.
</details>

---

### Question 48
`1.3 AI/ML Development Lifecycle, MLOps & ML Metrics` `High Frequency`

A real estate company is developing an ML model to predict house prices by using sales and marketing data. The company wants to use feature engineering to build a model that makes accurate predictions.Which approach will meet these requirements?

- [ ] A) Understand patterns by providing data visualization.
- [ ] B) Tune the model’s hyperparameters.
- [ ] C) Create or select relevant features for model training.
- [ ] D) Collect data from multiple sources.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 1.3 AI/ML Development Lifecycle, MLOps & ML Metrics
- **Explanation:** Comprehensive and Detailed Explanation From Exact AWS AI documents: Feature engineering focuses on: Creating new features Selecting the most relevant existing features Improving model signal and accuracy AWS ML best practices identify feature engineering as a key driver of predictive performance. Why the other options are incorrect: Visualization (A) helps understanding, not feature creation. Hyperparameter tuning (B) optimizes models, not features. Data collection (D) expands datasets but does not engineer features. AWS AI document references: Feature Engineering Best Practices Improving Model Accuracy on AWS ML Model Development Lifecycle
</details>

---

### Question 49
`1.2 Practical AI Use Cases & AWS Managed AI Services` `High Frequency`

An AI practitioner wants to predict the classification of flowers based on petal length, petal width, sepal length, and sepal width. Which algorithm meets these requirements?

- [ ] A) K-nearest neighbors (k-NN)
- [ ] B) K-mean
- [ ] C) Autoregressive Integrated Moving Average (ARIMA)
- [ ] D) Linear regression

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 1.2 Practical AI Use Cases & AWS Managed AI Services
- **Explanation:** K-nearest neighbors (k-NN) is a supervised learning algorithm used for classification tasks. It works by classifying a data point based on how its features (such as petal length, petal width, sepal length, and sepal width in this case) are similar to the data points in the training set. For this problem, where the task is to classify flowers based on their features, k-NN is an appropriate choice. k-NN is simple and effective for classification problems where the decision boundary is not necessarily linear, as it looks at the closest neighbors to make predictions.
</details>

---

### Question 50
`1.3 AI/ML Development Lifecycle, MLOps & ML Metrics` `High Frequency`

A company uses Amazon SageMaker AI to generate article summaries in multiple languages. The company needs a metric to evaluate the quality of the summary translations in multiple languages. Which evaluation metric will meet these requirements?

- [ ] A) Recall-Oriented Understudy for Gisting Evaluation (ROUGE)
- [ ] B) Bilingual evaluation understudy (BLEU)
- [ ] C) Area Under the ROC Curve (AUC)
- [ ] D) Precision

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 1.3 AI/ML Development Lifecycle, MLOps & ML Metrics
- **Explanation:** A: Incorrect. Does not fulfill the core requirement: Select an appropriate evaluation metric for multilingual machine translation quality. | B: Incorrect. Does not fulfill the core requirement: Select an appropriate evaluation metric for multilingual machine translation quality. | C: Incorrect. Does not fulfill the core requirement: Select an appropriate evaluation metric for multilingual machine translation quality. | D: Incorrect. Does not fulfill the core requirement: Select an appropriate evaluation metric for multilingual machine translation quality.
</details>

---

### Question 51
`1.3 AI/ML Development Lifecycle, MLOps & ML Metrics` `High Frequency`

What does an F1 score measure in the context of foundation model (FM) performance?

- [ ] A) Model precision and recall
- [ ] B) Model speed in generating responses
- [ ] C) Financial cost of operating the model
- [ ] D) Energy efficiency of the model’s computations

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 1.3 AI/ML Development Lifecycle, MLOps & ML Metrics
- **Explanation:** The F1 score is a metric used to evaluate the performance of a classification model by considering both precision (the proportion of correctly predicted positive cases out of all predicted positives) and recall (the proportion of correctly predicted positive cases out of all actual positives). It is the harmonic mean of precision and recall, ensuring a balance between them, especially when dealing with imbalanced datasets.
</details>

---

### Question 52
`1.2 Practical AI Use Cases & AWS Managed AI Services` `High Frequency`

A documentary filmmaker wants to reach more viewers. The filmmaker wants to automatically add subtitles and voice-overs in multiple languages to their films. Which combination of steps will meet these requirements? (Choose two.)

- [ ] A) Use Amazon Transcribe and Amazon Translate to generate subtitles in other languages.
- [ ] B) Use Amazon Textract and Amazon Translate to generate subtitles in other languages.
- [ ] C) Use Amazon Polly to generate voice-overs in other languages.
- [ ] D) Use Amazon Translate to generate voice-overs in other languages.
- [ ] E) Use Amazon Textract to generate voice-overs in other languages.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 1.2 Practical AI Use Cases & AWS Managed AI Services
- **Explanation:** Use Amazon Transcribe and Amazon Translate to generate subtitles in other languages: Amazon Transcribe converts spoken dialogue to text (subtitles), and Amazon Translate can then translate these subtitles into multiple languages. Use Amazon Polly to generate voice-overs in other languages: Amazon Polly converts translated text into lifelike speech, enabling the creation of multilingual voice-overs.
</details>

---

### Question 53
`1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms` `High Frequency`

A company has terabytes of data in a database that the company can use for business analysis. The company wants to build an AI-based application that can build a SQL query from input text that employees provide. The employees have minimal experience with technology. Which solution meets these requirements?

- [ ] A) Generative pre-trained transformers (GPT)
- [ ] B) Residual neural network
- [ ] C) Support vector machine
- [ ] D) WaveNet

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms
- **Explanation:** GPT models are well-suited for converting natural language input into structured queries like SQL, making them ideal for building an AI-based application that translates employee-provided text into SQL queries. The other options are not designed for natural language understanding and query generation tasks.
</details>

---

### Question 54
`1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms` `High Frequency`

A company is developing an ML application. The application must automatically group similar customers and products based on their characteristics. Which ML strategy should the company use to meet these requirements?

- [ ] A) Unsupervised learning
- [ ] B) Supervised learning
- [ ] C) Reinforcement learning
- [ ] D) Semi-supervised learning

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms
- **Explanation:** Unsupervised learning is used to automatically group or cluster similar customers and products based on their characteristics without the need for labeled data. This strategy fits scenarios where the goal is to discover patterns or groupings in the data.
</details>

---

### Question 55
`1.2 Practical AI Use Cases & AWS Managed AI Services` `High Frequency`

An ecommerce company wants to group customers based on their purchase history and preferences to personalize the user experience of the company's application. Which ML technique should the company use?

- [ ] A) Classification
- [ ] B) Clustering
- [ ] C) Regression
- [ ] D) Content generation

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 1.2 Practical AI Use Cases & AWS Managed AI Services
- **Explanation:** Clustering is an unsupervised learning technique that automatically groups data points - in this case, customers with similar purchase histories and preferences - into segments without needing predefined labels, enabling personalized experiences.
</details>

---

### Question 56
`1.2 Practical AI Use Cases & AWS Managed AI Services` `High Frequency`

A company wants to use an ML model to analyze customer reviews on social media. The model must determine if each review has a neutral, positive, or negative sentiment.

- [ ] A) Open-ended generation
- [ ] B) Text summarization
- [ ] C) Machine translation
- [ ] D) Classification

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `D`
- **Topic:** 1.2 Practical AI Use Cases & AWS Managed AI Services
- **Explanation:** Classification is the evaluation strategy that assigns input data (such as customer reviews) to predefined categories - in this case, neutral, positive, or negative sentiment. This approach is standard for sentiment analysis tasks.
</details>

---

### Question 57
`1.2 Practical AI Use Cases & AWS Managed AI Services` `High Frequency`

What is the purpose of vector embeddings in a large language model (LLM)?

- [ ] A) Splitting text into manageable pieces of data
- [ ] B) Grouping a set of characters to be treated as a single unit
- [ ] C) Providing the ability to mathematically compare texts
- [ ] D) Providing the count of every word in the input

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 1.2 Practical AI Use Cases & AWS Managed AI Services
- **Explanation:** Embeddings convert text into high-dimensional vectors that capture semantic relationships, allowing you to compute distances or similarities between pieces of text for tasks like retrieval or clustering.
</details>

---

### Question 58
`1.2 Practical AI Use Cases & AWS Managed AI Services` `High Frequency`

A financial company wants to flag all credit card activity as possibly fraudulent or non-fraudulent based on transaction data. Which type of ML model meets these requirements?

- [ ] A) Regression
- [ ] B) Diffusion
- [ ] C) Binary classification
- [ ] D) Multi-class classification

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 1.2 Practical AI Use Cases & AWS Managed AI Services
- **Explanation:** Binary classification models are designed to distinguish between two classes - fraudulent versus nonfraudulent transactions - making them the appropriate choice for this use case.
</details>

---

### Question 59
`1.2 Practical AI Use Cases & AWS Managed AI Services` `High Frequency`

An animation company wants to provide subtitles for its content. Which AWS service meets this requirement?

- [ ] A) Amazon Comprehend
- [ ] B) Amazon Polly
- [ ] C) Amazon Transcribe
- [ ] D) Amazon Translate

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 1.2 Practical AI Use Cases & AWS Managed AI Services
- **Explanation:** Amazon Transcribe converts spoken audio into accurate, time-stamped text transcripts, making it the ideal service for generating subtitles from your animation audio tracks.
</details>

---

### Question 60
`1.2 Practical AI Use Cases & AWS Managed AI Services` `High Frequency`

A news agency publishes articles in English. The agency wants to make articles available in other languages. Which solution meets these requirements?

- [ ] A) Add Amazon Transcribe to the company’s website.
- [ ] B) Use the Amazon Translate real-time translation feature.
- [ ] C) Add Amazon Personalize to the company’s website.
- [ ] D) Use the Amazon Textract real-time document processing feature.

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 1.2 Practical AI Use Cases & AWS Managed AI Services
- **Explanation:** Amazon Translate provides real-time translation of text, making it suitable for automatically translating articles from English into other languages for publication.
</details>

---

### Question 61
`1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms`

18. A company uses Amazon SageMaker for its ML pipeline in a production environment. The company has large input data sizes up to 1 GB and processing times up to 1 hour. The company needs near real-time latency. Which SageMaker inference option meets these requirements?

- [ ] A) {"correct": true, "label": "A", "text": "Real-time inference"}
- [ ] B) {"correct": false, "label": "B", "text": "Serverless inference"}
- [ ] C) {"correct": false, "label": "C", "text": "Asynchronous inference"}
- [ ] D) {"correct": false, "label": "D", "text": "Batch transform"}

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms
- **Explanation:** Explanation: Real-time inference is designed to provide immediate, low-latency predictions, which is necessary when the company requires near real-time latency for its ML models. This option is optimal when there is a need for fast responses, even with large input data sizes and substantial processing times. Option A (Correct): "Real-time inference": This is the correct answer because it supports low-latency requirements, which are essential for real-time applications where quick response times are needed. Option B: "Serverless inference" is incorrect because it is more suited for intermittent, small-scale inference workloads, not for continuous, large-scale, low-latency needs. Option C: "Asynchronous inference" is incorrect because it is used for workloads that do not require immediate responses. Option D: "Batch transform" is incorrect as it is intended for offline, large-batch processing where immediate response is not necessary. AWS AI Practitioner Reference: Amazon SageMaker Inference Options: AWS documentation describes real-time inference as the best solution for applications that require immediate prediction results with low latency.
</details>

---

### Question 62
`1.2 Practical AI Use Cases & AWS Managed AI Services`

A hotel chain wants to read sentiment from written guest reviews. Which two AWS services can meet this requirement?

- [ ] A) Amazon Comprehend
- [ ] B) Amazon Polly
- [ ] C) Amazon Bedrock
- [ ] D) Amazon Lex
- [ ] E) Amazon Rekognition

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A, C`
- **Topic:** 1.2 Practical AI Use Cases & AWS Managed AI Services
- **Explanation:** Amazon Comprehend is a Natural Language Processing (NLP) service with built-in sentiment analysis that can determine whether text is positive, negative, neutral, or mixed, making it well suited to analyze written reviews. Amazon Bedrock provides access to foundation models that can also classify the sentiment of text through prompting. Amazon Polly is a text-to-speech service that converts written text into lifelike spoken audio, which is the opposite of analyzing text content. Amazon Lex is a service for building conversational chatbots and voice interfaces, not for analyzing the sentiment of existing text. Amazon Rekognition is a Computer Vision service that analyzes images and video for objects, faces, and scenes, and cannot process written text for sentiment.
</details>

---

### Question 63
`1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms`

A metal manufacturing company wants to capture images of finished products on its production line. The company wants to automatically detect subtle surface defects such as scratches, dents, and texture inconsistencies.Which approach will meet these requirements?

- [ ] A) Natural language processing (NLP)
- [ ] B) Computer vision
- [ ] C) Rule-based AI
- [ ] D) Time-series forecasting models

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms
- **Explanation:** Computer vision is a field of artificial intelligence that enables machines to analyze and interpret visual information from images and videos. In manufacturing, computer vision models can inspect product images to identify abnormalities, including scratches, dents, irregular surfaces, and other quality defects. Deep learning approaches, including convolutional neural networks, can learn visual characteristics associated with acceptable and defective products. AWS describes industrial computer vision architectures that use image analysis to automate manufacturing quality inspection and defect detection. Natural language processing analyzes human language rather than visual surfaces. Rule-based AI relies on explicitly defined conditions and can struggle with complex visual variations. Time-series forecasting models analyze sequential observations to predict future values. Therefore, computer vision is the most appropriate approach for detecting subtle surface defects from manufacturing images.
</details>

---

### Question 64
`1.2 Practical AI Use Cases & AWS Managed AI Services`

A music streaming app wants to suggest songs to each listener based on their listening history. Which AWS service meets this requirement?

- [ ] A) Amazon Personalize
- [ ] B) Amazon Transcribe
- [ ] C) Amazon Polly
- [ ] D) Amazon Comprehend

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 1.2 Practical AI Use Cases & AWS Managed AI Services
- **Explanation:** Amazon Personalize is a fully managed ML service that delivers real-time personalized recommendations by analyzing each user's history, interactions, and behavior, making it purpose-built for use cases such as suggesting songs on a music streaming app. Amazon Transcribe is an automatic speech recognition service that converts audio and speech into text transcripts and plays no role in analyzing listening history or producing recommendations. Amazon Polly is a text-to-speech service that synthesises written text into lifelike speech and cannot generate recommendations. Amazon Comprehend is a Natural Language Processing (NLP) service that extracts insights such as sentiment, entities, and key phrases from text and is not designed to produce personalized recommendations.
</details>

---

### Question 65
`1.2 Practical AI Use Cases & AWS Managed AI Services`

A restaurant chain wants to build an ML model to cut daily food waste and increase revenue, and it needs the model's accuracy to keep improving over time. Which solution meets these requirements?

- [ ] A) Use Amazon Personalize and refine it with historical data only
- [ ] B) Use Amazon Rekognition to improve the model
- [ ] C) Use Amazon SageMaker AI and retrain it on newer data
- [ ] D) Use Amazon CloudWatch to examine customer orders

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 1.2 Practical AI Use Cases & AWS Managed AI Services
- **Explanation:** Amazon SageMaker AI is a fully managed ML platform that supports the complete model development lifecycle, including building, training, and deploying models. Retraining on newer data lets the model continuously learn from recent patterns in food demand and waste, directly improving accuracy over time as conditions change. Amazon Personalize delivers personalized product and content recommendations and is not a general-purpose platform for training custom regression or forecasting models; relying on historical data only would also stop the model adapting to recent changes. Amazon CloudWatch is a monitoring and observability service for metrics, logs, and alarms on AWS resources, so it cannot examine customer orders or train ML models. Amazon Rekognition is a Computer Vision service for image and video analysis such as object detection and facial recognition, which does not apply to a demand-planning model for reducing food waste.
</details>

---

### Question 66
`1.2 Practical AI Use Cases & AWS Managed AI Services`

A retail company built a model to forecast product prices. It scored very well on the training dataset, but once it was released to production its accuracy dropped sharply. What should the company do to address this problem?

- [ ] A) Train the model for a longer period of time
- [ ] B) Increase the amount of data used for training
- [ ] C) Reduce the amount of data used for training
- [ ] D) Add more hyperparameters to the model

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 1.2 Practical AI Use Cases & AWS Managed AI Services
- **Explanation:** Strong results on the training set paired with a sharp drop in production is the classic signature of overfitting, where the model has memorised the training examples instead of learning general patterns. Training on a larger and more varied dataset helps the model generalise to unseen data and closes the gap between training and production performance. Reducing the training data leaves the model even less to learn from and usually makes overfitting and poor generalisation worse. Adding more hyperparameters increases model complexity, which tends to deepen overfitting rather than relieve it. Training for longer simply fits the existing training data more tightly and does nothing to improve performance on new data, so it does not solve the generalisation problem.
</details>

---

### Question 67
`1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms`

A startup is building an educational quiz app that asks players questions such as: "A bag holds six red, four green, and three yellow marbles. What is the probability of drawing a green marble?" Which approach satisfies this requirement with the LEAST operational overhead?

- [ ] A) Train a supervised learning regression model to predict the probability
- [ ] B) Build an unsupervised learning model to estimate the probability density
- [ ] C) Apply reinforcement learning to train a model that returns the probability
- [ ] D) Write simple code that calculates the probability using basic arithmetic rules

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `D`
- **Topic:** 1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms
- **Explanation:** The probability here is a deterministic calculation of favorable outcomes divided by total outcomes, so a few lines of code applying basic arithmetic produce an exact answer with no data to gather, no model to train, and no endpoint to host, giving the least operational overhead. The three machine learning options all stand up an unnecessary pipeline of data collection, training, tuning, and hosting for a problem that already has a known closed-form answer. Beyond that shared waste, supervised regression would only approximate a value that can be computed exactly; unsupervised learning is meant to uncover structure in unlabeled data, which is irrelevant when the formula is known; and reinforcement learning is designed for sequential decision-making guided by rewards in an environment, not for answering a static arithmetic question.
</details>

---

### Question 68
`1.3 AI/ML Development Lifecycle, MLOps & ML Metrics`

A team is establishing a secure data governance lifecycle for the dataset behind an AWS AI workload. Arrange the following stages from first to last to reflect the correct order of a data governance lifecycle.

- [ ] A) Restrict who can use the data by attaching least-privilege IAM policies to the roles and users that need it
- [ ] B) Encrypt the dataset at rest and enforce encryption in transit before it is used for training or inference
- [ ] C) Discover and classify the data to identify which records contain sensitive or regulated information
- [ ] D) Continuously monitor and log access to the data so unusual or unauthorized activity can be detected
- [ ] E) Audit the collected logs and controls against compliance requirements and produce evidence for reviewers

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C, B, A, D, E`
- **Topic:** 1.3 AI/ML Development Lifecycle, MLOps & ML Metrics
- **Explanation:** You first discover and classify the data so you know what is sensitive and how it must be protected, then encrypt it at rest and in transit to safeguard the data itself, then restrict access with least-privilege IAM so only the right identities can use it, then continuously monitor and log that access to detect misuse, and finally audit those logs and controls against compliance requirements to produce evidence. Each stage depends on the prior one: classification drives the right encryption and access decisions, and access controls and logging must exist before there is anything meaningful to audit. A tempting mistake is to put least-privilege IAM access controls first, but you cannot scope access correctly until you have classified the data and protected it with encryption, and auditing must come last because it evaluates the controls and logs that the earlier stages put in place.
</details>

---

### Question 69
`1.2 Practical AI Use Cases & AWS Managed AI Services`

A team wants to use a single AWS service to build, train, deploy, and monitor machine learning models end to end. Which service is best suited for this?

- [ ] A) Amazon Comprehend
- [ ] B) Amazon SageMaker AI
- [ ] C) Amazon Polly
- [ ] D) Amazon Translate

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 1.2 Practical AI Use Cases & AWS Managed AI Services
- **Explanation:** Amazon SageMaker AI is a fully managed platform that supports the entire machine learning lifecycle, including data preparation, model training, hyperparameter tuning, deployment, and ongoing monitoring, making it the right choice for managing ML models end to end. Amazon Comprehend is a natural language processing service for extracting insights such as sentiment and entities from text, not a platform for managing the full ML lifecycle. Amazon Polly is a text-to-speech service that converts text into lifelike speech, which addresses a single AI capability rather than end-to-end model development. Amazon Translate provides language translation between languages and likewise serves one specific task rather than supporting the complete ML lifecycle.
</details>

---

### Question 70
`1.2 Practical AI Use Cases & AWS Managed AI Services`

An electronics company wants to forecast customer demand for its memory products. Its team has no coding skills and no knowledge of ML algorithms, yet needs to build a data-driven predictive model that draws on both internal and external data. Which solution meets these requirements?

- [ ] A) Import the data into Amazon SageMaker Data Wrangler and build the forecasting models using Amazon SageMaker AI built-in algorithms
- [ ] B) Import the data into Amazon SageMaker Canvas and build the forecasting models in Canvas
- [ ] C) Store the data in Amazon S3 and build the forecasting models using Amazon SageMaker AI built-in algorithms
- [ ] D) Import the data into Amazon SageMaker Data Wrangler and build the forecasting models by writing custom training code

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 1.2 Practical AI Use Cases & AWS Managed AI Services
- **Explanation:** Amazon SageMaker Canvas is a no-code service that lets business users import data and build ML models and generate predictions through a visual point-and-click interface, without writing code or understanding ML algorithms, which is exactly what a team with no coding or ML experience needs to forecast demand. The other options all require technical skills the team does not have. Using Amazon SageMaker AI built-in algorithms, whether the data is stored in Amazon S3 or prepared in Amazon SageMaker Data Wrangler, still involves coding to build and train the models, and writing custom training code clearly does too. Amazon SageMaker Data Wrangler is also focused on data preparation rather than no-code model building, so none of these meets the no-code requirement.
</details>

---

### Question 71
`1.3 AI/ML Development Lifecycle, MLOps & ML Metrics`

An online retailer has built a system that flags orders as potentially fraudulent, and a team manually reviews each flagged order. The company wants to reduce the time the team wastes reviewing flagged orders that turn out to be legitimate. Which evaluation metric should it optimize for?

- [ ] A) Recall
- [ ] B) Precision
- [ ] C) F1 score
- [ ] D) Accuracy

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 1.3 AI/ML Development Lifecycle, MLOps & ML Metrics
- **Explanation:** Precision is the proportion of flagged cases that are genuinely fraudulent, calculated as TP / (TP + FP). Optimizing for precision minimizes false positives, which are exactly the legitimate orders wrongly flagged that waste the team's review time, so it directly targets the company's goal. Recall measures how much of the actual fraud the system catches, TP / (TP + FN); maximizing it reduces missed fraud but does nothing to limit false positives and can even increase them. Accuracy is the share of all predictions that are correct, which is misleading on imbalanced fraud data where most transactions are legitimate. F1 score is the harmonic mean of precision and recall and balances both, rather than specifically reducing the false positives that drive the review burden.
</details>

---

### Question 72
`1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms`

Match each machine learning approach or technique on the left with the scenario on the right that best represents it. Pair each left item with exactly one right item.

- [ ] A) Supervised learning (classification)
- [ ] B) Unsupervised learning (clustering)
- [ ] C) Reinforcement learning
- [ ] D) Supervised learning (regression)

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `{"A": "4", "B": "1", "C": "3", "D": "2"}`
- **Topic:** 1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms
- **Explanation:** Supervised classification (A) learns from labeled examples to assign inputs to discrete categories, which fits sorting emails into spam or not spam using previously labeled emails (4). Unsupervised clustering (B) finds structure in unlabeled data, matching customer segmentation with no predefined labels (1); reinforcement learning (C) learns through rewards and penalties, matching the robot trained by trial and error (3); and supervised regression (D) predicts a continuous numeric value, matching the house sale price prediction (2). The key distinction is the type of output and the supervision signal: classification produces a category, regression produces a number, and both require labeled data, while clustering needs no labels and reinforcement learning needs no fixed dataset at all but instead a reward signal. A tempting error is to pair the house price scenario (2) with classification, but a continuous dollar amount is a numeric prediction, which makes it regression, not a discrete class.
</details>

---

### Question 73
`1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms`

What is overfitting in machine learning?

- [ ] A) When a model uses too little training data
- [ ] B) When a model performs well on training data but poorly on new data
- [ ] C) When a model takes too long to train
- [ ] D) When a model performs poorly on both training and test data

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `D`
- **Topic:** 1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms
- **Explanation:** **Correct answer: When a model performs well on training data but poorly on test data** Overfitting occurs when a machine learning model learns the training data too well, including its noise and outliers. As a result, the model performs exceptionally well on the training data it has seen before, but it fails to generalize to new, unseen data (the test data). This poor generalization is the hallmark of overfitting. The model has essentially memorized the training data instead of learning the underlying patterns. Techniques to combat overfitting include using more data, feature selection, regularization, and cross-validation. **Incorrect:** **A. When a model has too few parameters** - This describes underfitting, not overfitting. A model with too few parameters is unable to capture the underlying complexity of the data, leading to poor performance on both training and test sets. **B. When a model generalizes well to new data** - This is the opposite of overfitting. A model that generalizes well performs well on both training and test data, indicating it has learned the underlying patterns without memorizing the noise. **C. When a model underperforms on both training and test data** - This describes underfitting, not overfitting. Underfitting means the model is too simple to capture the underlying patterns in the data, resulting in poor performance on both training and test sets.
</details>

---

### Question 74
`1.3 AI/ML Development Lifecycle, MLOps & ML Metrics`

Which of the following are key stages in a machine learning (ML) pipeline?

- [ ] A) Feature Engineering
- [ ] B) Security Hardening
- [ ] C) Hyperparameter Tuning
- [ ] D) Data Collection
- [ ] E) API Rate Limiting

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A, C, D`
- **Topic:** 1.3 AI/ML Development Lifecycle, MLOps & ML Metrics
- **Explanation:** **Why these selections?** - **Feature Engineering** Feature engineering transforms raw data into meaningful inputs to improve model performance, and is a critical ML pipeline step. - **Hyperparameter Tuning** Adjusting hyperparameters like learning rate and number of layers optimizes model performance after initial training. - **Data Collection** Gathering quality and relevant data is the foundation of any ML pipeline — without it, no model can be trained effectively. ### Incorrect Options: - **Security Hardening** Security hardening (e.g., patching servers, tightening access) is crucial for IT systems but not considered a stage in building and training ML models. - **API Rate Limiting** API rate limiting controls traffic flow to a service but is unrelated to the internal steps of preparing, training, or deploying an ML model.
</details>

---

### Question 75
`1.3 AI/ML Development Lifecycle, MLOps & ML Metrics`

While evaluating a classification model in Amazon SageMaker AI, an AI practitioner needs a metric that gives the ratio of correctly classified items to the total number of items classified, whether correctly or incorrectly. Which metric meets this requirement?

- [ ] A) Recall
- [ ] B) Precision
- [ ] C) Accuracy
- [ ] D) F1 score

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 1.3 AI/ML Development Lifecycle, MLOps & ML Metrics
- **Explanation:** Accuracy is the number of correct predictions (true positives plus true negatives) divided by the total number of predictions (all true and false positives and negatives), which is exactly the ratio of correctly classified items to every item classified that the requirement describes. Precision measures the proportion of positive predictions that are actually correct (true positives over true positives plus false positives), not all classifications. Recall measures the proportion of actual positives the model correctly identifies (true positives over true positives plus false negatives). F1 score is the harmonic mean of precision and recall, balancing those two values rather than reporting overall correct classifications.
</details>

---

### Question 76
`1.2 Practical AI Use Cases & AWS Managed AI Services`

A data scientist wants to automatically find the optimal hyperparameters for a model instead of tuning them manually. Which AWS service is best suited for this task?

- [ ] A) Amazon SageMaker Autopilot
- [ ] B) Amazon Comprehend
- [ ] C) Amazon Polly
- [ ] D) Amazon Transcribe

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `A`
- **Topic:** 1.2 Practical AI Use Cases & AWS Managed AI Services
- **Explanation:** Amazon SageMaker Autopilot automatically builds, trains, and tunes machine learning models, including exploring and selecting hyperparameter configurations on the data scientist's behalf, which removes the need for manual hyperparameter experimentation. Amazon Comprehend is a natural language processing service that extracts insights such as sentiment and entities from text, and has no role in model training or hyperparameter tuning. Amazon Polly is a text-to-speech service that converts written text into lifelike speech, which is unrelated to building or tuning ML models. Amazon Transcribe is an automatic speech recognition service that converts audio into text, and likewise plays no part in hyperparameter optimization.
</details>

---

### Question 77
`1.2 Practical AI Use Cases & AWS Managed AI Services`

A company wants to build an ML model to predict customer satisfaction and needs the model's tuning to be fully automated. Which AWS service meets this requirement?

- [ ] A) Amazon Athena
- [ ] B) Amazon Personalize
- [ ] C) Amazon Comprehend
- [ ] D) Amazon SageMaker AI

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `D`
- **Topic:** 1.2 Practical AI Use Cases & AWS Managed AI Services
- **Explanation:** Amazon SageMaker AI is a fully managed ML platform whose Automatic Model Tuning (hyperparameter optimization) feature automatically searches for the best hyperparameters and tunes the model with no manual effort, which is exactly the fully automated tuning the company needs for its customer-satisfaction model. Amazon Personalize is a managed service for generating personalized recommendations, not for training and tuning a custom prediction model. Amazon Athena is an interactive query service for analyzing data in Amazon S3 with SQL and has no model-tuning capability. Amazon Comprehend is a Natural Language Processing (NLP) service for extracting insights from text and does not train or tune custom ML models.
</details>

---

### Question 78
`1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms`

A company wants to automatically analyze customer feedback written as text. Which AWS service is best suited for this Natural Language Processing (NLP) task?

- [ ] A) Amazon SageMaker AI
- [ ] B) Amazon Comprehend
- [ ] C) Amazon Polly
- [ ] D) Amazon Transcribe

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms
- **Explanation:** Amazon Comprehend is a managed Natural Language Processing service that analyzes text to extract sentiment, key phrases, entities, and language, making it the purpose-built choice for analyzing customer feedback. Amazon SageMaker AI is a platform for building, training, and deploying custom ML models, which could perform NLP but requires significant development effort rather than providing ready-made NLP capabilities. Amazon Polly is a text-to-speech service that converts written text into lifelike speech, which is the opposite of analyzing text. Amazon Transcribe is an automatic speech recognition service that converts spoken audio into text, and does not analyze the meaning or sentiment of that text.
</details>

---

### Question 79
`1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms`

A bank reviews financial transaction records and assigns each one to either a personal or a business category, recording that category on the record. Which data preparation step does this describe?

- [ ] A) Data normalisation
- [ ] B) Data encoding
- [ ] C) Data balancing
- [ ] D) Data labeling

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `D`
- **Topic:** 1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms
- **Explanation:** Data labeling is the step of attaching a meaningful category or tag to each record so it can serve as the target for Supervised Learning, which is exactly what assigning every transaction a personal or business category and storing it on the record achieves. Data encoding converts categorical values into a numeric form that algorithms can process, rather than creating the categories in the first place. Data normalisation rescales numeric features onto a common range so that no single feature dominates. Data balancing adjusts the proportion of classes in a dataset, for example through over- or under-sampling, so they are more evenly represented; none of these produces the category labels themselves.
</details>

---

### Question 80
`1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms`

A property company wants to estimate the sale price of homes from features such as floor area, location, and number of bedrooms. Which algorithm should it use to meet this requirement?

- [ ] A) K-means
- [ ] B) Logistic regression
- [ ] C) Linear regression
- [ ] D) K-nearest neighbours (k-NN)

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms
- **Explanation:** Linear regression is a supervised algorithm that models the relationship between input features and a continuous numeric target, making it the standard choice for estimating a home's sale price from attributes such as floor area, location, and number of bedrooms. K-means is an unsupervised clustering algorithm that groups similar records and does not predict a numeric value. Logistic regression predicts the probability of a categorical outcome rather than a continuous price, despite its name. K-nearest neighbours (k-NN) can perform regression, but linear regression is the canonical and most interpretable algorithm for predicting continuous values like house prices from numeric features.
</details>

---

### Question 81
`1.2 Practical AI Use Cases & AWS Managed AI Services`

An online retailer wants to divide its customers into segments based on their buying behavior and preferences so it can tailor the app experience to each segment. Which ML technique should it use?

- [ ] A) Classification
- [ ] B) Regression
- [ ] C) Clustering
- [ ] D) Content Generation

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 1.2 Practical AI Use Cases & AWS Managed AI Services
- **Explanation:** Clustering is an unsupervised technique that automatically groups customers with similar purchase histories and preferences into segments without any predefined labels, which is exactly what the retailer needs in order to personalize the experience for each segment. Classification is a supervised technique that assigns items to predefined categories, which would require the segments to be labeled in advance, but they are not. Regression is a supervised technique that predicts a continuous numeric value such as expected spend, not groups of similar customers. Content generation produces new content such as text or images and does not segment customers at all.
</details>

---

### Question 82
`1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms`

A research lab needs to sort genetic samples into 20 categories based on their characteristics. The team requires an algorithm whose internal decision logic can be clearly documented to show how it produces each output. Which algorithm fits this need?

- [ ] A) Logistic regression
- [ ] B) Decision trees
- [ ] C) Neural networks
- [ ] D) Linear regression

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms
- **Explanation:** Decision trees make their internal logic explicit through a series of readable split rules, so the team can document exactly how the model moves from input characteristics to one of the 20 output categories. This interpretability is why decision trees fit the requirement. Neural networks are highly opaque, so their internal mechanism is difficult to document. Linear regression predicts a continuous value rather than assigning discrete categories, which does not match a 20-class problem. Logistic regression is interpretable through its coefficients but is less natural for clearly documenting decision paths across many classes than a decision tree.
</details>

---

### Question 83
`1.2 Practical AI Use Cases & AWS Managed AI Services`

A software company wants to use AI to boost its developers' productivity when writing software. Which solution meets this requirement?

- [ ] A) Use a binary classification model to generate code reviews
- [ ] B) Use a clustering algorithm to group similar code snippets together
- [ ] C) Use a Natural Language Processing (NLP) tool to generate code
- [ ] D) Use a forecasting model to predict future numbers of code defects

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 1.2 Practical AI Use Cases & AWS Managed AI Services
- **Explanation:** Natural Language Processing (NLP) tools, which underpin generative AI coding assistants, can turn plain-language descriptions into working code, autocomplete snippets, and write whole blocks of code, automating repetitive work and speeding up development, so they directly increase developer productivity. A binary classification model only assigns inputs to one of two categories, so it cannot generate code or reviews. A clustering algorithm groups similar items together but produces no new code. A forecasting model predicts future numeric values, such as defect counts over time, and likewise does nothing to help developers write code faster.
</details>

---

### Question 84
`1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms`

A manufacturer wants to train an ML model that flags unusual readings in its equipment sensor data, but it has no labeled examples to learn from. Which ML method meets this requirement?

- [ ] A) Decision tree
- [ ] B) Autoencoders
- [ ] C) Linear regression
- [ ] D) Logistic regression

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms
- **Explanation:** Autoencoders are an unsupervised method that learn to reconstruct normal patterns in the data; readings that produce a large reconstruction error stand out as anomalies, so the technique can detect abnormal sensor behavior without any labeled training data. Decision tree, linear regression, and logistic regression all fail for the same reason: they are supervised methods that require labeled examples to learn from, which the company does not have. Linear regression predicts continuous values and the other two perform classification, but none can be trained for anomaly detection on unlabeled data.
</details>

---

### Question 85
`1.2 Practical AI Use Cases & AWS Managed AI Services`

A company wants to experiment with multiple foundation models before selecting one for production. Which AWS service provides access to a variety of pre-trained foundation models from different providers?

- [ ] A) Amazon Personalize
- [ ] B) Amazon SageMaker JumpStart
- [ ] C) Amazon Comprehend
- [ ] D) Amazon Transcribe

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 1.2 Practical AI Use Cases & AWS Managed AI Services
- **Explanation:** Amazon SageMaker JumpStart provides access to a variety of pre-trained foundation models from AWS and third-party providers, allowing teams to experiment with different models and deploy them with minimal setup, which directly addresses the company's need. Amazon Personalize builds recommendation models from user interaction data rather than providing access to general-purpose foundation models. Amazon Comprehend is a managed NLP service for text analysis. Amazon Transcribe converts speech to text. None of these provides a catalog of foundation models from multiple providers.
</details>

---

### Question 86
`1.3 AI/ML Development Lifecycle, MLOps & ML Metrics`

A manufacturer needs a high-accuracy labeled image dataset for a defect-detection model and wants to keep mislabeled examples to a minimum. Which approach best meets these requirements?

- [ ] A) Automated annotation with Amazon Rekognition Custom Labels
- [ ] B) Human-in-the-loop validation with Amazon SageMaker Ground Truth Plus
- [ ] C) Synthetic image generation with an Amazon Bedrock foundation model
- [ ] D) Automated active-learning labeling with Amazon SageMaker Ground Truth

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 1.3 AI/ML Development Lifecycle, MLOps & ML Metrics
- **Explanation:** Human-in-the-loop validation with Amazon SageMaker Ground Truth Plus routes labels through expert reviewers who verify and correct them, producing the highest-accuracy annotations with the fewest mistakes. Amazon Rekognition Custom Labels automates labeling but, without human review, can propagate errors; generating synthetic images with an Amazon Bedrock model creates data yet does nothing to validate the labels; SageMaker Ground Truth's automated active-learning labeling cuts effort but raises the chance of incorrect annotations, the opposite of the goal.
</details>

---

### Question 87
`1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms`

A company is creating a model to label credit card transactions. The company has a large volume of sample transaction data to train the model. Most of the transaction data is unlabeled. The data does not contain confidential information. The company needs to obtain labeled sample data to fine-tune the model.

- [ ] A) Run batch inference jobs on the unlabeled data
- [ ] B) Run an Amazon SageMaker AI training job that uses the PyTorch Distributed library to label data
- [ ] C) Use an Amazon SageMaker Ground Truth labeling job with Amazon Mechanical Turk workers
- [ ] D) Use an optical character recognition model trained on labeled samples to label unlabeled samples
- [ ] E) Run an Amazon SageMaker AI labeling job

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms
- **Explanation:** Amazon SageMaker Ground Truth lets you create data labeling jobs and can integrate with Amazon Mechanical Turk (a distributed human workforce) to label large unlabeled datasets. A (batch inference) applies models to already-trained data, not labeling. B (PyTorch Distributed) is for distributed training, not labeling. D (OCR) applies only to text extraction from images, not transactions. E is incorrect; Ground Truth is the service for labeling, not " AI labeling job. " ???? Reference: AWS Documentation – SageMaker Ground Truth
</details>

---

### Question 88
`1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms`

A team is building a Computer Vision model. Which type of data is the best fit for training it?

- [ ] A) Text data
- [ ] B) Image data
- [ ] C) Tabular data
- [ ] D) Time-series data

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms
- **Explanation:** Image data is the best fit because Computer Vision models learn from the visual features and pixel patterns in images (and video frames) to perform tasks such as object detection and image classification. Tabular data holds structured rows and columns and suits classic ML problems like regression. Time-series data captures values ordered over time, such as sensor or sales readings. Text data is the input for Natural Language Processing (NLP) tasks. None of these carry the visual information a Computer Vision model needs.
</details>

---

### Question 89
`1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms`

What is the primary difference between supervised and unsupervised learning?

- [ ] A) Supervised learning requires more computational power
- [ ] B) Supervised learning uses labeled data; unsupervised learning discovers patterns in unlabeled data
- [ ] C) Unsupervised learning always produces better results
- [ ] D) Supervised learning can only be used for classification tasks

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms
- **Explanation:** Supervised learning trains models on labeled data where the correct answers are known, making it suitable for classification and regression. Unsupervised learning finds hidden patterns in unlabeled data, such as clustering and anomaly detection. Neither approach is inherently better — the choice depends on the problem and available data. Supervised learning applies to both classification and regression. Exam tip: If the question mentions 'labeled data' or 'known outcomes,' think supervised learning.
</details>

---

### Question 90
`1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms`

A company wants a lead-scoring application that lets employees see and adjust the weight given to each input variable based on their domain expertise. Which type of ML model supports this requirement?

- [ ] A) K-nearest neighbors (k-NN) model
- [ ] B) Logistic regression model
- [ ] C) Deep learning model built on principal components
- [ ] D) Neural network

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms
- **Explanation:** A logistic regression model assigns an explicit weight (coefficient) to each input variable, so employees can see how each feature contributes and adjust those weights using their domain expertise. This interpretability matches the requirement. K-nearest neighbors makes predictions from neighboring data points and has no per-feature weights to adjust. A neural network and a deep learning model built on principal components are opaque and do not expose simple, adjustable feature weights.
</details>

---

### Question 91
`1.2 Practical AI Use Cases & AWS Managed AI Services`

Which statement best describes Generative AI?

- [ ] A) AI that only classifies data into predefined categories
- [ ] B) AI that creates new content such as text, images, or audio based on learned patterns
- [ ] C) AI that exclusively detects anomalies in datasets
- [ ] D) AI that only retrieves existing information from databases

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 1.2 Practical AI Use Cases & AWS Managed AI Services
- **Explanation:** Generative AI refers to AI systems that can create new content, including text, images, audio, video, and code, by learning patterns from training data and generating novel outputs that resemble that data. Classifying data into predefined categories describes classification models, not generative models. Detecting anomalies describes anomaly detection systems. Retrieving existing information describes search or retrieval systems. None of these involves creating new content.
</details>

---

### Question 92
`1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms`

A nonprofit is building a phone app for people with low vision. The app must understand spoken questions and reply with spoken output. Which solution meets these requirements?

- [ ] A) Build ML models to find patterns in numeric data
- [ ] B) Use generative AI summarization to produce human-like text
- [ ] C) Build custom models for image classification and recognition
- [ ] D) Use a deep learning neural network to perform speech recognition

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `D`
- **Topic:** 1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms
- **Explanation:** A deep learning neural network for speech recognition lets the app convert users' spoken words into text it can act on, and paired with text-to-speech it can reply with spoken output, which fits an app for users with low vision. ML models for numeric pattern-finding address tabular data, not speech. Generative AI summarization condenses text but does not capture or speak audio. Image classification models analyze pictures, which is unrelated to hearing and speaking.
</details>

---

### Question 93
`1.2 Practical AI Use Cases & AWS Managed AI Services`

An edtech company is building a reading app that lets students add illustrations to their stories. Which solution meets this requirement?

- [ ] A) Use Amazon Polly to create an audiobook from the story text
- [ ] B) Use Amazon Rekognition to analyze image content and detect text attributes
- [ ] C) Use Amazon Bedrock Stable Diffusion 3.5 Large to generate images from text inputs
- [ ] D) Create a standard prompt template and use Amazon Q Business to illustrate the stories

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 1.2 Practical AI Use Cases & AWS Managed AI Services
- **Explanation:** Amazon Bedrock Stable Diffusion 3.5 Large generates images from text prompts, so students can create illustrations for their stories from descriptions, which supports reading comprehension with visuals. Amazon Polly converts text to speech, producing audio rather than illustrations. Amazon Rekognition analyzes existing images rather than generating new ones. Amazon Q Business is an enterprise assistant over company data and does not generate story illustrations.
</details>

---

### Question 94
`1.2 Practical AI Use Cases & AWS Managed AI Services`

A telecom support team wants to study what customers talk about during recorded phone calls and pull out the important points. Which solution meets these requirements?

- [ ] A) Create classification labels with Amazon Comprehend
- [ ] B) Build a conversational chatbot with Amazon Lex
- [ ] C) Convert the call recordings to text with Amazon Transcribe
- [ ] D) Extract information from the recordings with Amazon SageMaker Model Monitor

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 1.2 Practical AI Use Cases & AWS Managed AI Services
- **Explanation:** Amazon Transcribe converts the speech in the call recordings into text, which the team can then analyze to pull out the key information discussed. Amazon Comprehend analyzes text for insights such as classification, but it needs text rather than raw audio as input. Amazon Lex builds conversational chatbots and does not transcribe existing recordings. Amazon SageMaker Model Monitor watches deployed models for drift and has nothing to do with audio transcription.
</details>

---

### Question 95
`1.2 Practical AI Use Cases & AWS Managed AI Services`

A pharmacy chain wants a short overview of each new medication based on its customer reviews. Which solution meets this requirement?

- [ ] A) Build a time-series forecasting model to analyze the reviews with Amazon Personalize
- [ ] B) Build a classification model that sorts medications into groups with Amazon Comprehend
- [ ] C) Generate medication review summaries with Amazon Bedrock large language models (LLMs)
- [ ] D) Generate medication review summaries with Amazon Rekognition

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 1.2 Practical AI Use Cases & AWS Managed AI Services
- **Explanation:** Amazon Bedrock provides large language models well suited to summarization, so generating concise summaries of medication reviews with Bedrock LLMs meets the requirement. A time-series forecasting model with Amazon Personalize predicts future values and is not for summarizing text. A classification model with Amazon Comprehend sorts items into categories rather than producing a written overview. Amazon Rekognition analyzes images and video, not text reviews.
</details>

---

### Question 96
`1.2 Practical AI Use Cases & AWS Managed AI Services`

A development team wants an AI assistant that can answer questions about their codebase, explain existing code, and help troubleshoot issues directly in their IDE. Which AWS service meets this requirement?

- [ ] A) Amazon Comprehend
- [ ] B) Amazon Q Developer
- [ ] C) Amazon Textract
- [ ] D) Amazon Transcribe

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 1.2 Practical AI Use Cases & AWS Managed AI Services
- **Explanation:** Amazon Q Developer is an AI-powered assistant that integrates with IDEs to answer questions about code, explain how existing code works, and help developers troubleshoot issues, which matches what the team needs. Amazon Comprehend analyzes text for sentiment and entities but does not assist with code. Amazon Textract extracts text from documents and images. Amazon Transcribe converts speech to text. None of these provides code-aware assistance in an IDE.
</details>

---

### Question 97
`1.2 Practical AI Use Cases & AWS Managed AI Services`

An online learning company with large volumes of educational materials wants to use enterprise search. Which AWS service meets these requirements?

- [ ] A) Amazon Comprehend
- [ ] B) Amazon Textract
- [ ] C) Amazon Kendra
- [ ] D) Amazon Personalize

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 1.2 Practical AI Use Cases & AWS Managed AI Services
- **Explanation:** Amazon Kendra is an enterprise search service that uses machine learning to index and search unstructured data such as documents, manuals, and course materials. Amazon Comprehend performs NLP tasks like sentiment analysis and entity recognition, not enterprise search. Amazon Textract extracts structured text from scanned docs and PDFs. Amazon Personalize builds recommendation systems, not search engines. ???? Reference: AWS Documentation – Amazon Kendra
</details>

---

### Question 98
`1.2 Practical AI Use Cases & AWS Managed AI Services`

A company wants to generate spoken audio narration from its written articles. Which AWS service is the best fit?

- [ ] A) Amazon Transcribe
- [ ] B) Amazon Polly
- [ ] C) Amazon Translate
- [ ] D) Amazon Comprehend

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 1.2 Practical AI Use Cases & AWS Managed AI Services
- **Explanation:** Amazon Polly is a text-to-speech service that turns written text into lifelike spoken audio, which is exactly what generating narration from articles requires. Amazon Transcribe does the reverse, converting speech audio into text. Amazon Translate converts text from one language into another. Amazon Comprehend is a Natural Language Processing (NLP) service that extracts insights such as sentiment and entities from text, but it does not produce audio.
</details>

---

### Question 99
`1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms`

A SaaS company collects large volumes of free-form customer feedback and wants to analyze its sentiment. Which solution meets this requirement?

- [ ] A) Use a regression algorithm to sort the feedback into predefined categories
- [ ] B) Use a recommendation engine to detect user sentiment
- [ ] C) Use a large language model (LLM) to perform Natural Language Processing (NLP) for sentiment analysis
- [ ] D) Use a time-series algorithm to predict user sentiment from past feedback

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `C`
- **Topic:** 1.1 Basic AI/ML Concepts, Data Types & Learning Paradigms
- **Explanation:** A large language model can apply Natural Language Processing (NLP) to read unstructured text and determine whether the sentiment is positive, negative, or neutral, which suits large volumes of free-form feedback. A regression algorithm predicts numeric values, not sentiment from text. A recommendation engine suggests items based on behavior. A time-series algorithm forecasts values over time. None of these analyzes the sentiment of unstructured text.
</details>

---

### Question 100
`1.3 AI/ML Development Lifecycle, MLOps & ML Metrics`

An organization runs many ML models in production and needs to know when any of them starts behaving differently from its baseline so the team can step in. Which AWS service or feature meets these requirements?

- [ ] A) Amazon SageMaker Data Wrangler
- [ ] B) Amazon SageMaker Model Monitor
- [ ] C) Amazon SageMaker JumpStart
- [ ] D) Amazon SageMaker HyperPod

<details>
<summary><b>View Answer & Explanation</b></summary>

- **Correct Answer:** `B`
- **Topic:** 1.3 AI/ML Development Lifecycle, MLOps & ML Metrics
- **Explanation:** Amazon SageMaker Model Monitor continuously measures data and prediction quality for deployed models and alerts when they deviate from a baseline, letting the organization detect and resolve quality changes quickly. Amazon SageMaker Data Wrangler prepares data, Amazon SageMaker JumpStart provides pre-built models, and Amazon SageMaker HyperPod provides distributed training infrastructure; none of these monitors deployed models for quality changes.
</details>

---
