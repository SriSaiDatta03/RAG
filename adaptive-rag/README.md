# Agentic RAG with LangGraph 🚀

This project demonstrates how to build an **Agentic Retrieval-Augmented Generation (RAG)** system using **LangGraph**, combining adaptive retrieval strategies with dynamic reasoning chains for production-level applications.

It follows the guide from [Plain English AI](https://ai.plainenglish.io/building-agentic-rag-with-langgraph-mastering-adaptive-rag-for-production-c2c4578c836a) and extends it for practical, reproducible setup.

---

## 🧠 Overview

**Agentic RAG** combines:
- **Retrieval-Augmented Generation (RAG):** Fetching relevant external data for each query.
- **Agentic Control:** Letting the LLM decide *how* and *when* to use retrieved data.
- **LangGraph Integration:** Enables adaptive workflows and modular reasoning paths.

This setup is ideal for scalable knowledge retrieval pipelines and agent-driven decision-making.

---

## ⚙️ Setup Instructions

### 1. Clone the Repository
```bash
git clone https://github.com/<your-username>/agentic-rag-langgraph.git
cd agentic-rag-langgraph
```

2. Create a Virtual Environment
```bash
python -m venv .venv
source .venv/bin/activate   # On Windows: .venv\Scripts\activate
```

3. Install Dependencies
```bash
pip install -r requirements.txt
```

If you don’t have a requirements.txt, create one with:
```bash
pip freeze > requirements.txt
```

4. Add Your Environment Variables
Create a .env file with your API keys and configuration:
OPENAI_API_KEY=your_openai_api_key
LANGCHAIN_API_KEY=your_langchain_api_key

6. Run the Project
```bash
python main.py
```

