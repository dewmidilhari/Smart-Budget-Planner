
# 💰 Smart Budget Planner
### An Agentic AI-Powered Personal Finance Management Application

Smart Budget Planner is an AI-powered application designed to help users manage their monthly finances through intelligent budgeting, expense tracking, and personalized financial guidance.

Built with Python and Streamlit, the application uses multiple AI agents and Retrieval-Augmented Generation (RAG) to provide a smarter financial management experience.

## 🌐 Live Demo

[![Open App](https://img.shields.io/badge/Streamlit-Live%20Demo-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://smart-budget-planner-6uaywukc2xrjsprh4rnzyo.streamlit.app/)

**GitHub Repository:**  
https://github.com/dewmidilhari/Smart-Budget-Planner

---

## ✨ Key Features

- **Monthly Budget Planner** – Creates monthly budgets using the 50/30/20 budgeting rule.
- **Expense Tracker** – Helps users record and monitor monthly expenses.
- **AI Financial Advisor** – Provides personalized financial suggestions.
- **Financial Q&A (RAG)** – Answers financial questions using information retrieved from a financial knowledge base.

## 🤖 AI Agents

The application uses multiple specialized agents:

| Agent | Responsibility |
|---|---|
| Budget Agent | Classifies user queries and identifies budgeting requests. |
| Calculator Agent | Calculates budget allocations for needs, wants, and savings. |
| Advisor Agent | Generates financial guidance using Groq Llama 3.3 70B. |
| RAG Agent | Retrieves relevant information from financial documents and generates answers. |

## 🧠 Agentic Design Patterns

- **Router Pattern** – Directs user requests to the appropriate agent.
- **Tool Use Pattern** – Uses tools to perform specific tasks.
- **Retrieval-Augmented Generation (RAG)** – Retrieves relevant financial information to improve responses.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Streamlit | User interface |
| LangChain | AI agent and RAG workflows |
| Groq | Large Language Model inference |
| Llama 3.3 70B | AI financial advice |
| HuggingFace Embeddings | Text embeddings |
| FAISS | Vector similarity search |

## 📂 Project Structure

```text
Smart-Budget-Planner/
│
├── agents/
├── data/
├── rag/
├── vectorstore/
│
├── app.py
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/dewmidilhari/Smart-Budget-Planner.git
```

### 2. Navigate to the Project Folder

```bash
cd Smart-Budget-Planner
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Add the required API credentials, such as your Groq API key, using Streamlit Secrets or a local `.env` file according to the application configuration.

Never upload API keys or passwords to GitHub.

### 5. Run the Application

```bash
streamlit run app.py
```

## 🔐 Security

- Keep API keys and credentials private.
- Use environment variables or Streamlit Secrets for sensitive configuration.
- Do not commit private credentials to the repository.

## ⚠️ Limitations

- Budget calculations are based on the 50/30/20 budgeting rule.
- Expense tracking supports basic expense categories.
- RAG responses depend on the available financial documents.
- AI-generated financial suggestions may not always be accurate.

## 🚀 Future Improvements

- Interactive financial analytics and visual reports.
- Advanced expense categorization.
- More personalized budgeting recommendations.
- Improved financial knowledge base.
- Additional AI-powered financial management features.

## 👩‍💻 Developer

**H. Dewmi Dilhari**

BSc (Hons) Information Technology Undergraduate  
Horizon Campus

- GitHub: [@dewmidilhari](https://github.com/dewmidilhari)
- LinkedIn: [LinkedIn Profile](https://www.linkedin.com/in/dewmi-dilhari-94b0322a2/)

---

⭐ If you find this project interesting, feel free to explore the repository!
