from fastapi import FastAPI
from src.retriever import retrieve
from src.generator import generate_answer
from src.splitter import chucking
from src.vector_store import vect_store
from src.loader import loaders
from src.Embedding import ebed
from pydantic import BaseModel

app=FastAPI()
class application(BaseModel):
    query:str



@app.get('/home')
def home(data:application):
    contex=retrieve(data.query)
    ans=generate_answer(data.query,context=contex)
    return {'result':ans}
