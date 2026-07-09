import joblib
import numpy as np

from fastapi import FastAPI
from fastapi import Depends

from sqlalchemy.orm import Session

from database import engine
from database import Base
from database import get_db

import models
import schemas
from pathlib import Path


from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For development. In production, replace "*" with your Streamlit app URL.
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

Base.metadata.create_all(bind=engine)


BASE_DIR = Path(__file__).resolve().parent

model = joblib.load(BASE_DIR / "model.pkl")
le = joblib.load(BASE_DIR / "label_encoder.pkl")


@app.get("/")
def home():

    return {"message": "House Price API Running"}


@app.post("/predict",
          response_model=schemas.PredictionResponse)

def predict(data: schemas.HouseInput,
            db: Session = Depends(get_db)):

    ocean = le.transform([data.ocean_proximity])[0]
    
    features = np.array([[
        data.housing_median_age,
        data.total_rooms,
        data.total_bedrooms,
        data.population,
        data.households,
        data.median_income,
        ocean
    ]])

    prediction = model.predict(features)[0]

    new_prediction = models.Prediction(

        housing_median_age=data.housing_median_age,

        total_rooms=data.total_rooms,

        total_bedrooms=data.total_bedrooms,

        population=data.population,

        households=data.households,

        median_income=data.median_income,

        ocean_proximity=data.ocean_proximity,

        predicted_price=float(prediction)

    )

    db.add(new_prediction)

    db.commit()

    db.refresh(new_prediction)

    return {
        "predicted_price": float(prediction)
    }