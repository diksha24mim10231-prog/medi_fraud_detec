import streamlit as st
from data_loader import load_data, get_values
from model import detect_fraud

# page config
st.set_page_config(page_title="Medical Fraud Detection", layout="centered")

st.title("🏥 Medical Fraud Detection System")

# load dataset
data = load_data()

# get unique surgeries
surgeries = sorted(data['Surgery'].dropna().unique())

# UI inputs
user_surgery = st.selectbox("Select Surgery", surgeries)
user_bill = st.number_input("Enter Billed Amount", min_value=0.0)

# button
if st.button("Check Fraud"):
    
    cghs, state_avg = get_values(data, user_surgery, user_bill)
    
    if cghs is None:
        st.error("Surgery not found ❌")
    else:
        st.subheader("Auto-filled Values")
        st.write(f"CGHS Rate: {cghs}")
        st.write(f"State Average: {state_avg}")
        
        result = detect_fraud(user_bill, cghs, state_avg)
        
        st.subheader("Result")
        
        if "Fraud" in result:
            st.error(result)
        elif "Suspicious" in result:
            st.warning(result)
        else:
            st.success(result)