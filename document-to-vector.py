from pypdf import PdfReader

reader=PdfReader('document/unit-3.pdf')
print("Pages of document",reader.pages)