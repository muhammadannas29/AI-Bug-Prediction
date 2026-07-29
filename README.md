# 🐞 AI Bug Prediction & Risk Assessment System

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python" />
  <img src="https://img.shields.io/badge/Machine%20Learning-XGBoost-orange?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Framework-Streamlit-red?style=for-the-badge&logo=streamlit" />
  <img src="https://img.shields.io/badge/Explainable%20AI-SHAP-green?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Deployment-Streamlit%20Cloud-success?style=for-the-badge" />
</p>

<h3 align="center">
An AI-powered software defect prediction and risk assessment platform that identifies potential bugs, analyzes software quality metrics, and provides explainable insights using Machine Learning.
</h3>

---

# 📌 Overview

**AI Bug Prediction & Risk Assessment System** is an end-to-end Machine Learning application designed to predict software defects before deployment.

The system analyzes software metrics, historical defect patterns, and quality attributes to identify high-risk software modules. It helps developers and QA teams prioritize testing efforts by predicting possible defects and generating intelligent risk assessments.

The project implements a complete ML lifecycle:
Data Collection
↓
Data Cleaning & Preprocessing
↓
Exploratory Data Analysis
↓
Feature Engineering
↓
Model Training
↓
Model Evaluation
↓
Explainable AI Analysis
↓
Streamlit Dashboard
↓
Deployment


---

# 🎯 Problem Statement

Software defects can increase development costs, delay releases, and reduce software reliability.

Traditional testing approaches often discover bugs after implementation.

This project uses Machine Learning to:

- Predict possible software defects early
- Identify high-risk modules
- Reduce manual testing effort
- Improve software quality assurance
- Provide data-driven testing recommendations

---

# 🚀 Key Features

✅ AI-based software defect prediction  
✅ Risk score generation  
✅ Low / Medium / High risk classification  
✅ Machine Learning model comparison  
✅ Interactive Streamlit dashboard  
✅ Single module prediction  
✅ Bulk CSV prediction  
✅ Data visualization and analytics  
✅ SHAP-based explainable AI  
✅ Feature importance analysis  
✅ Model performance evaluation  

---

# 🔄 Machine Learning Workflow

## 1. Data Collection & Understanding

The project begins with analyzing software defect datasets containing different software engineering metrics.

Dataset attributes include:

- Code complexity metrics
- Software size measurements
- Development characteristics
- Historical defect information
- Quality-related attributes

Performed:

- Dataset exploration
- Feature understanding
- Statistical analysis
- Defect pattern identification

---

# 🧹 2. Data Cleaning & Preprocessing

Raw data was processed and prepared for machine learning.

Implemented:

- Missing value handling
- Duplicate record removal
- Data consistency checks
- Outlier analysis
- Feature transformation
- Encoding categorical values
- Feature scaling

A reusable preprocessing pipeline was created to ensure consistent training and prediction results.

---

# 📊 3. Exploratory Data Analysis (EDA)

Performed detailed analysis to understand relationships between software metrics and defects.

Implemented visualizations:

- Feature distribution analysis
- Correlation heatmaps
- Defect ratio analysis
- Statistical summaries
- Data relationship visualization

EDA helped identify important factors affecting software defects.

---

# ⚙️ 4. Feature Engineering

Feature engineering was performed to improve model performance.

Techniques included:

- Feature selection
- Importance-based filtering
- Derived software quality metrics
- Complexity-based indicators
- Removal of irrelevant attributes

The final feature set was optimized for better prediction accuracy.

---

# 🤖 5. Machine Learning Models

Multiple classification algorithms were trained and compared.

## Implemented Models:

| Model | Description |
|---|---|
| XGBoost | Advanced gradient boosting algorithm for high-performance classification |
| Random Forest | Ensemble learning approach for robust defect prediction |
| Logistic Regression | Baseline classification model |

---

# 📈 Model Evaluation

Models were evaluated using:

- Accuracy
- Precision
- Recall
- F1 Score
- ROC-AUC Score
- Confusion Matrix

The best-performing model was selected for final deployment.

---

# 🧠 Explainable AI using SHAP

Machine learning predictions are explained using **SHAP (SHapley Additive exPlanations)**.

The explainability layer provides:

- Important features affecting predictions
- Reasons behind risk classification
- Feature contribution analysis
- Transparent AI decisions

Example:


High Complexity
+
High Coupling
+
Poor Maintainability

   ↓

Higher Bug Probability


---

# 🖥️ Streamlit Application

The trained model was integrated into an interactive Streamlit dashboard.

## Dashboard Components

---

## 📌 Overview Dashboard

Displays:

- Total modules analyzed
- Defective module count
- High-risk percentage
- Dataset statistics

---

## 📊 Visual Analytics

Provides:

- Correlation heatmaps
- Feature distributions
- Defect analysis charts
- Model evaluation graphs

---

## 🔮 Single Prediction

Users can manually enter software metrics.

The system generates:


Prediction:
Defective / Non-Defective

Defect Probability:
Percentage Score

Risk Score:
0 - 100

Risk Level:
Low / Medium / High


---

## 📂 Bulk CSV Prediction

Users can upload datasets and perform batch analysis.

Features:

- CSV file upload
- Multiple module prediction
- Risk ranking
- High-risk module identification
- Prediction export

---

## 🔍 Model Insights

Provides:

- Feature importance visualization
- SHAP explanations
- Model comparison
- Performance metrics

---

# 🏗️ System Architecture

            Software Dataset
                   |
                   ↓
        Data Preprocessing Pipeline
                   |
                   ↓
          Feature Engineering
                   |
                   ↓
      Machine Learning Classifiers
                   |
      -----------------------------
      |            |              |
   XGBoost   Random Forest   Logistic Regression
      |
      ↓
  Best Model Selection
      |
      ↓
   SHAP Explainability
      |
      ↓
Streamlit Prediction Dashboard
      |
      ↓
    Deployment

---

# 🛠️ Tech Stack

## Programming Language

- Python

## Machine Learning

- Scikit-learn
- XGBoost
- Random Forest
- Logistic Regression

## Data Processing

- Pandas
- NumPy

## Visualization

- Matplotlib
- Plotly

## Explainable AI

- SHAP

## Framework

- Streamlit

## Development Tools

- Git
- GitHub
- Jupyter Notebook

---

# 📂 Project Structure


AI-Bug-Prediction-System/

│
├── dataset/
│ └── software_metrics.csv
│
├── models/
│ ├── trained_model.pkl
│ └── scaler.pkl
│
├── notebooks/
│ └── model_training.ipynb
│
├── app.py
├── requirements.txt
├── README.md
│
├── utils/
│ ├── preprocessing.py
│ └── prediction.py
│
└── assets/
└── screenshots/


---

# ⚡ Installation & Setup

## Clone Repository

```bash
git clone https://github.com/yourusername/AI-Bug-Prediction-System.git

cd AI-Bug-Prediction-System
Install Dependencies
pip install -r requirements.txt
Run Streamlit Application
streamlit run app.py

Application will run at:

http://localhost:8501
🚀 Deployment

The application was deployed as a production-ready Streamlit Machine Learning application.

Deployment process included:

✔ Training final ML model
✔ Saving model artifacts
✔ Creating prediction pipeline
✔ Integrating model with Streamlit
✔ Configuring dependencies
✔ Testing real-time predictions
✔ Publishing application online

🌟 Project Highlights

⭐ Complete Machine Learning lifecycle implementation
⭐ Real-world software defect prediction solution
⭐ Multiple algorithm comparison
⭐ Explainable AI integration
⭐ Interactive ML dashboard
⭐ Automated risk assessment
⭐ Data-driven testing prioritization

🔮 Future Enhancements
Integrate GitHub repository analysis
Analyze source code directly
Add deep learning-based prediction
Integrate CI/CD pipelines
Connect with Jira issue tracking
Real-time defect monitoring
👨‍💻 Author
Muhammad Annas Shoaib

Software Engineering Student

Interests:

Artificial Intelligence
Machine Learning
Full Stack Development
Software Engineering

⭐ If you find this project useful, consider giving it a star!
