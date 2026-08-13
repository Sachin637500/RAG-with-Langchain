from langchain_huggingface import HuggingFaceEmbeddings


class ebed:
    def hugging_face_embeding(self):
        embeddings=HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )
        return embeddings