# User Engagement Optimization & Churn Prediction System

## Overview

This project implements an end-to-end product data science pipeline that analyzes user engagement behavior, predicts churn risk, explains churn drivers, and recommends targeted retention strategies for a subscription-based digital product.

Rather than focusing only on predictive accuracy, the project emphasizes how data science can support product decision-making such as improving onboarding, increasing feature adoption, and prioritizing retention investments.

The system integrates product analytics, machine learning, explainable AI, behavioral segmentation, and a lightweight dashboard to simulate how real-world product teams operate.

---

## Dataset

**Source:** Telco Customer Churn Dataset (Kaggle)

The dataset is repurposed to represent a digital subscription product:

- Service-related columns are treated as product feature adoption indicators.
- Tenure represents user lifecycle stage and product maturity.
- Monthly charges approximate monetization and pricing sensitivity.
- Contract and billing attributes represent commitment level and friction.

This reframing enables realistic product analytics and user behavior modeling using a public dataset.

---

## Problem Statement (STAR Method)

### Situation
Subscription-based digital products frequently lose users due to insufficient onboarding, low feature adoption, unclear value perception, and pricing friction. While churn labels may exist, product teams often lack visibility into why users churn and which interventions are most effective.

### Task
The objective was to design a system that:
- Predicts churn risk for individual users  
- Explains the drivers behind churn predictions  
- Identifies behavioral user segments  
- Translates insights into actionable retention strategies  

The system should be interpretable, scalable, and usable by non-technical stakeholders.

### Action
The solution was implemented as a multi-stage pipeline:

1. Conducted exploratory product analytics to understand engagement patterns and churn signals.  
2. Engineered behavioral and lifecycle features suitable for predictive modeling.  
3. Trained and evaluated multiple machine learning models for churn prediction.  
4. Tuned classification thresholds based on business trade-offs between recall and precision.  
5. Applied SHAP explainability to interpret both global and individual predictions.  
6. Clustered users into behavioral segments using unsupervised learning.  
7. Built a rule-based decision engine mapping risk and segment profiles to retention actions.  
8. Developed a dashboard to operationalize insights.  

### Result
The final system:
- Achieved ROC-AUC of approximately 0.84 for churn prediction.  
- Identified tenure and feature engagement as the strongest churn drivers.  
- Produced interpretable user personas and risk-based action recommendations.  
- Demonstrated how predictive analytics can be converted into product decision workflows.  

---

## Project Architecture
Data Ingestion → Product Analytics → Feature Engineering →
Model Training → Explainability → Segmentation → Decision Engine → Dashboard

This modular architecture mirrors production analytics systems and allows each component to evolve independently.

---

## Repository Structure
│
├── data/
│ ├── raw/ # Original dataset
│ └── processed/ # Cleaned and engineered datasets
│
├── notebooks/
│ ├── 01_product_analytics.ipynb
│ ├── 02_feature_engineering.ipynb
│ ├── 03_model_training.ipynb
│ ├── 04_shap_explainability.ipynb
│ └── 05_user_segmentation.ipynb
│
├── models/
│ └── churn_model.pkl
│
├── app/
│ └── dashboard.py
│
├── requirements.txt
└── README.md


---

## Notebook Walkthrough

### 01_product_analytics.ipynb
Explores user behavior and churn patterns through product analytics:
- Funnel analysis across lifecycle stages  
- Cohort retention analysis  
- Feature adoption versus churn analysis  

These insights guide feature engineering and modeling decisions.

---

### 02_feature_engineering.ipynb
Transforms raw data into ML-ready features:
- Encoding categorical variables  
- Creating engagement metrics  
- Handling missing values  
- Generating clean feature matrices  

The focus is on preserving behavioral meaning while enabling modeling.

---

### 03_model_training.ipynb
Builds and evaluates churn prediction models:
- Logistic Regression, Random Forest, XGBoost  
- ROC-AUC and precision-recall evaluation  
- Business-oriented threshold tuning  

The emphasis is on decision quality rather than raw accuracy.

---

### 04_shap_explainability.ipynb
Interprets model predictions using SHAP:
- Global feature importance analysis  
- Individual user explanations  
- Visualization of feature impact  

This enables transparency and supports actionable insights.

---

### 05_user_segmentation.ipynb
Creates behavioral user segments and a decision engine:
- KMeans clustering based on tenure, engagement, and spend  
- Persona profiling of clusters  
- Risk and segment-based action mapping  

This step translates predictions into operational strategies.

---

## Dashboard

A Streamlit dashboard (`app/dashboard.py`) enables interactive exploration of:
- Key engagement and churn KPIs  
- Risk and segment distributions  
- Recommended retention actions  
- Individual user profiles  

This demonstrates how analytics can be operationalized.

---

## Key Learnings

- Behavioral engagement metrics strongly predict churn.  
- Explainability improves trust and business usability.  
- Segmentation enhances personalization and prioritization.  
- Threshold tuning aligns ML outputs with business goals.  

---

## Technologies Used

Python  
Pandas, NumPy  
Scikit-learn, XGBoost  
SHAP  
KMeans Clustering  
Streamlit  

---


