# Member 3 – Student Profile Clustering (Unsupervised Learning)

## 1. What Was Developed
An independent unsupervised learning pipeline (`clustering.py` and `clustering.ipynb`) that groups students by academic and engagement indicators (strictly excluding `Target`) using `StandardScaler`, `KMeans` (`K=2..8`), Elbow Method, Silhouette Score, and 2D `PCA`.

## 2. Algorithms Used & Rationale
- **StandardScaler:** Ensures equal variance contribution across grades, unit counts, age, and binary financial flags.
- **K-Means Clustering (`K=2..8, n_init=20`):** Identifies distinct, interpretable engagement patterns.
- **PCA (`n_components=2`):** Projects the 11-dimensional engagement space into 2D for visual inspection.

## 3. Evaluation Metrics & Cluster Selection
Evaluated Inertia (Elbow Method) and **Silhouette Score** across `K = 2` to `8`:

| K | Inertia | Silhouette Score |
| :---: | :---: | :---: |
| 2 | 40,411.12 | 0.3197 |
| **3 (Selected)** | **35,774.08** | **0.3260** |
| 4 | 31,793.68 | 0.2084 |
| 5 | 28,268.55 | 0.2358 |
| 6 | 25,963.10 | 0.2459 |
| 7 | 23,739.03 | 0.2272 |
| 8 | 22,168.38 | 0.2359 |

`K = 3` achieved the **highest Silhouette Score (0.3260)** and aligns with 3 actionable student-support tiers.

## 4. Actual Cluster Profiles
| Cluster | Descriptive Pattern | Students | Share (%) | Mean 1st Sem Grade |
| :---: | :--- | :---: | :---: | :---: |
| 1 | Strong Academic Engagement | 3,403 | 76.92% | 12.720 |
| 0 | Moderate Academic Engagement | 282 | 6.37% | 12.609 |
| 2 | Additional Academic Support Recommended | 739 | 16.70% | 0.317 |

**Generated Artifacts:**
- `models/clustering_model.pkl`, `models/scaler.pkl`, `models/pca_transformer.pkl`
- `results/cluster_results.csv`, `results/cluster_profile_report.csv`, `results/cluster_metrics.json`
- `results/elbow_method.png`, `results/cluster_visualization.png`

## 5. Independent Execution Instructions
```powershell
cd member3_clustering
python clustering.py
```
Or open and run `clustering.ipynb` in Jupyter.
