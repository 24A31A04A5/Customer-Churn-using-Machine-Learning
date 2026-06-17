<p align="center">
  <img src="assets/banner.png" alt="Customer Churn Prediction Banner">
</p>

# Customer Churn Prediction using Machine Learning
![Python](https://img.shields.io/badge/Python-3.13-blue?logo=python)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-ML-orange?logo=scikitlearn)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-black?logo=pandas)
![NumPy](https://img.shields.io/badge/NumPy-Numerical-blue?logo=numpy)
![License](https://img.shields.io/badge/License-MIT-green)


# Customer Churn Prediction using Machine Learning
## 📖 Project Overview

Customer churn refers to customers who stop using a company's products or services. Predicting customer churn helps businesses identify customers who are likely to leave so they can take preventive actions to improve customer retention.

In this project, I developed a machine learning model that predicts whether a customer is likely to churn based on factors such as age, subscription type, monthly charges, tenure, support tickets, satisfaction score, usage hours, payment method, and a business-driven risk score.

The project includes realistic synthetic data generation, data preprocessing, exploratory data analysis (EDA), feature engineering, and the implementation of multiple machine learning models including Logistic Regression, Decision Tree, and Random Forest. After comparing the models, Random Forest achieved the best performance with an accuracy of **92.33%** and was selected as the final prediction model.

This project demonstrates the complete end-to-end machine learning workflow, from data generation and analysis to model development, evaluation, and customer churn prediction.

## 🎯 Project Objectives

* Develop a machine learning model to predict customer churn accurately.
* Create a realistic synthetic dataset with no missing values or duplicate records.
* Perform data preprocessing, feature engineering, and exploratory data analysis (EDA).
* Compare multiple machine learning models, including Logistic Regression, Decision Tree, and Random Forest, to identify the best-performing model.
* Build an interactive customer churn prediction system using the trained Random Forest model.

## 📊 Dataset Information

* **Dataset Type:** Synthetic customer dataset
* **Number of Records:** 3,000 customers
* **Input Features:** 13
* **Target Variable:** Churn (Yes / No)

### Features Used

* Age
* Gender
* Monthly Charges
* Tenure (Months)
* Support Tickets
* Satisfaction Score
* Usage Hours Per Week
* Risk Score
* Subscription Type (Enterprise, Premium)
* Payment Method (Debit Card, Net Banking, UPI)

### Data Quality

* No missing values
* No duplicate records
* CustomerID removed before model training
* Categorical features encoded using one-hot encoding

## 🛠️ Technologies Used

### Programming Language

* Python

### Libraries

* Pandas
* NumPy
* Matplotlib
* Seaborn
* Scikit-learn (Machine Learning)
* Joblib

### Development Environment

* Visual Studio Code (VS Code)
* Jupyter Notebook (Python Kernel)

## 🤖 Machine Learning Models

Three machine learning algorithms were trained and evaluated for customer churn prediction:

* **Logistic Regression** – Used as a baseline classification model.
* **Decision Tree** – Captures non-linear relationships but is more prone to overfitting.
* **Random Forest** – Selected as the final model because it achieved the best overall performance. It combines the predictions of multiple decision trees using majority voting, resulting in better accuracy, improved generalization, and reduced overfitting. It also provides feature importance, which helps identify the key factors influencing customer churn.

## 📈 Model Performance

The performance of three machine learning models was evaluated on the customer churn dataset.

| Model               |     Accuracy |
| ------------------- | -----------: |
| Logistic Regression |   **91.50%** |
| Decision Tree       |   **90.17%** |
| Random Forest       | **92.33%** ✅ |

### Final Model Selection

Random Forest was selected as the final model because it achieved the highest overall performance. It reduced overfitting by combining the predictions of multiple decision trees, provided feature importance for better model interpretation, and achieved the best balance of accuracy, precision, recall, and F1-score.

## 📸 Exploratory Data Analysis (EDA)

### Customer Churn Distribution

![Customer Churn Distribution](screenshots/churn_distribution.png)

---

### Subscription Type vs Churn

![Subscription Type vs Churn](screenshots/subscription_vs_churn.png)

---

### Feature Importance

![Feature Importance](screenshots/feature_importance.png)

---

### Correlation Heatmap

![Correlation Heatmap](screenshots/correlation_heatmap.png)

---

## 🧠 Feature Importance

The Random Forest model identified the following features as the most important for predicting customer churn:

1. Risk Score
2. Usage Hours Per Week
3. Monthly Charges
4. Satisfaction Score
5. Support Tickets

These features have the greatest influence on customer churn prediction.

---

## 🖥️ Customer Churn Prediction System

The project includes an interactive prediction system that accepts customer information as input and predicts whether the customer is likely to churn or stay.

### Input Features

* Age
* Gender
* Monthly Charges
* Tenure
* Support Tickets
* Satisfaction Score
* Usage Hours Per Week
* Subscription Type
* Payment Method

### Output

* Customer Likely to Stay
* Customer Likely to Churn

---

## 📂 Project Structure

```text
Customer-Churn-Prediction/
│
├── assets/
├── data/
├── models/
├── notebooks/
├── screenshots/
├── src/
├── README.md
└── requirements.txt
```

---

## 🚀 Installation

1. Clone the repository.
2. Install the required libraries.

```bash
pip install -r requirements.txt
```

3. Open the Jupyter Notebook.

```bash
jupyter notebook
```

4. Run the notebook to train the model or use the saved model for prediction.

---

## 🔮 Future Improvements

* Deploy the model using Streamlit.
* Train on a real-world customer churn dataset.
* Improve prediction accuracy using advanced ensemble models such as XGBoost.
* Add probability scores for churn prediction.

---

## 👨‍💻 Author

**Kishore Sai Chintala**

B.Tech – Electronics and Communication Engineering

at Pragati Engineering College , Surampalem , East Godavari , Andhrapradesh

Machine Learning | Data Analytics | Python Developer

---

## ⭐ If you found this project useful, consider giving it a star on GitHub.
