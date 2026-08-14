from vector_store import vect_store
from Embedding import ebed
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

#Applying embending to chunckings

ebd=ebed()
embeddings=ebd.hugging_face_embeding()

#Storing vectors after embedding
#location=./chroma_db
#name=unite-3
stor=vect_store()
stor.Vect(chuck=chunks,embeddings=embeddings,name="Unite-3",location="./chroma_db")


query=input("Enter your query to search:")
user_embedingss=embeddings.embed_query(query)



