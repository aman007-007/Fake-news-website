from flask import Blueprint
import joblib 
import warnings
def model(data):
    warnings.filterwarnings("ignore")
    new_file = open("news.pkl", "rb")
    model = joblib.load(new_file)
    file=open("cv.pkl", "rb")
    loaded_cv = joblib.load(file)
    data=[data]
    text=loaded_cv.transform(data)
    prediction=model.predict(text)
    return prediction