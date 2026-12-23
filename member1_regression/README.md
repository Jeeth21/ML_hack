# Member 1 – Academic Outcome Prediction (Regression)

## 1. What Was Developed
An independent, leak-free regression pipeline (`regression.py` and `regression.ipynb`) that predicts a student's continuous **2nd-semester grade** (`Curricular units 2nd sem (grade)`) using only admission, demographic, socioeconomic, and 1st-semester academic/engagement indicators.

## 2. Algorithms Used & Rationale
- **Ridge Regression (`alpha=10.0`):** Regularized linear baseline that handles one-hot encoded categorical features cleanly without collinearity explosion.
- **Random Forest Regressor (`n_estimators=200, max_depth=12`):** Captures non-linear interactions between 1st-semester performance and admission metrics.
- **Gradient Boosting Regressor (`n_estimators=200, lr=0.05, max_depth=4`):** Sequential boosting for fine-grained residual reduction.

## 3. Evaluation Metrics & Selection Criterion
Models were evaluated with 5-fold cross-validation on the 80% training split (`n=3,539`) and scored on the held-out 20% test split (`n=885`) using **MAE**, **RMSE**, and **R² Score**.  
**Selection Criterion:** Lowest Test RMSE (tie-broken by highest Test R²).

## 4. Actual Experimental Results
| Model | CV RMSE | CV R² | Test MAE | Test RMSE | Test R² |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Ridge Regression (Selected)** | 2.6131 | 0.7460 | 1.5645 | **2.6403** | **0.7425** |
| Gradient Boosting Regressor | 2.4767 | 0.7711 | 1.4244 | 2.6622 | 0.7382 |
| Random Forest Regressor | 2.4611 | 0.7737 | 1.3916 | 2.6748 | 0.7357 |

**Generated Artifacts:**
- `models/regression_model.pkl`
- `results/regression_results.csv`
- `results/regression_metrics.json`
- `results/regression_visualization.png`

## 5. Independent Execution Instructions
```powershell
cd member1_regression
python regression.py
```
Or open and run `regression.ipynb` in Jupyter.
