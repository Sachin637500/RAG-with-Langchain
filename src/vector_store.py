from langchain_chroma import Chroma
class vect_store:
    def __init__(self):
        pass
    def Vect(self,chuck,embeddings,name,location):
        vectore_store=Chroma.from_texts(
            texts=chuck,
            embedding=embeddings,
            collection_name=name,
            persist_directory=location
        )

