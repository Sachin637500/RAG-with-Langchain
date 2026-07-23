from pypdf import PdfReader
import os
from langchain_text_splitters import RecursiveCharacterTextSplitter
#from nltk import word_tokenize,ne_chunk
#nltk.download("maxent_ne_chunker")
#nltk.download("maxent_ne_chunker_tab")
#nltk.download("words")
class Document_to_vector:
    def file_work(self,location):
        reader=PdfReader(location)
        text=""
        for i in reader.pages:
            text+=i.extract_text()
        # #langechain used
        splitter=RecursiveCharacterTextSplitter( chunk_size=500,chunk_overlap=100)
        chunks=splitter.split_text(text)
        for chunk in chunks:
            print(chunk)


