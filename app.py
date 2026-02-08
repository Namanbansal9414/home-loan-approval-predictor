import streamlit as st
import pandas as pd
import numpy as np
import joblib

# ===============================
# Load model artifacts
# ===============================
model = joblib.load("Logreg_Home_Loan_Approval.pkl")
scaler = joblib.load("scaler.pkl")
columns = joblib.load("columns.pkl")


# ===============================
# Streamlit UI
# ===============================
st.set_page_config(page_title="Home Loan Approval Predictor", layout="centered")

st.title("🏦 Home Loan Approval Prediction")
st.write("Fill the applicant details to check loan approval status.")

st.divider()

# ===============================
# User Inputs
# ===============================
gender = st.selectbox("Gender", ["Male", "Female"])
married = st.selectbox("Married", ["Yes", "No"])
dependents = st.selectbox("Dependents", ["0", "1", "2", "3"])
education = st.selectbox("Education", ["Graduate", "Not Graduate"])
self_employed = st.selectbox("Self Employed", ["Yes", "No"])

applicant_income = st.number_input("Applicant Income", min_value=0)
coapplicant_income = st.number_input("Coapplicant Income", min_value=0)
loan_amount = st.number_input("Loan Amount (in thousands)", min_value=0)
loan_amount_term = st.number_input("Loan Amount Term (months)", min_value=0)
credit_history = st.selectbox("Credit History", [1, 0])
property_area = st.selectbox("Property Area", ["Urban", "Semiurban", "Rural"])

# ===============================
# Create input dataframe
# ===============================
if st.button("🔍 Predict Loan Approval"):
    input_dict = {
        "ApplicantIncome": applicant_income,
        "CoapplicantIncome": coapplicant_income,
        "LoanAmount": loan_amount,
        "Loan_Amount_Term": loan_amount_term,
        "Credit_History": credit_history,
        "Gender_"+ gender: 1,
        "Married_"+ married: 1,
        "Dependents_"+ dependents: 1,
        "Education_" + education: 1,
        "Self_Employed_"+ self_employed: 1,
        "Property_Area_"+ property_area: 1,
    }

    input_df = pd.DataFrame([input_dict])

    for col in columns:
        if col not in input_df.columns:
            input_df[col] = 0
    input_df = input_df[columns]

    try:
        scaled_input = scaler.transform(input_df)
        prediction = model.predict(scaled_input)[0]
        probability = model.predict_proba(scaled_input)[0][1]

        st.divider()

        if prediction == 1:
            st.success("✅ Loan Approved")
        else:
            st.error("❌ Loan Not Approved")

        st.write(f"**Approval Probability:** `{probability:.2%}`")
    except Exception as e:
        st.error("Something went wrong during prediction.")
        st.exception(e)
