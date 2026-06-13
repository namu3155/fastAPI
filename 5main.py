from fastapi import FastAPI

app = FastAPI()

@app.get("/items")
def get_items(name : str = None , price: int =0): # only integer

    return {
        "name":name,
        "price": price
        }