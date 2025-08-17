<h1 align="center">📝 Local AI Document Chat Starter</h1>

<p align="center">
<b>Minimal, open-source template for building a local AI-powered document chat app.</b><br>
<i>Upload a document, index/embed locally, and chat with Gemini AI—all on your machine.</i>
</p>

---

## Features

- 📄 Upload a document (PDF, TXT, etc.)
- 🧠 Local vector DB (Chroma, HuggingFace Embeddings)
- 🤖 Gemini AI (Google Generative AI) for chat responses
- ⚡ No cloud, no user accounts, no dashboards
- 🖥️ Simple HTML+JS frontend for file upload and chat

## Quick Start

1. **Clone this repo:**
  ```sh
  git clone https://github.com/nihalashetty/smartweb.ai.git
  cd smartweb.ai/ai-tool-backend
  ```
2. **Install Python dependencies:**
  ```sh
  pip install -r requirements.txt
  ```
3. **Set up your Gemini API key:**
  - Copy `.env.example` to `.env` and add your Gemini API key.
4. **Start the backend:**
  ```sh
  python server.py
  ```
5. **Open `index.html` in your browser.**
  - Upload a document and start chatting!

## How It Works

1. Upload a document (PDF, TXT, etc.)
2. The backend indexes and embeds the document locally using Chroma and HuggingFace
3. Ask questions in the chat—Gemini AI answers using your document as context

## Tech Stack

- Python (Flask, Chroma, HuggingFace, LangChain)
- Google Generative AI (Gemini 1.5 Flash)
- HTML + JavaScript frontend

## License

MIT License. See [LICENSE](LICENSE) for details.

---

### Contributing

Pull requests and forks are welcome! Use this as a base for your own local AI document chat projects.

---

<p align="center">
<b>Created by <a href="https://github.com/nihalashetty">Nihal A Shetty</a> • MIT License</b>
</p>