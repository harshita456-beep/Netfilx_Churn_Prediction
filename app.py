import streamlit as st
import pandas as pd
import joblib

# Load trained pipeline
model = joblib.load("churn_pipeline.pkl")

st.set_page_config(
    page_title="Netflix Churn Prediction",
    page_icon="🎬",
    layout="wide"
)

st.title("🎬 Netflix Customer Churn Prediction")
st.write("Enter customer details below to predict whether the customer is likely to churn.")

# --------------------------
# User Inputs
# --------------------------

age = st.slider("Age", 18, 80, 30)

gender = st.selectbox(
    "Gender",
    ["Male", "Female"]
)

subscription_type = st.selectbox(
    "Subscription Type",
    ["Basic", "Standard", "Premium"]
)

watch_hours = st.number_input(
    "Total Watch Hours",
    min_value=0.0,
    value=120.0
)

last_login_days = st.number_input(
    "Days Since Last Login",
    min_value=0,
    value=5
)

region = st.selectbox(
    "Region",
    ["North America", "Europe", "Asia", "South America", "Africa", "Australia"]
)

device = st.selectbox(
    "Primary Device",
    ["Mobile", "Laptop", "Tablet", "TV"]
)

monthly_fee = st.number_input(
    "Monthly Fee ($)",
    min_value=0.0,
    value=15.99
)

payment_method = st.selectbox(
    "Payment Method",
    ["Credit Card", "Debit Card", "PayPal", "UPI"]
)

number_of_profiles = st.slider(
    "Number of Profiles",
    1,
    5,
    2
)

avg_watch_time_per_day = st.number_input(
    "Average Watch Time Per Day (hrs)",
    min_value=0.0,
    value=2.5
)

favorite_genre = st.selectbox(
    "Favorite Genre",
    [
        "Action",
        "Comedy",
        "Drama",
        "Romance",
        "Sci-Fi",
        "Horror",
        "Documentary"
    ]
)

#prediction button

if st.button("Predict Churn"):

    input_df = pd.DataFrame({
        "age": [age],
        "gender": [gender],
        "subscription_type": [subscription_type],
        "watch_hours": [watch_hours],
        "last_login_days": [last_login_days],
        "region": [region],
        "device": [device],
        "monthly_fee": [monthly_fee],
        "payment_method": [payment_method],
        "number_of_profiles": [number_of_profiles],
        "avg_watch_time_per_day": [avg_watch_time_per_day],
        "favorite_genre": [favorite_genre]
    })

    prediction = model.predict(input_df)[0]

    probability = model.predict_proba(input_df)[0]

    if prediction == 1:
        st.error("⚠️ Customer is likely to churn.")
    else:
        st.success("✅ Customer is likely to stay.")

    st.write(f"**Probability of Staying:** {probability[0]:.2%}")
    st.write(f"**Probability of Churning:** {probability[1]:.2%}")