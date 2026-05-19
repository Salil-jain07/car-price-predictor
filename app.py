import streamlit as st
import pickle
import pandas as pd

# Load trained model
rfmodel = pickle.load(open('rfmodel.pkl', 'rb'))



st.title("🚗 Used Car Price Prediction")
st.write("Enter car details below")

# Inputs
name = st.selectbox(
    "Car Brand",
    ['Maruti', 'Skoda', 'Honda', 'Hyundai', 'Toyota', 'Ford', 'Renault',
     'Mahindra', 'Tata', 'Chevrolet', 'Datsun', 'Jeep', 'Mercedes-Benz',
     'Mitsubishi', 'Audi', 'Volkswagen', 'BMW', 'Nissan', 'Lexus',
     'Jaguar', 'Land', 'MG', 'Volvo', 'Daewoo', 'Kia', 'Fiat', 'Force',
     'Ambassador', 'Ashok', 'Isuzu', 'Opel']
)

year = st.slider(
    "Select Manufacturing Year",
    min_value=1990,
    max_value=2025,
    value=2018
)

km_driven = st.number_input("Kilometers Driven", value=50000)

fuel = st.selectbox(
    "Fuel Type",
    ['Diesel', 'Petrol', 'LPG', 'CNG']
)

seller_type = st.selectbox(
    "Seller Type",
    ['Individual', 'Dealer', 'Trustmark Dealer']
)

transmission = st.selectbox(
    "Transmission",
    ['Manual', 'Automatic']
)

owner = st.selectbox(
    "Owner",
    ['First Owner', 'Second Owner', 'Third Owner',
     'Fourth & Above Owner', 'Test Drive Car']
)

mileage = st.number_input("Mileage", value=18.0)
engine = st.number_input("Engine", value=1200)
max_power = st.number_input("Max Power", value=90.0)
seats = st.number_input("Seats", value=5)

# Encoding maps
brand_map = {
    'Maruti':1, 'Skoda':2, 'Honda':3, 'Hyundai':4, 'Toyota':5, 'Ford':6,
    'Renault':7, 'Mahindra':8, 'Tata':9, 'Chevrolet':10, 'Datsun':11,
    'Jeep':12, 'Mercedes-Benz':13, 'Mitsubishi':14, 'Audi':15,
    'Volkswagen':16, 'BMW':17, 'Nissan':18, 'Lexus':19, 'Jaguar':20,
    'Land':21, 'MG':22, 'Volvo':23, 'Daewoo':24, 'Kia':25, 'Fiat':26,
    'Force':27, 'Ambassador':28, 'Ashok':29, 'Isuzu':30, 'Opel':31
}

fuel_map = {
    'Diesel':1,
    'Petrol':2,
    'LPG':3,
    'CNG':4
}

seller_map = {
    'Individual':1,
    'Dealer':2,
    'Trustmark Dealer':3
}

transmission_map = {
    'Manual':1,
    'Automatic':2
}

owner_map = {
    'First Owner':1,
    'Second Owner':2,
    'Third Owner':3,
    'Fourth & Above Owner':4,
    'Test Drive Car':5
}

if st.button("Predict Price"):

    input_df = pd.DataFrame([{
        'name': brand_map[name],
        'year': year,
        'km_driven': km_driven,
        'fuel': fuel_map[fuel],
        'seller_type': seller_map[seller_type],
        'transmission': transmission_map[transmission],
        'owner': owner_map[owner],
        'mileage': mileage,
        'engine': engine,
        'max_power': max_power,
        'seats': seats
    }])

    prediction = rfmodel.predict(input_df)[0]

    st.success(f"Predicted Car Price: ₹ {prediction:,.0f}")