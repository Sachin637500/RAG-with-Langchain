from langchain_huggingface import HuggingFaceEmbeddings


class ebed:
    def hugging_face_embeding(self,model="sentence-transformers/all-MiniLM-L6-v2"):
        embeddings=HuggingFaceEmbeddings(
            model_name=model
        )
        return embeddings