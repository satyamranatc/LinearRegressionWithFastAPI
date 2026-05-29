from fastapi import FastAPI
from pydantic import BaseModel
import joblib


app = FastAPI()
myAi = joblib.load("model.pkl")


class StudentData(BaseModel):
    study_hours_per_day: float
    deep_work_sessions: float
    assignment_completion_rate: float
    attendance_percentage: float
    social_media_hours: float
    financial_stress: int
    career_goal: int
    
    
@app.post("/predict")
def predict(data: StudentData):
    res = myAi.predict([[data.study_hours_per_day, data.deep_work_sessions, data.assignment_completion_rate, data.attendance_percentage, data.social_media_hours, data.financial_stress, data.career_goal]])
    return {"final_exam_score": res[0]}