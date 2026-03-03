import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/predict"

st.title("Heart Disease predictor")
st.markdown("Enter your details:")


Age = st.number_input("Age",min_value=0,max_value=120,value=30)
Sex =  st.selectbox("gender",options=["Male","Female"])
Chest_pain_type = st.selectbox("chest pain type",options=["typical_angina","a_typical_angina","non_anginal_pain","asymptomatic"])
BP = st.number_input("Blood Pressure",value=119)
Cholesterol  = st.number_input("Cholesterol")
FBS_over_120 = st.selectbox("FBS over 120",options=[True,False])
EKG_results =  st.selectbox("EKG results",options=['normal','Minor irregularity','Thickened heart muscle detected'])
MAX_HR = st.number_input("MAX HR")
Exercise_angina = st.selectbox("Exercise Angina",options=[True,False])
ST_depression  = st.number_input("ST Depression",min_value=0.0,max_value=8.0)
Slope_of_ST = st.selectbox("Slope of ST",options=['Upsloping','Flat','Downsloping'])
Number_of_vessels_fluro= st.number_input("Number of vessels fluro",min_value=0,max_value=4,value=3)
Thallium = st.number_input("Thallium",min_value=3,max_value=8,value=3)

if st.button("Predict Heart Disease"):
    input_data ={
        "id": "P001",
        "Name": "Anonymous",
        "Age": int(Age),
        "Sex": Sex,
        "Chest_pain_type": Chest_pain_type,
        "BP": int(BP),
        "Cholesterol": int(Cholesterol),
        "FBS_over_120": FBS_over_120,
        "EKG_results": EKG_results,
        "Max_HR": int(MAX_HR) if MAX_HR else 0,
        "Exercise_angina": Exercise_angina,
        "ST_depression": float(ST_depression),
        "Slope_of_ST": Slope_of_ST,
        "Number_of_vessels_fluro": int(Number_of_vessels_fluro),
        "Thallium": int(Thallium) 
    }
    
    try:
        response = requests.post(API_URL,json=input_data)
        result = response.json()
        
        if response.status_code == 200:
            # API now returns the prediction fields at the top level
            diagnosis = result.get("diagnosis") or result.get("response", {}).get("diagnosis", "Unknown")
            st.success(f"Predicted Heart disease: **{diagnosis}**")
        else:
            st.error(f"API error: {response.status_code}")
            st.write(result)
    except requests.exceptions.ConnectionError:
        st.error("Could not connect to the FastAPI server. Make sure your backend is running")
        