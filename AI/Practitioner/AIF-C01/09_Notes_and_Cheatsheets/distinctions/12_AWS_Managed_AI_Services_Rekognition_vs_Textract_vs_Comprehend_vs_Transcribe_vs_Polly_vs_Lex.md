# ⚖️ Distinction 12: AWS Managed AI Services — Rekognition vs. Textract vs. Comprehend vs. Transcribe vs. Polly vs. Lex vs. Personalize

> **Exam Hotspot:** `#4 Most-Tested Point` in our Master Bank (`161+` questions)  
> **Domain:** Domain 1 (`Task 1.2` — 20%)

---

## 1. Zero-ML-Expertise Managed API Decision Matrix

| AWS Service | Input → Output | Core Specialty | Classic Exam Trigger Phrase |
| :--- | :--- | :--- | :--- |
| **Amazon Rekognition** | Image / Video → Labels, Faces, Moderation | Computer Vision | *"Detect unsafe images, objects, faces, or text in photos/videos"* |
| **Amazon Textract** | Scanned PDF / Image → Text, **Forms & Tables** | Smart Document OCR | *"Extract key-value pairs, tax forms, tables, and handwriting from scanned PDFs"* |
| **Amazon Comprehend** | Unstructured Text → Sentiment, Entities, PII | Natural Language Processing (`NLP`) | *"Analyze customer review sentiment, extract entities/key phrases, detect language or PII"* |
| **Amazon Transcribe** | Audio / Video → Text Transcript | Speech-to-Text (`STT`) | *"Convert call-center recordings to searchable text with speaker diarization"* |
| **Amazon Polly** | Text → Lifelike Audio Speech | Text-to-Speech (`TTS`) | *"Narrate articles or generate spoken voice responses"* |
| **Amazon Translate** | Source Text → Target Language Text | Neural Machine Translation | *"Translate product descriptions or support tickets across languages"* |
| **Amazon Lex** | Voice / Text Turn → Conversational Intent | Chatbots & Voice Bots | *"Build an interactive customer-service chatbot (same engine as Alexa)"* |
| **Amazon Personalize** | User History → Ranked Item List | Real-Time Recommendations | *"Deliver individualized product or media recommendations"* |

---

## 2. Classic Multi-Service Exam Combos
- **Call Center Sentiment Analysis:** `Amazon Transcribe` (audio → text) → `Amazon Comprehend` (text → sentiment & PII redaction).
- **Multilingual Document Intelligence:** `Amazon Textract` (scanned PDF → structured text/tables) → `Amazon Translate` (translate) → `Amazon Bedrock` (summarize).
- **Voice Chatbot:** `Amazon Lex` (intent/dialog) + `AWS Lambda` (fulfillment) + `Amazon Polly` (lifelike voice output).

---

## 3. Exam Trap Warnings
- **Rekognition vs. Textract:** Both read text from images, but **Textract** is ALWAYS the answer for **documents, invoices, forms (key-value pairs), and tables**. **Rekognition** is for street signs, license plates, objects, faces, and video moderation.
- **Comprehend vs. Bedrock:** Use **Comprehend** for fast, deterministic, low-cost NLP extraction (sentiment/entities/PII) without prompting; use **Bedrock** when you need *generative* summaries, rewriting, or complex reasoning.
