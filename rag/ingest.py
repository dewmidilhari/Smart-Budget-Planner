from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

DATA_PATH = Path("data")

pdf_files = list(DATA_PATH.rglob("*.pdf"))

print(f"Loading {len(pdf_files)} PDFs...")

documents = []

for pdf in pdf_files:
    try:
        loader = PyPDFLoader(str(pdf))
        docs = loader.load()

        for d in docs:
            d.metadata["source"] = str(pdf)

        documents.extend(docs)
        print(f"Loaded: {pdf.name}")
    except Exception as e:
        print(f"Error loading {pdf}: {e}")

print(f"\nTotal Pages: {len(documents)}")

splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)

chunks = splitter.split_documents(documents)

print(f"Total Chunks: {len(chunks)}")

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

db = FAISS.from_documents(chunks, embeddings)

db.save_local("vectorstore")

print("\nVector Store Saved Successfully!")