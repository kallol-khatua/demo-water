from typing import Any

from fastapi import FastAPI, status
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel


class Data(BaseModel):
    data: Any


app = FastAPI(title="Water Quality API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/", status_code=status.HTTP_200_OK)
def hello():
    return {"success": True}

@app.post("/data", status_code=status.HTTP_201_CREATED)
def create_reading(body: Data):
    print(body.data)
    print(type(body.data))
    
    for k in body.data.keys():
        print(f"{k}", body.data.get(k))
        
    return {"success": True}