from pypdf import PdfReader

class loaders:
    def load(self,location):
        text=""
        reader=PdfReader(location)
        for page in reader.pages:
            text+=page.extract_text()+ "\n"
        return text
