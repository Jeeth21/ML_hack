# ShikshaSetu Model Contracts

All four team members adhere to a unified, leak-free data schema derived from `dataset/data.csv` (UCI *Predict Students' Dropout and Academic Success*, 4,424 records, 37 columns).

## 1. Column Normalization
The raw UCI CSV contains a UTF-8 BOM (`\ufeff`) on `Marital status` and a trailing tab (`\t`) on `Daytime/evening attendance`. `shared.preprocessing.load_dataset()` reads with `utf-8-sig` and strips whitespace from all column headers.

## 2. Early-Warning Input Schema (Members 1 & 2)
Both **Member 1 (Regression)** and **Member 2 (Classification)** consume the exact same 30 early-warning features (`EARLY_WARNING_FEATURES` in `shared/config.py`):

- **Categorical (9):** `Marital status`, `Application mode`, `Course`, `Previous qualification`, `Nacionality`, `Mother's qualification`, `Father's qualification`, `Mother's occupation`, `Father's occupation`
- **Binary & Numerical (21):** `Application order`, `Daytime/evening attendance`, `Previous qualification (grade)`, `Admission grade`, `Displaced`, `Educational special needs`, `Debtor`, `Tuition fees up to date`, `Gender`, `Scholarship holder`, `Age at enrollment`, `International`, `Curricular units 1st sem (credited)`, `Curricular units 1st sem (enrolled)`, `Curricular units 1st sem (evaluations)`, `Curricular units 1st sem (approved)`, `Curricular units 1st sem (grade)`, `Curricular units 1st sem (without evaluations)`, `Unemployment rate`, `Inflation rate`, `GDP`

### Leakage Prevention
All 6 second-semester columns (`Curricular units 2nd sem (...)`) and `Target` are **excluded** from the input features of Members 1 and 2.

## 3. Member 1 – Regression Output Contract
- **Artifact:** `member1_regression/models/regression_model.pkl` (full `Pipeline` with `ColumnTransformer` + regressor)
- **Target:** `Curricular units 2nd sem (grade)` (continuous, 0–20 scale)
- **Call:** `model.predict(df_input)` -> `float` (clipped to `[0, 20]` in UI display if needed)

## 4. Member 2 – Classification Output Contract
- **Artifact:** `member2_classification/models/dropout_model.pkl` (full `Pipeline` with `ColumnTransformer` + classifier)
- **Target:** `Target` (`Dropout`, `Enrolled`, `Graduate`)
- **Call:** `model.predict(df_input)` and `model.predict_proba(df_input)`
- **Risk Indicator Thresholds:**
  - `>= 0.60`: Higher predicted dropout risk
  - `0.30 – 0.59`: Moderate predicted dropout risk
  - `< 0.30`: Lower predicted dropout risk

## 5. Member 3 – Clustering Output Contract
- **Artifacts:**
  - `member3_clustering/models/scaler.pkl` (`StandardScaler`)
  - `member3_clustering/models/pca_transformer.pkl` (`PCA(n_components=2)`)
  - `member3_clustering/models/clustering_model.pkl` (`KMeans`)
- **Input:** `CLUSTERING_FEATURES` (11 academic & engagement features, subset of `EARLY_WARNING_FEATURES`, excluding `Target`)
- **Call:** `scaler.transform(df_input[CLUSTERING_FEATURES])` -> `kmeans.predict(...)` and `pca.transform(...)`
