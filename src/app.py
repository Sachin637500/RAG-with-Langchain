from vector_store import vect_store
from loader import loaders
from splitter import chucking


#loader class function call

ld=loaders()
text=ld.load("document/unit-3.pdf")

#chunking it take by default 500, 100
splite=chucking()
chunks=splite.chunks(text)
