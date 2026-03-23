from fastapi import FastAPI
from fastapi.responses import JSONResponse
import pandas as pd
from schema.user_input import UserInput
from models.predict import model, model_version
from models.predict import predict_output
from schema.response import PredictionResponse

app = FastAPI()


# API endpoint for prediction

@app.get("/")
def home():
    return {"message": "Welcome to the Insurance Premium Prediction API. Use the /predict endpoint to get predictions."}

@app.get("/health")
def health_check():
    return {"status": "OK", "version": model_version, "model_loaded": model is not None}

@app.post("/predict")
def predict_premium(data: UserInput, response_model= PredictionResponse):

    user_input = {
                "bmi": data.bmi,
                "age_group": data.age_group,
                "lifestyle_risk": data.lifestyle_risk,
                "city_tier": data.city_tier,
                "income_lpa": data.income_lpa,
                "occupation": data.occupation,
            }

    try:
        prediction = predict_output(user_input)
        return JSONResponse(
            status_code=200, content={"predicted_premium_category": prediction}
        )

    except Exception as e:
        return JSONResponse(status_code=500, content={"error": str(e)})
