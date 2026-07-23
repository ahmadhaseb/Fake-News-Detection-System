from fastapi import FastAPI
from pydantic import BaseModel
import joblib


#load Save Model
model = joblib.load("fake_news_predictor.pkl")
vectorizer = joblib.load("vectorizer.pkl")


#Create Fast API
app = FastAPI(title='Fake News Detection API',
              description='Machine Learning API using Passive Aggressive Classifier',
              version='1.0'
              )

#Request Body
class NewsRequest(BaseModel):
    news:str

#Home Route
@app.get("/")
def home():
    return {"message": "API is running"}

#Prediction Route
@app.post('/predict')
def predict(data:NewsRequest):
    #Covert Text into TF-IDF Vector
    vector = vectorizer.transform([data.news])

    #PRedict
    prediction = model.predict(vector)[0]

    #Convert Label into readable Text
    if prediction == 1:
        result="Real News"
    else:
        result = "Fake News"


    return {
        "prediction":result
    }