from pydantic import BaseModel,Field,computed_field
from typing import Annotated,Literal




class Patient(BaseModel):
    id:Annotated[str,Field(default="Unknown",max_length=50,description="ID of the patien₹₹t",examples=['P001'])]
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