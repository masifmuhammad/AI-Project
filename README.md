# 🤖 LangAI Agent: Intelligent RAG & Search Assistant

A powerful, state-of-the-art AI assistant built with **LangGraph**, **Groq**, and **Streamlit**. This project features a robust backend architecture using FastAPI and a dynamic, user-friendly frontend.

## ✨ Features

- **🚀 Extreme Performance**: Powered by Groq's Llama 3 models for near-instant responses.
- **🔍 Real-time Web Search**: Integrated with Tavily for up-to-the-minute information.
- **🧠 Persistent Memory**: Uses MongoDB as a checkpointer to remember conversation history across sessions.
- **🎨 Modern UI**: Sleek Streamlit interface with customizable system behaviors.
- **🏗️ Scalable Architecture**: Separated backend (FastAPI) and frontend for enterprise-grade deployment.

---

## 🛠️ Technology Stack

- **Core Framework**: LangGraph, LangChain
- **LLM Provider**: Groq (Llama 3.3-70B, Llama 3.1-8B)
- **Backend API**: FastAPI, Uvicorn
- **Frontend UI**: Streamlit
- **Database**: MongoDB (for session memory)
- **Search Tool**: Tavily API

---

## 🚀 Getting Started

### 1. Prerequisites
- Python 3.9+
- Pipenv (recommended)
- MongoDB instance (local or Atlas)

### 2. Environment Setup
Create a `.env` file in the `backend` directory:
```env
GROQ_API_KEY=your_groq_key
TAVILY_API_KEY=your_tavily_key
MONGO_URI=mongodb://localhost:27017
```

### 3. Installation & Execution

#### Backend
```bash
cd backend
pipenv install
pipenv run python main.py
```

#### Frontend
```bash
cd frontend
pip install streamlit requests
streamlit run app.py
```

---

## 📂 Project Structure

```bash
├── backend/
│   ├── main.py         # FastAPI application & endpoints
│   ├── ai_agent.py     # LangGraph agent logic & tools
│   ├── Pipfile         # Dependencies
│   └── .env            # Environment variables (ignored)
├── frontend/
│   └── app.py          # Streamlit UI
└── .gitignore          # Git exclusion rules
```

---

## 🛡️ License
Distrubuted under the MIT License. See `LICENSE` for more information.

---

**Developed by [Masif Muhammad Virk](https://github.com/masifmuhammad)**
