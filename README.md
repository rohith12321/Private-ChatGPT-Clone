# ConvoPro – Private ChatGPT Clone

ConvoPro is a self-hosted generative AI chat application built using Python, Streamlit, Ollama and MongoDB. It provides a ChatGPT-like conversational interface with locally hosted language models, persistent chat history and customizable model selection.

The application supports local inference without relying on external LLM APIs, giving users control over their conversations and data.

## Features

- **Local LLM Inference:** Run open-source language models locally using Ollama and LlamaIndex.
- **Dynamic Model Selection:** Switch between multiple configured language models through the interface.
- **Persistent Chat History:** Store and retrieve conversations using MongoDB across application sessions.
- **Context-Aware Conversations:** Maintain conversation history to support relevant follow-up responses.
- **Automatic Title Generation:** Generate concise conversation titles using the selected LLM.
- **Conversation Management:** Create new chats and revisit previous conversations through an interactive sidebar.
- **Modular Architecture:** Separate configuration, database operations, model initialization and inference services.
- **Model Instance Caching:** Reuse initialized LLM wrappers to avoid redundant initialization.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| Streamlit | Interactive conversational interface |
| Ollama | Local LLM hosting and inference |
| LlamaIndex | LLM integration and prompt management |
| MongoDB | Persistent conversation storage |
| PyMongo | Database connectivity and operations |
| Pydantic Settings | Configuration management and validation |

## Project Structure

```text
├── config/
│   └── settings.py          # Environment configuration
├── db/
│   ├── mongo.py             # MongoDB connection management
│   └── conversations.py     # Conversation storage and retrieval
├── llm_factory/
│   └── get_llm.py           # LLM initialization and caching
├── services/
│   ├── chat_utilities.py    # Response generation
│   ├── get_models_list.py   # Available model configuration
│   └── get_title.py         # Conversation title generation
├── main.py                  # Streamlit application
├── env_template             # Environment variable template
├── requirements.txt         # Python dependencies
└── README.md
```

## Getting Started

### 1. Prerequisites

Ensure the following are installed:

- [Python](https://www.python.org/downloads/)
- [MongoDB Community Server](https://www.mongodb.com/try/download/community)
- [Ollama](https://ollama.com/download)

### 2. Clone the Repository

```bash
git clone <repository-url>
cd <repository-directory>
```

### 3. Set Up the Virtual Environment

```bash
python -m venv .venv
```

**Windows**

```powershell
.\.venv\Scripts\Activate.ps1
```

**Linux / macOS**

```bash
source .venv/bin/activate
```

Install the required dependencies.

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root using `env_template` as a reference.

Configure the MongoDB connection, database name, Ollama endpoint and available language models according to your environment.

### 5. Set Up Ollama

Download your preferred language models.

```bash
ollama pull llama3.2:3b
ollama pull qwen3.5:4b
```

Verify the installed models.

```bash
ollama list
```

Ensure both MongoDB and Ollama are running before launching the application.

### 6. Run the Application

```bash
python -m streamlit run main.py
```

Access the application at [http://localhost:8501](http://localhost:8501).

## How It Works

1. The application loads its configuration and initializes the Streamlit session state.
2. Existing conversations are retrieved from MongoDB and displayed in the sidebar.
3. The user selects a language model and submits a query.
4. The LLM factory initializes or reuses the selected model's inference client.
5. For new conversations, the model generates a suitable title.
6. The conversation history is passed to the LLM to generate a contextual response.
7. User messages and assistant responses are persisted in MongoDB with UTC timestamps.

## Privacy

With locally hosted models and MongoDB, conversations and inference remain on the user's machine without requiring third-party inference APIs. The current implementation is intended for single-user environments.

## Future Enhancements

- Real-time response streaming
- Conversation renaming, deletion and export
- Document-based question answering using Retrieval-Augmented Generation (RAG)
- Docker-based containerization
- User authentication and isolated conversation histories
- AWS EC2 deployment with GPU-accelerated inference