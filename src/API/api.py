from fastapi import FastAPI,HTTPException
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from sklearn.metrics.pairwise import cosine_similarity
import os
import pandas as pd
import pickle
import numpy as np

app=FastAPI(title="Books recommender system (collaborative filtering)",version="1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # for local streamlit
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)



# BASE_DIR = "/app/src/Processed data" 

BASE_DIR = "../Processed data"       #need to change base dir when creating a docker file


MODEL_PATH=os.path.join(BASE_DIR,"model.pkl")  # it add '/' symbol 
PIVOT_PATH=os.path.join(BASE_DIR,"pivot.pkl")



with open(f"{BASE_DIR}/model.pkl","rb") as f:
    model = pickle.load(f)

with open(f"{BASE_DIR}/pivot.pkl","rb") as f:
    pivot = pickle.load(f)


@app.get("/api/v1/collaborative")
def recommend(book_name:str):
    book_id=np.where(pivot.index == book_name)[0][0]
    movie = pivot.iloc[book_id,:].values.reshape(1,-1)
    n_neighbour=6
    distance, suggested_index=model.kneighbors(movie,n_neighbour)

    response_list=[]
    for i in suggested_index[0]:
        response_list.append(pivot.index[i])

    return JSONResponse(status_code=200,
                            content={
                                "message":"Request successful",
                                "data":response_list[1:]
                            })
