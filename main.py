from fastapi import FastAPI
app = FastAPI()
@app.get("/")
def home():
    return {"message": "Welcome Home"}

@app.get("/about")
def about():
    return {"message": "This WEbsite  is about E-Commerence"}

@app.get("/Contact")
def Contact():
    return {"message": "You can contact us on Instagram"}

@app.get("/details")
def details():
    return {"message": "We provide you home service"}