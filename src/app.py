from vector_store import vect_store
from loader import loaders
from splitter import chucking
print("step-1")


#loader class function call

ld=loaders()
text=ld.load('D:/RAG-Langchain/document/unit-3.pdf')
print("step-2")

#chunking it take by default 500, 100
splite=chucking()
chunks=splite.chunks(text)
print(text)
print(chunks)
