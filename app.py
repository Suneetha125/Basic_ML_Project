import streamlit as st
import pickle

# Load the trained model
model = pickle.load(open("model.pkl", "rb"))

# Load the scaler
scaler = pickle.load(open("scaler.pkl", "rb"))


# Title
st.title("🎓 Student Placement Predictor")

st.write("Enter the student's CGPA and IQ to predict placement.")


# Take input from user
cgpa = st.number_input(
    "Enter CGPA",
    min_value=0.0,
    max_value=10.0,
    value=7.0
)

iq = st.number_input(
    "Enter IQ",
    min_value=0,
    max_value=200,
    value=100
)


# Prediction button
if st.button("Predict"):

    # Create input
    input_data = [[cgpa, iq]]

    # Scale the input using the SAME scaler
    input_scaled = scaler.transform(input_data)

    # Make prediction
    prediction = model.predict(input_scaled)

    # Display result
    if prediction[0] == 1:
        st.success("🎉 Student is likely to be Placed!")
    else:
        st.error("❌ Student is likely to be Not Placed.")