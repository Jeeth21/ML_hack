# ShikshaSetu – Project Report

**Project Name:** ShikshaSetu – Bridging Students to Success  
**Hackathon Track:** Machine Learning Hackathon – Problem Statement 06  
**Problem Statement:** Student Dropout Detection and Academic Support  
**Social Cause:** Inclusive and Equitable Education  

## 1. Dataset Overview
- **Source:** UCI Machine Learning Repository – *Predict Students' Dropout and Academic Success* (Dataset ID 697).
- **Size:** 4,424 student records, 37 columns, 0 missing values, 0 duplicate rows.
- **Outcome Distribution (`Target`):**
  - `Graduate`: 2,209 (49.93%)
  - `Dropout`: 1,421 (32.12%)
  - `Enrolled`: 794 (17.95%)

## 2. Leakage-Free Feature Engineering
To ensure genuine early-warning utility, the predictive modules use **30 early-warning features** (admission, demographics, socioeconomic context, and 1st-semester academic/engagement indicators) and **strictly exclude** all 2nd-semester variables and `Target` from input features.

## 3. Experimental Summary
- **Student Performance Prediction (Regression – `Curricular units 2nd sem (grade)`):** Selected **Ridge Regression** (Test RMSE: `2.6403`, Test MAE: `1.5645`, Test R²: `0.7425`).
- **Student Dropout Risk Analysis (Classification – `Target`):** Selected **Logistic Regression** with `class_weight="balanced"` (Test Accuracy: `0.6994`, Dropout Precision: `0.7823`, Dropout Recall: `0.6831`, Dropout F1: `0.7293`).
- **Student Segmentation & Clustering (Unsupervised):** Selected **K-Means (`K=3`)** on 11 scaled academic/engagement features (Silhouette Score: `0.3260`), identifying Strong (`76.92%`), Moderate (`6.37%`), and Additional Academic Support Recommended (`16.70%`) engagement patterns.
- **Interactive Dashboard & Student Support (Full-Stack Integration):** Built the React + Three.js + FastAPI application (and preserved legacy Streamlit dashboard) integrating all saved `.pkl` models, input validation, Student Support Centre, and What-If Simulator.
