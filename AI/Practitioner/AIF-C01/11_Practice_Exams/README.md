# 🎯 AWS Certified AI Practitioner (AIF-C01) Revision Questions & Mock Exam Suite

> **Module:** Domain-Mapped Revision Questions & Full-Length Practice Exams  
> **Course:** AWS Certified AI Practitioner (`AIF-C01`)  
> **Exam Version Alignment:** Official v1.2 (October 2026)  
> **Total Practice Suite:** 500 Domain-Mapped Revision Questions + 350Q High-Priority Master Practice Guide + Top 300 Most Frequent Questions + 233-Question Community Practice Pool + 3 Full 65-Question Timed Mock Exams + Ordering & Matching Drills.

---

## 🗺️ Master Revision Suite Index

| Component File | Domain Alignment | Question Count | Question Formats Included |
|:--- |:--- |:---:|:--- |
| **[AIF_C01_High_Priority_350Q_Master_Practice_Guide.md](./AIF_C01_High_Priority_350Q_Master_Practice_Guide.md)** | **⭐ Master All-in-One Practice Guide** | **350** | **2026 v1.2-weighted, high-frequency, zero-repetition scenarios with collapsible rationales** |
| **[AIF_C01_Top_300_Most_Frequent_Exam_Questions.md](./AIF_C01_Top_300_Most_Frequent_Exam_Questions.md)** | **🔥 Top 300 High-Frequency Pool** | **300** | **Diversity-capped highest-corroboration exam scenarios** |
| **[AIF_C01_Community_Practice_Pool_233Q.md](./AIF_C01_Community_Practice_Pool_233Q.md)** | **🌐 Community Practice Pool** | **233** | **Authentic community practice suite with consensus discussions, interactive HOTSPOT ordering & matching, and answer rationales** |
| **[Community_High_Yield_Focus_Set.md](./Community_High_Yield_Focus_Set.md)** | **⭐ Community High Yield Focus** | **30** | **High-frequency community questions with verified discussion consensus** |
| **[Domain 1 Revision](./Domain_1_AI_ML_Fundamentals_Revision.md)** | **Domain 1:** Fundamentals of AI & ML (20%) | **100** | Multiple Choice, Multiple Response (Collapsible Answers) |
| **[Domain 2 Revision](./Domain_2_Generative_AI_Fundamentals_Revision.md)** | **Domain 2:** Fundamentals of Generative AI (24%) | **120** | Multiple Choice, Multiple Response (Collapsible Answers) |
| **[Domain 3 Revision](./Domain_3_Applications_of_Foundation_Models_Revision.md)** | **Domain 3:** Applications of Foundation Models (28%) | **140** | Multiple Choice, Multiple Response (Collapsible Answers) |
| **[Domain 4 Revision](./Domain_4_Responsible_AI_Guidelines_Revision.md)** | **Domain 4:** Guidelines for Responsible AI (14%) | **70** | Multiple Choice, Multiple Response (Collapsible Answers) |
| **[Domain 5 Revision](./Domain_5_Security_Compliance_Governance_Revision.md)** | **Domain 5:** Security, Compliance & Governance (14%) | **70** | Multiple Choice, Multiple Response (Collapsible Answers) |
| **[AIF-C01 Full Mock Exam](./AIF_C01_Full_Length_Mock_Exam.md)** | **Full Exam Blueprint (Domains 1 to 5)** | **65** | **Multiple Choice, Multiple Response, Ordering, Matching** |

---

## 💻 Interactive Terminal Revision Engine

Run the interactive CLI revision runner with the `--community` flag to drill specifically on authentic community questions:

```bash
# 1. Practice 10 Community Practice Pool AI Practitioner questions with trick decryption
python3 scripts/aws_revision_runner.py --cert AIF --community --mode practice -n 10 --tricks

# 2. Drill by specific domain (e.g., Domain 3: Applications of FMs / RAG)
python3 scripts/aws_revision_runner.py --cert AIF --community --domain 3

# 3. Take a timed mock exam using the community pool
python3 scripts/aws_revision_runner.py --cert AIF --community --mode mock
```

---

## 🏆 Full-Length Mock Exam Simulation Parameters
* **Full-Length Timed Mocks (65Q / 90 Minutes each):**
  * [Mock Exam #1](./AIF_C01_Full_Length_Mock_Exam.md) (Baseline Weighted Exam)
  * [Mock Exam #2 (`v1.2` Oct 2026)](./AIF_C01_Full_Length_Mock_Exam_2_v1.2.md) (AgentCore, Strands, Kiro, Quick, Transform, Distillation)
  * [Mock Exam #3 (High-Consensus Trap Edition)](./AIF_C01_Full_Length_Mock_Exam_3_Trap_and_Consensus_Edition.md) (Subtle Distractors & Multi-Response Traps)
* **High-Yield & Official Format Drills:**
  * [High-Priority 350Q Master Practice Guide (All-in-One, `v1.2` + High Repetition, Zero Repetitive Answers)](./AIF_C01_High_Priority_350Q_Master_Practice_Guide.md)
  * [Top 300 Most Frequent Exam Questions](./AIF_C01_Top_300_Most_Frequent_Exam_Questions.md) (`python3 scripts/aws_revision_runner.py --cert AIF --top-300`)
  * [Official Ordering & Matching Drills](./AIF_C01_Ordering_and_Matching_Drills.md) (10 Ordering + 10 Matching)
* **Time Limit:** 90 Minutes (`120 Minutes` with free `ESL +30`).
* **Scored vs Unscored:** 50 Scored Questions + 15 Unscored Experimental Questions = 65 Total.
* **Passing Score:** 700 / 1000 Scaled Score (Target ≥ 55/65 = 85% before sitting the real exam).
* **Question Formats Included:**
  1. Multiple Choice (1 correct out of 4)
  2. Multiple Response (2 correct out of 5)
  3. **Ordering** (rearranging 3-5 procedural steps in chronological order)
  4. **Matching** (pairing 3-7 concepts and services)
