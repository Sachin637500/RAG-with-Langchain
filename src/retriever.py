from langchain_chroma import Chroma
from Embedding import ebed

embeddings = ebed.hugging_face_embeding(
    "sentence-transformers/all-MiniLM-L6-v2"
)

vector_store = Chroma(
    collection_name="Unite-3",
    embedding_function=embeddings,
    persist_directory="./chroma_db"
)

query = input("Enter your query: ")

result = vector_store.similarity_search(
    query=query,
    k=3
)

for i, document in enumerate(result):
    print(f"\n--- Result {i+1} ---")
    print("Document:", document.page_content)
    print("Metadata:", document.metadata)