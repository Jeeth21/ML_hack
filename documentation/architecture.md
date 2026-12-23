# ShikshaSetu – System Architecture

```
dataset/data.csv (UCI 4,424 x 37)
        │
        ▼
shared/preprocessing.py & shared/config.py
(UTF-8-SIG BOM + tab normalization, 30 early-warning features, input validation)
        │
        ├──► member1_regression/regression.py
        │       └──► models/regression_model.pkl + results/regression_metrics.json
        │
        ├──► member2_classification/classification.py
        │       └──► models/dropout_model.pkl + results/classification_metrics.json
        │
        └──► member3_clustering/clustering.py
                └──► models/{clustering_model,scaler,pca_transformer}.pkl + results/cluster_metrics.json
                        │
                        ▼
        member4_dashboard/app.py (Loads saved .pkl & .json — NO retraining)
        ├── Home Dashboard
        ├── Student Performance Prediction
        ├── Student Dropout Risk Analysis
        ├── Student Segmentation & Clustering
        ├── Student Support Centre
        ├── What-If Simulator
        ├── Model Performance
        ├── Team Technical Contributions (Labs 1–4)
        └── About Our Team
```
