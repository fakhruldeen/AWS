# ⚖️ Distinction 15: Model Health — Overfitting vs. Underfitting vs. Data Drift vs. Concept Drift

> **Exam Hotspot:** `#12 Most-Tested Point` in our Master Bank (`75+` questions)  
> **Domain:** Domain 1 (`Task 1.1` & `Task 1.3` — 20%)

---

## 1. Training-Time Fit vs. Production-Time Drift

| Condition | Stage | Symptom | Root Cause | Exam-Correct Remediation |
| :--- | :---: | :--- | :--- | :--- |
| **Overfitting** (*High Variance*) | Training / Eval | **99% train accuracy**, **62% test accuracy** | Model is too complex or dataset too small; memorizes training noise | Add more diverse training data, apply **regularization** (`L1`/`L2`) or **dropout**, simplify model, early stopping |
| **Underfitting** (*High Bias*) | Training / Eval | **60% train accuracy**, **58% test accuracy** | Model is too simple or lacks informative features | Perform **feature engineering**, choose a more expressive model, train longer, reduce regularization |
| **Data Drift** (*Covariate Shift*) | Production | Live accuracy degrades; input feature statistics shift | Incoming real-world input distribution changed (e.g., new user demographics, sensor calibration drift) | Detect with **`Amazon SageMaker Model Monitor`**, collect recent data, retrain via `SageMaker Pipelines` |
| **Concept Drift** | Production | Same inputs now map to different true outcomes | Real-world relationship changed (e.g., post-pandemic shopping habits, new fraud tactics) | Detect model quality decay via **`SageMaker Model Monitor`**, relabel recent ground truth, retrain |

---

## 2. Exam Trap Warning
- **Overfitting vs. Data Drift:** Overfitting appears *before deployment* (training vs. validation gap). Data/Concept Drift appears *months after deployment* on a previously accurate production endpoint → always choose **`Amazon SageMaker Model Monitor`** + automated retraining!
