from dotenv import load_dotenv

load_dotenv()
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_groq import ChatGroq

# Load embedding model
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Load FAISS database
db = FAISS.load_local(
    "vectorstore",
    embeddings,
    allow_dangerous_deserialization=True
)

# Load Groq model
llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0
)

def get_answer(query):

    results = db.similarity_search_with_score(query, k=3)

    context = "\n\n".join(
        [doc.page_content for doc, score in results]
    )

    prompt = f"""
You are a Smart Budget Planner AI.

Answer ONLY using the information below.

Context:
{context}

Question:
{query}

If you cannot find the answer, say:
"I couldn't find enough information in the research documents."

At the end, give a short summary.
"""

    response = llm.invoke(prompt)

    return response.content, results