# 🤖 NeoStats AI Chatbot

A powerful AI Chatbot featuring Retrieval-Augmented Generation (RAG), Live Web Search, and Customizable Response Modes. Built for the NeoStats AI Engineer Use Case.

## 🚀 Features

- **Document Chat (RAG)**: Upload PDFs and ask questions based on their content. Uses FAISS for vector storage and HuggingFace for embeddings.
- **Real-time Web Search**: Integrated Tavily search to provide up-to-date information when the model lacks specific context.
- **Customizable Response Modes**: Switch between **Concise** (brief summaries) and **Detailed** (in-depth analysis).
- **Multi-Provider Support**: Built primarily for Groq (Llama 3.3), but extensible to OpenAI and Google Gemini.

## 🛠️ Local Setup

### 1. Prerequisites
- Python 3.10+
- A Groq API Key (Free at [Groq Console](https://console.groq.com/))
- A Tavily API Key (Free at [Tavily AI](https://tavily.com/))

### 2. Installation
```bash
# Clone the repository (if applicable)
cd AI_UseCase

# Create a virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Configuration
Rename `.env.template` to `.env` and add your API keys:
```env
GROQ_API_KEY=your_groq_key_here
TAVILY_API_KEY=your_tavily_key_here
```

### 4. Run the App
```bash
streamlit run app.py
```

## 🐳 Deployment with Docker

The app includes a `Dockerfile` for easy containerized deployment.

```bash
# Build the image
docker build -t neostats-chatbot .

# Run the container
docker run -p 8501:8501 --env-file .env neostats-chatbot
```

## ☁️ Deployment Options

### Streamlit Community Cloud (Recommended)
1. Push this code to a GitHub repository.
2. Sign in to [Streamlit Cloud](https://share.streamlit.io/).
3. Click "New App", select your repo, and set `app.py` as the entry point.
4. Add your `.env` variables in the "Secrets" setting.

### Render / Railway
1. These platforms will automatically detect the `Dockerfile`.
2. Set the `PORT` environment variable to `8501` if required.
3. Expose the port in the platform settings.

## 📁 Project Structure
- `app.py`: Main Streamlit application.
- `config/`: Configuration and environment variable management.
- `models/`: LLM and Embedding model initializations.
- `utils/`: Core logic for RAG and Web Search.
- `requirements.txt`: Python dependencies.
- `Dockerfile`: Container configuration.
