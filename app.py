from src.retriever import retrieve
from src.generator import generate_answer
from fastapi import FastAPI
app=FastAPI()
@app.post("/answer")
def answer(Query: str):
    context = retrieve(Query)
    answer = generate_answer(Query, context)
    return {
        "Answer of your question:": answer
    }