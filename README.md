# Customer Churn Prediction Using Machine Learning

Author: Ogbu Paschal
Project Type: Machine Learning | Classification | Predictive Analytics
Programming Language: Python

# 1. Project Overview

Customer churn occurs when customers stop using a company's products or services. It is a major challenge for businesses because losing customers can result in reduced revenue and increased customer acquisition costs.

This project uses Machine Learning to predict whether a telecom customer is likely to leave or continue using a service.

The project explores two classification algorithms: Logistic Regression and Random Forest. A Streamlit web application allows users to enter customer information and receive a churn prediction.

# 2. Project Objectives

- Analyze customer information to understand churn patterns.
- Perform data preprocessing and exploratory data analysis.
- Develop machine learning models for customer churn prediction.
- Compare Logistic Regression and Random Forest.
- Save trained models for future predictions.
- Build an interactive Streamlit application.
- Demonstrate how predictive analytics can support customer retention strategies.

# 3. Technologies and Tools

Technology| Purpose
Python| Programming language
Pandas| Data manipulation
NumPy| Numerical computing
Scikit-learn| Machine Learning
Matplotlib| Data visualization
Seaborn| Statistical visualization
Joblib| Model serialization
Streamlit| Web application development
Jupyter Notebook| Model development and experimentation

# 4. Machine Learning Models

This project explores two classification algorithms:

Logistic Regression

- Used as a classification algorithm.
- Estimates the likelihood of customer churn.
- Provides a baseline for model comparison.

Random Forest Classifier

- Uses multiple decision trees to generate predictions.
- Captures relationships between customer characteristics.
- Used by the Streamlit application for customer predictions.

# 5. Features of the Application

The interactive Streamlit application allows users to:

- Enter customer demographic information.
- Provide subscription and contract details.
- Enter tenure and billing information.
- Select internet and payment services.
- Predict whether a customer is likely to churn.
- View an understandable prediction result.

# 6. Project Structure

customer-churn-prediction/
│
├── telecoms_customer_churn.ipynb
│
├── churn_app.py
│
├── logistic_churn_model.pk1
│
├── random_forest_churn_model.pk1
│
├── requirements.txt
│
├── README.md
│
└── LICENSE

# 7. Installation and Setup

Clone the repository:

git clone https://github.com/progressive-paschal/Customer-Churn-Prediction.git

Navigate into the project directory:

cd customer-churn-prediction

Install the required libraries:

pip install -r requirements.txt

Run the Streamlit application:

streamlit run churn_app.py

The application will open in your browser.

# 8. Business Applications

Customer churn prediction can help businesses:

- Identify customers who may discontinue their services.
- Develop targeted customer retention strategies.
- Improve customer satisfaction.
- Understand customer behaviour.
- Reduce customer loss.
- Support data-driven business decisions.

# 9. Future Improvements

- Hyperparameter tuning and model optimization.
- Improved model evaluation and comparison.
- Confusion matrix and ROC curve visualization.
- Feature importance analysis.
- Churn probability estimation.
- Improved interactive dashboard.
- Deployment and continuous model improvement.

# 10. Author

Ogbu Paschal

Biochemistry Graduate | AI & Machine Learning Enthusiast

GitHub: https://github.com/progressive-paschal

Project Repository: https://github.com/progressive-paschal/Customer-Churn-Prediction

---

This project demonstrates practical applications of Python, Machine Learning, predictive analytics, and Streamlit in solving business problems.
