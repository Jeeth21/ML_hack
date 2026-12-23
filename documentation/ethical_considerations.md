# Ethical Considerations & Limitations

1. **Supportive Intent, Not Punitive Labeling:** ShikshaSetu is built to connect students with mentoring, tutoring, counselling, and financial-aid resources. Model outputs must **never** be used to deny admission, penalize students, or automate disciplinary actions.
2. **Probabilistic Indicators, Not Guarantees:** Predicted grades, dropout probabilities, and cluster assignments reflect historical statistical patterns in the UCI cohort, not deterministic outcomes.
3. **Human-in-the-Loop Requirement:** Every risk indicator (`Higher` ≥ 60%, `Moderate` 30–59%, `Lower` < 30%) requires human advisor review before outreach or intervention.
4. **What-If Simulator Disclaimer:** The Student Support What-If Simulator demonstrates model sensitivity to hypothetical input changes; it does **not** prove causal intervention effectiveness and never alters `dataset/data.csv`.
5. **Dataset Limitations & Fairness:** The UCI dataset originates from a specific higher-education context in Portugal; deploying ShikshaSetu at another institution requires local re-validation, calibration, and subgroup fairness auditing.
