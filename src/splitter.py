from langchain_text_splitters import RecursiveCharacterTextSplitter

class chucking:
    def chunks(self,text,chunk_sizes=500,chunk_overlaps=100):
        splitter=RecursiveCharacterTextSplitter(
            chunk_size=chunk_sizes,
            chunk_overlap=chunk_overlaps
        )
        chunks=splitter.split_text(text)
        return chunks
