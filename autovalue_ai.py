import streamlit as st
import pandas as pd
import joblib

st.set_page_config(page_title="AutoValue AI", page_icon="🚗")
model = joblib.load("car_price_model.pkl")

st.markdown("""
<style>
.stApp {background: linear-gradient(135deg, #111827, #3b1d12);}
.block-container {max-width: 800px;}
.header, .result {
    padding: 20px; border-radius: 16px;
    text-align: center; color: white;
}
.header {background: linear-gradient(90deg, #f97316, #c2410c);}
.result {background: #166534; margin-top: 18px;}
.stButton button {width: 100%; height: 48px; font-weight: bold;}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="header">
<h1>🚗 AutoValue AI</h1>
<p>Used Car Price Prediction System</p>
</div>
""", unsafe_allow_html=True)

metric1, metric2 = st.columns(2)
metric1.metric("R² Score", "98.3%")
metric2.metric("Average Error", "$1,117.47")

left, right = st.columns(2)

with left:
    year = st.number_input("Manufacturing Year", 2000, 2026, 2022)
    kilometers = st.number_input("Kilometers Driven", 0, value=30000)
    engine = st.number_input("Engine Size (CC)", 500, 7000, 2000)
    horsepower = st.number_input("Horsepower", 40, 1000, 180)

with right:
    fuel_tank = st.number_input("Fuel Tank (Liters)", 20, 200, 55)
    mileage = st.number_input("Mileage (KM/L)", 1.0, 50.0, 17.5)
    seats = st.number_input("Seats", 2, 12, 5)
    owners = st.number_input("Previous Owners", 0, 10, 1)

car_age = 2026 - year
st.info(f"Vehicle Age: {car_age} years")

if st.button("Estimate Car Price"):
    car = pd.DataFrame([{
        "Year": year,
        "KilometersDriven": kilometers,
        "EngineCC": engine,
        "Horsepower": horsepower,
        "FuelTankLiters": fuel_tank,
        "MileageKMPL": mileage,
        "Seats": seats,
        "PreviousOwners": owners,
        "CarAge": car_age
    }])

    price = model.predict(car)[0]

    st.markdown(f"""
    <div class="result">
        <h3>Estimated Market Value</h3>
        <h1>${price:,.2f}</h1>
    </div>
    """, unsafe_allow_html=True)