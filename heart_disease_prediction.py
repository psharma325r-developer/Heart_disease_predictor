import streamlit as st
import pandas as pd
import pickle

# Load trained pipeline only
pipe1_dtc = pickle.load(open('pipe1_dtc.pkl','rb'))

st.title("Heart Disease Predictor")
st.write("This app predicts heart disease based on patient details")

# Collect input
age = st.number_input("Age",20,100,45)
sex = st.selectbox("Sex",["Male","Female"])
chest_pain = st.selectbox("Chest pain",[0,1,2,3])
resting_blood_pressure = st.number_input("Resting_blood_pressure (mm Hg)",50,250,120)
cholesterol = st.number_input("Cholesterol (mg/dL)",100,700,200)
resting_ECG = st.selectbox("Resting_ECG results",[0,1,2])
maximum_heart_rate = st.number_input("Maximum heart rate",50,250,150)
exercise_induced_angina = st.selectbox("Exercise_induced_angina",[0,1])
st_depression = st.number_input("ST_depression",0.0,10.0,1.0)
slope_of_ST = st.selectbox("ST Slope",[0,1,2])
number_of_major_vessels = st.selectbox("Major vessels",[0,1,2,3,4])
thalassemia = st.selectbox("Thalassemia",[0,1,2,3])

Sex = 1 if sex == 'Male' else 0

# Create DataFrame
input_df = pd.DataFrame({
    'Age':[age],
    'Sex':[Sex],
    'Chest_pain':[chest_pain],
    'Resting_blood_pressure':[resting_blood_pressure],
    'Cholesterol':[cholesterol],
    'Resting_ECG':[resting_ECG],
    'Maximum_heart_rate':[maximum_heart_rate],
    'Exercise_induced_angina':[exercise_induced_angina],
    'ST_depression':[st_depression],
    'Slope_of_ST':[slope_of_ST],
    'Number_of_major_vessels':[number_of_major_vessels],
    'Thalassemia':[thalassemia]
})

# Prediction
if st.button("Predict Heart Disease"):
    prediction = pipe1_dtc.predict(input_df)[0]
    if prediction == 1:
        st.error("⚠️ High risk of heart disease")
    else:
        st.success("✅ No sign of heart disease")
