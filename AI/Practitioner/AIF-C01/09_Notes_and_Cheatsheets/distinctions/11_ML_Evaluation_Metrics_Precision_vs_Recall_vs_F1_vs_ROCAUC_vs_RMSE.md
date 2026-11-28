# ⚖️ Distinction 11: ML Evaluation Metrics — Precision vs. Recall vs. F1 vs. ROC-AUC vs. RMSE/MAE/R²

> **Exam Hotspot:** `#1 Most-Tested Point` in our 2,293-question Master Bank (`187+` questions)  
> **Domain:** Domain 1 (`Task 1.3` — 20%)

---

## 1. Classification Metrics (Discrete Labels)

| Metric | Formula | What It Penalizes | When to Choose It on `AIF-C01` |
| :--- | :--- | :--- | :--- |
| **Accuracy** | $\frac{TP + TN}{TP + TN + FP + FN}$ | All errors equally | Only for **balanced datasets** (misleading when classes are 99% vs. 1%!). |
| **Precision** | $\frac{TP}{TP + FP}$ | **False Positives (`FP`)** | Blocking a legitimate item is costly (**Spam Filter**, legal hold flags, safe-content blocks). |
| **Recall (Sensitivity)** | $\frac{TP}{TP + FN}$ | **False Negatives (`FN`)** | Missing a real positive is catastrophic (**Cancer Screening**, **Fraud Detection**, security intrusion). |
| **F1 Score** | $2 \times \frac{\text{Precision} \times \text{Recall}}{\text{Precision} + \text{Recall}}$ | Imbalance between Precision & Recall | **Heavily imbalanced datasets** (e.g., 0.5% fraud) where you need balance between FP and FN. |
| **ROC-AUC** | Area under TPR vs. FPR curve | Poor ranking across thresholds | Measuring overall classifier separation quality independent of a single cutoff threshold (`0.5` = random, `1.0` = perfect). |

---

## 2. Regression Metrics (Continuous Numeric Predictions)

| Metric | Key Behavior | When to Choose It on `AIF-C01` |
| :--- | :--- | :--- |
| **MAE** (*Mean Absolute Error*) | Linear penalty on every error; same units as target | When outliers exist and you do **not** want huge errors to dominate the metric. |
| **MSE / RMSE** (*Mean / Root Mean Squared Error*) | Squares errors before averaging → **heavily penalizes large errors** | When big prediction misses are disproportionately harmful (e.g., house price or energy load forecasting). |
| **R²** (*Coefficient of Determination*) | Proportion of target variance explained (`0.0` to `1.0`) | Explaining how well regression features account for variance in the target variable. |

---

## 3. Exam Trap Decryption
- *"99.5% of transactions are legitimate and 0.5% are fraudulent; model predicts legitimate 100% of the time and gets 99.5% Accuracy."* → **Trap!** Accuracy is useless on imbalanced data; use **F1 Score**, **Recall**, or **Precision-Recall AUC**.
- *"Do NOT miss any sick patients"* → **Recall**.
- *"Do NOT falsely block VIP customer emails"* → **Precision**.
