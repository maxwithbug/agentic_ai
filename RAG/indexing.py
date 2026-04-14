from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
# from langchain_openai import OpenAIEmbeddings
from langchain_qdrant import QdrantVectorStore
from langchain_community.embeddings import HuggingFaceEmbeddings


pdf_path = Path(__file__).parent / "WebDesignNotes.pdf"
loader = PyPDFLoader(file_path=pdf_path)  # this fun given by langchain_community to load the file to py program 
docs = loader.load() #gives me every page by page docs 

print(docs[12])


# split the docs into smaller chunks
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size = 1000,
    chunk_overlap =400,
)

chunks=text_splitter.split_documents(documents=docs)


# vector embedding.    its a openai embedding model that will convert the text into vector form so that we can store it in vector database and perform similarity search on it.
# but its a paid model
# embedding_model = OpenAIEmbeddings(
#     model='text-embedding-3-large'
# )

embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# this is a bridge to connect the vector store with the documents and the embedding model. it will take the chunks of text and convert them into vectors using the embedding model and then store them in the vector store.
vector_store = QdrantVectorStore.from_documents(
    documents=chunks,
    embedding=embedding_model,
    url="http://localhost:6333",
    collection_name="Learning RAG",
)

print("Indexing completed successfully!")
