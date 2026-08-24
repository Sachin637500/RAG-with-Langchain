from fastapi import FastAPI
from src.retriever import retrieve
from src.generator import generate_answer
from src.splitter import chucking
from src.vector_store import vect_store
from src.loader import loaders
from src.Embedding import ebed

app=FastAPI()

@app.get('/home')
def home(quer:str):
    contex=retrieve(quer)
    ans=generate_answer(quer,context=contex)
    return {'result':ans}
