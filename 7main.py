
from fastapi import FastAPI

app = FastAPI()
@app.get("/create_user")
def create_user(Name : str ,Age: int , College: str , Semester:int ,Enroll:str, CGPA:int): 

    return {
        "message": "User Created",
        "data": {
            "Name": Name,
            "Age":Age,
            "College":College,
            "Semester" : Semester,
            "Enroll" : Enroll,
            "CGPA" : CGPA
        }
    }