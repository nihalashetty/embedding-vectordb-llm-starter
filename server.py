
from flask import Flask, request, jsonify
from flask_cors import CORS
import os
import tempfile
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain.text_splitter import CharacterTextSplitter
from langchain_community.document_loaders import TextLoader, PDFPlumberLoader
import google.generativeai as genai
from dotenv import load_dotenv

app = Flask(__name__)
CORS(app)


# Global vector DB (in-memory for demo)
VECTOR_DB_DIR = tempfile.mkdtemp()
DB = None
EMBEDDINGS = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

# Load environment variables from .env if present
load_dotenv()
# Gemini API key (set as environment variable GEMINI_API_KEY)
GEMINI_API_KEY = os.environ.get('GEMINI_API_KEY')
if not GEMINI_API_KEY:
    raise RuntimeError('Please set the GEMINI_API_KEY environment variable.')
genai.configure(api_key=GEMINI_API_KEY)

@app.route('/upload', methods=['POST'])
def upload():
    file = request.files['file']
    ext = os.path.splitext(file.filename)[1].lower()
    temp_path = os.path.join(VECTOR_DB_DIR, file.filename)
    file.save(temp_path)
    if ext == '.pdf':
        loader = PDFPlumberLoader(temp_path)
    else:
        loader = TextLoader(temp_path)
    docs = loader.load()
    splitter = CharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
    split_docs = splitter.split_documents(docs)
    global DB
    DB = Chroma.from_documents(split_docs, EMBEDDINGS, persist_directory=VECTOR_DB_DIR)
    return jsonify({'status': 'indexed', 'chunks': len(split_docs)})

@app.route('/chat', methods=['POST'])
def chat():
    data = request.json
    question = data.get('question')
    if not DB:
        return jsonify({'error': 'No document indexed yet.'}), 400
    results = DB.similarity_search(question, k=3)
    context = '\n'.join([r.page_content for r in results])
    prompt = f"""
You are an expert AI assistant. Use the following context to answer the user's question as accurately as possible. If the answer is not in the context, say you don't know.

Context:
{context}

Question: {question}
"""
    try:
        model = genai.GenerativeModel('models/gemini-1.5-flash')
        response = model.generate_content(prompt)
        answer = response.text.strip()
    except Exception as e:
        answer = f"[Error from Gemini API: {e}]\n\nContext:\n{context}"
    return jsonify({'answer': answer}), 200

if __name__ == '__main__':
    app.run(port=5000, debug=True)
