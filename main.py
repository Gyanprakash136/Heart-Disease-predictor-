from fastapi import FastAPI
from fastapi.responses import JSONResponse
from pydantic import BaseModel,Field,computed_field
from typing import Annotated,Literal
import joblib
import pandas as pd

with open('models/model1.pkl','rb') as f:
    model = joblib.load(f)


def preprocess(data):
    sex_mapping = {'Male':1,'Female':0}
    Chest_mapping = {"typical_angina":1,"a_typical_angina":2,"non_anginal_pain":3,"asymptomatic":4}
    EKG_Mapping = {'normal':0,'Minor irregularity':1,'Thickened heart muscle detected':2}
    slope_of_st_mapping = {'Upsloping':1,'Flat':2,'Downsloping':3}
    
    return pd.DataFrame([{
    'Age':data.Age,
    'Sex':sex_mapping[data.Sex],
    'Chest pain type':  Chest_mapping[data.Chest_pain_type],
    'BP':data.BP,
    'Cholesterol':int(data.Cholesterol),
    'FBS over 120':data.FBS_over_120,
    'EKG results': EKG_Mapping[data.EKG_results],
    'Max HR':int(data.Max_HR),
    'Exercise angina':data.Exercise_angina,
    'ST depression': data.ST_depression,
    'Slope of ST':slope_of_st_mapping[data.Slope_of_ST],
    'Number of vessels fluro':data.Number_of_vessels_fluro,
    'Thallium':data.Thallium
    }])



app = FastAPI()

class Patient(BaseModel):
    id:Annotated[str,Field(default="Unknown",max_length=50,description="ID of the patient",examples=['P001'])]
    Name:Annotated[str,Field(default="Anonymous",max_length=60,description='Name of the patient')]
    Age:Annotated[int,Field(...,ge=0,lt=120,description="Age of the patient")]
    Sex:Annotated[Literal['Male','Female'],Field(...,description="Gender of the Patient")]
    Chest_pain_type:Annotated[Literal["typical_angina","a_typical_angina","non_anginal_pain","asymptomatic"],Field(...,description='chest pain type')]	
    BP:Annotated[int,Field(...,ge=0,description="Blood Pressure of the patient")]
    Cholesterol:Annotated[int,Field(...,ge=0,description='Cholestrol of the patient')]
    FBS_over_120:Annotated[bool,Field(...,description='FBS_over_120 , it must be either 1 or 0')]	
    EKG_results:Annotated[Literal['normal','Minor irregularity','Thickened heart muscle detected'],Field(...,description="0	Normal,1 Minor irregularity,2	Thickened heart muscle detected")]
    Max_HR:Annotated[int,Field(...,ge=0,description='Heart rate of the patient')]
    Exercise_angina:Annotated[bool,Field(...,description='exercise angina 1 for yes 0 or no')]	
    ST_depression:Annotated[float,Field(...,ge=0.0,description="ST_depression")]
    Slope_of_ST:Annotated[Literal['Upsloping','Flat','Downsloping'],Field(...,description=("slope of the ST segment during peak exercise of the patient"))]
    Number_of_vessels_fluro:Annotated[int,Field(...,ge=0,le=4,description="Number_of_vessels of the patient")]
    Thallium:Annotated[int,Field(...,ge=3,le=8,description="Thallium level of the patient")]

@app.post("/predict")
def predict_heart_disease(patient: Patient):
    # 1. Pass the 'patient' object into preprocessing
    input_df = preprocess(patient)
    
    # 2. Ensure model receives correct shape and feature names
    prediction = model.predict(input_df)[0]
    
    # 3. Return a clean JSON response
    return {
        "patient_id": patient.id,
        "prediction": int(prediction),
        "diagnosis": "Heart Disease" if prediction == 1 else "Normal"
    }

    
    
 