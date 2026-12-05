import joblib
import pandas as pd
import streamlit as st



# 1. page title and introduction
st.title("Telecom Customer Churn Prediction")
st.write(
    "Enter the customers details below to estimate the probability"
    "that they will leave the business.")

# 2. load saved Random Forest model
model = joblib.load("random_forest_churn_model.pkl")


# 3. Collect customer information
with st.form("customer_details"):
    
    #3a. customer profile
    st.subheader("Customer profile")
    
    gender = st.selectbox("Gender", ["Female", "Male"])
    senior_citizen = st.selectbox("Senior citizen", [0, 1])
    partner = st.selectbox("Has a partner?", ["Yes", "No"])
    dependents = st.selectbox("Has dependents?", ["Yes", "No"])
    tenure = st.number_input(
        "Tenure (months)",
        min_value=0,
        max_value=72,
        value=12
    )
    
    # 3b. phone and internet services
    st.subheader("Phone and Internet Services")
    
    phone_service = st.selectbox("Phone service", ["Yes", "No" ])
    multiple_lines = st.selectbox(
        "Multiple lines",
        ["No", "Yes", "No phone service"]
    )
    internet_service = st.selectbox(
        "Internet service",
        ["DSL", "Fiber optic", "No"]
    )
    
    
    # 3c. optional internet services
    st.subheader("Additional Service")
    
    online_security = st.selectbox(
        "Online security",
        ["No", "Yes", "No internet service"]
    )
    online_backup = st.selectbox(
        "Online backup",
        ["No", "Yes", "No internet services"]
    )
    device_protection = st.selectbox(
        "Device protection",
        ["No", "Yes", "No internet service"]
    )
    tech_support = st.selectbox(
        "Tech support",
        ["No", "Yes", "No internet service"]
    )
    streaming_tv = st.selectbox(
        "Streaming TV",
        ["No", "Yes", "No internet service"]
    )
    streaming_movies = st.selectbox(
        "Streaming movies",
        ["No", "Yes", "No internet service"]
    )
    
    # 3d. contract and billing
    st.subheader("Contract and Billing")
    
    contract = st.selectbox(
        "Contract type",
        ["Month-to-month", "One year", "Two year"]
    )
    paperless_billing = st.selectbox(
        "Paperless billing",
        ["Yes", "No"]
    )
    payment_method = st.selectbox(
        "Payment method",
        [
            "Electronic check",
            "Mailed check",
            "Bank transfer (automatic)",
            "Credit card (automatic)"
        ]
    )
    
    # 3e. charges
    st.subheader("Customer Charges")
    
    monthly_charges = st.number_input(
        "Monthly charges",
        min_value=0.0,
        value=70.0,
        step=1.0
    )
    total_charges = st.number_input(
        "Total charges",
        min_value=0.0,
        value=840.0,
        step=1.0
    )
    
    submitted = st.form_submit_button("Predict Churn")
    
    
# 4. prepare the entered information for the model
if submitted:
    customer = pd.DataFrame([{
        "gender": gender,
        "SeniorCitizen": senior_citizen,
        "Partner": partner,
        "Dependents": dependents,
        "tenure": tenure,
        "PhoneService": phone_service,
        "MultipleLines": multiple_lines,
        "InternetService": internet_service,
        "OnlineSecurity": online_security,
        "OnlineBackup": online_backup,
        "DeviceProtection": device_protection,
        "TechSupport": tech_support,
        "StreamingTV": streaming_tv,
        "StreamingMovies": streaming_movies,
        "Contract": contract,
        "PaperlessBilling": paperless_billing,
        "PaymentMethod": payment_method,
        "MonthlyCharges": monthly_charges,
        "TotalCharges": total_charges
    }])
    
    # 5. Generate the prediction and churn probability
    churn_probability = model.predict_proba(customer)[0][1]
    
    
    # 6. Display the prediction
    st.subheader("Prediction Result")
    
    if churn_probability >= 0.5:
        st.warning(
            f"Likely to leave - churn probability: {churn_probability:.1%}"
        )
    else:
        st.success(
            f"Likely to stay - churn probability: {churn_probability:.1%}"
        )