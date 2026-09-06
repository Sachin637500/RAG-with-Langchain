from langchain_chroma import Chroma
from src.Embedding import ebed

embeddings = ebed.hugging_face_embeding(
    "sentence-transformers/all-MiniLM-L6-v2"
)

vector_store = Chroma(
    collection_name="Lname",
    embedding_function=embeddings,
    persist_directory="L-store of vector data"
)


def retrieve(query):

    results = vector_store.similarity_search(
        query=query,
        k=3
    )

    context = "\n\n".join(
        document.page_content
        for document in results
    )

    return context