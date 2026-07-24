# 💰 Smart Budget Planner

## Project Description

Smart Budget Planner is an Agentic AI application that helps users manage their monthly finances.

The system can:
- Create a budget using the 50/30/20 rule
- Track monthly expenses
- Provide AI financial advice
- Answer financial questions using a RAG knowledge base

---

## Features

- Monthly Budget Planner
- Expense Tracker
- AI Financial Advisor
- Financial Question Answering (RAG)

---

## AI Agents

### Budget Agent
Classifies the user's query.

### Calculator Agent
Calculates Needs (50%), Wants (30%), and Savings (20%).

### Advisor Agent
Generates financial advice using Groq Llama 3.3 70B.

### RAG Agent
Retrieves information from financial documents and answers user questions.

---

## Agentic Design Patterns

- Router Pattern
- Tool Use Pattern
- Retrieval-Augmented Generation (RAG)

---

## Technologies

- Python
- Streamlit
- LangChain
- Groq
- HuggingFace Embeddings
- FAISS

---

## Project Structure

```
Smart-Budget-Planner
│
├── agents/
├── data/
├── rag/
├── vectorstore/
├── app.py
├── requirements.txt
└── README.md
```

---

## Installation

```bash
pip install -r requirements.txt

streamlit run app.py
```

---

## GitHub Repository

https://github.com/dewmidilhari/Smart-Budget-Planner

---

## Streamlit Demo

(Add your Streamlit Cloud link here)

---

## Limitations

- Uses the 50/30/20 budgeting rule.
- Expense tracking is limited to basic categories.
- RAG answers depend on the uploaded documents.