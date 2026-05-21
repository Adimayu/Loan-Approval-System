import streamlit as st

# 1. Page Configuration
st.set_page_config(page_title="Loan Approval System", page_icon="🏦", layout="centered")

st.title("🏦 Automated Loan Approval System")
st.subheader("Real-Time Financial Risk Assessment Dashboard")
st.write("Enter the applicant's details below to evaluate default risk.")

st.markdown("---")

# 2. Updated Input Fields for Indian Context
age = st.number_input("Applicant Age", min_value=18, max_value=100, value=30, step=1)

# Changed from Annual Income ($) to Monthly Salary (₹)
monthly_salary = st.number_input("Monthly Salary (in ₹)", min_value=0, value=40000, step=5000)

requested_loan_amt = st.number_input("Requested Loan Amount (in ₹)", min_value=0, value=200000, step=10000)

# Changed from Slider to Manual Number Input for Indian CIBIL Score (300 to 900)
credit_score = st.number_input("Credit Score / CIBIL Score (300 - 900)", min_value=300, max_value=900, value=750, step=5)

st.markdown("---")

# 3. Updated Rule Evaluation Engine for Monthly Salary & CIBIL Score
if st.button("Evaluate Loan Application", type="primary"):
    st.info("Processing Profile Rules Validation...")
    
    # Calculate yearly income from monthly salary for banking risk check
    yearly_income = monthly_salary * 12
    
    # Banking Rules Check
    if credit_score < 650:
        st.error(f"❌ LOAN REJECTED: Low Credit Score ({credit_score}). Minimum 650 required.")
    elif requested_loan_amt > (yearly_income * 5):
        st.error("❌ LOAN REJECTED: Requested loan amount exceeds maximum multiplier risk limit.")
    elif requested_loan_amt > (yearly_income * 1.5):
        st.warning("⚠️ HIGH RISK PROFILE: Loan amount is very high compared to income. Special approval required.")
    else:
        st.success("✅ LOAN APPROVED: Low Risk Indian Retail Profile.")