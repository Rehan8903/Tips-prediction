 We help restaurant managers allocate waiters more effectively and understand factors that influence tips.

 # 🍽️ Restaurant Tip Prediction & Staff Optimization System

## 📌 Problem Statement

Restaurants often struggle to optimize waiter allocation and staffing decisions due to uncertainty in customer tipping behavior. This project uses data science and machine learning to predict customer tip amounts and convert those predictions into actionable staffing decisions.

---

## 🎯 Business Objective

The goal of this project is not just to predict tips, but to:

* Identify high-value customer segments
* Optimize waiter assignment across shifts
* Improve customer service quality
* Increase overall tip revenue efficiency

---

## 📊 Dataset Overview

The dataset contains restaurant transaction-level data including:

* Total bill amount
* Tip amount
* Customer gender
* Smoking status
* Day of week
* Meal time (Lunch/Dinner)
* Group size

---

## 🧠 Approach

### 1. Exploratory Data Analysis (EDA)

* Identified tipping patterns across days, time, and group sizes
* Found that Sunday dinners and large groups generate the highest tips

### 2. Feature Engineering

* Created tip percentage feature
* Engineered business features such as:

  * Bill per person
  * Weekend indicator
  * Dinner indicator

### 3. Machine Learning Models

Two models were evaluated:

* Linear Regression (baseline)
* Random Forest Regressor (improved performance)

### 4. Model Performance

| Model             | MAE  | R² Score |
| ----------------- | ---- | -------- |
| Linear Regression | 0.35 | 0.81     |
| Random Forest     | 0.22 | 0.85     |

---

## 🏆 Key Findings

* Sunday and Dinner shifts generate the highest tipping revenue
* Larger groups (4–6 people) are high-value customers
* Random Forest significantly improves prediction accuracy
* Smoking status shows correlation but is not a strong causal driver after controlling for bill size

---

## ⚙️ Business Impact

This system enables restaurant managers to:

* Assign senior waiters to high-value tables
* Optimize staffing during peak revenue periods
* Improve customer satisfaction through better service allocation
* Increase total tip revenue efficiency

Estimated improvement per table:

> ~$0.13 reduction in prediction error using advanced model

---

## 📈 Decision System Output

The final system categorizes tables into:

* High Value → Senior Waiter
* Medium Value → Mid-level Waiter
* Low Value → Junior Waiter

This ensures optimal allocation of human resources.

---

## 🚀 How to Run

```bash
git clone <repo_url>
cd tips_prediction_project

pip install -r requirements.txt
```

Run notebooks in order:

1. 03_feature_engineering.ipynb
2. 04_model_diagnosis.ipynb

---

## 🧩 Tech Stack

* Python
* Pandas
* Scikit-learn
* SQLite (SQL analysis)
* Matplotlib

---

## 📌 Final Thought

This project demonstrates how machine learning can move beyond prediction into **real business decision-making systems** that directly improve operational efficiency in restaurants.
