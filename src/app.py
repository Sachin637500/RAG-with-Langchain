from vector_store import vect_store
from Embedding import ebed
from loader import loaders
from splitter import chucking
print("step-1")


#loader class function call

ld=loaders()
text=ld.load('PDF path')   #set your pdf path which you want to ask question the run one time
print("step-2")

#chunking it take by default 500, 100
splite=chucking()
chunks=splite.chunks(text)
print(text)
print(chunks)

#Applying embending to chunckings

ebd=ebed()
embeddings=ebd.hugging_face_embeding(model="sentence-transformers/all-MiniLM-L6-v2")

#Storing vectors after embedding
#location=./chroma_db
#name=unite-3
stor=vect_store()
stor.Vect(chuck=chunks,embeddings=embeddings,name="Lname",location="L-store of vector data")

#Lname you can puth any name but in retriever.py  line no 9 same name also puth there
#L-store of vector data any location but make sure same location in retrival also in line No11




