# Member 2 – Student Outcome Classification (Dropout Detection)

## 1. What Was Developed
An independent early-warning 3-class classification pipeline (`classification.py` and `classification.ipynb`) predicting `Target` (`Dropout`, `Enrolled`, `Graduate`) using strictly admission, demographic, socioeconomic, and 1st-semester features (zero 2nd-semester leakage).

## 2. Algorithms Used & Rationale
- **Logistic Regression (`class_weight="balanced"`):** Interpretable probabilistic baseline well-suited for calibrated early-warning probabilities.
- **Random Forest Classifier (`n_estimators=250, class_weight="balanced"`):** Non-linear ensemble robust to mixed feature scales.
- **HistGradientBoosting Classifier (`max_iter=200, class_weight="balanced"`):** Fast histogram-based gradient boosting for tabular data.

All three models use `class_weight="balanced"` to address class imbalance (`Graduate`: 2,209 / 49.93%, `Dropout`: 1,421 / 32.12%, `Enrolled`: 794 / 17.95%) alongside an 80/20 **stratified** train/test split.

## 3. Evaluation Metrics & Selection Criterion
Evaluated using Accuracy, Macro Precision/Recall/F1, Weighted F1, Confusion Matrix, Classification Report, and **Dropout-class Precision, Recall, and F1-score**.  
**Selection Criterion:** Highest **Dropout-class F1-score** (tie-broken by Dropout Recall and Macro F1).

## 4. Actual Experimental Results
| Model | Test Accuracy | F1 Macro | Dropout Precision | Dropout Recall | Dropout F1 |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Logistic Regression (Selected)** | 0.6994 | 0.6593 | **0.7823** | 0.6831 | **0.7293** |
| Random Forest Classifier | 0.7175 | 0.6713 | 0.7597 | 0.6901 | 0.7232 |
| HistGradientBoosting Classifier | 0.7017 | 0.6508 | 0.7733 | 0.6725 | 0.7194 |

**Generated Artifacts:**
- `models/dropout_model.pkl`
- `results/classification_results.csv`
- `results/classification_metrics.json`
- `results/confusion_matrix.png`
- `results/classification_report.txt`

## 5. Independent Execution Instructions
```powershell
cd member2_classification
python classification.py
```
Or open and run `classification.ipynb` in Jupyter.

> **Ethical Note:** Predicted dropout probabilities are early-warning triage indicators for human advisor review, never guaranteed outcomes.
