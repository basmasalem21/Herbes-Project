# Herbes-Project 🌿

### Arabic Herbal Medicine AI Assistant

Herbes is an AI-powered Retrieval-Augmented Generation (RAG) application that helps users explore information about medicinal herbs and their traditional uses from an Arabic herbal medicine book.

The application allows users to ask questions in Arabic and receive answers based on relevant information retrieved from the book.

---

## ✨ Features

- **Arabic Question Answering:** Ask questions about medicinal herbs in Arabic.
- **OCR Data Extraction:** Extract Arabic text from the original PDF book.
- **Text Preprocessing:** Clean and prepare extracted text for retrieval.
- **Hierarchical Chunking:** Organize documents into parent and child chunks.
- **Multilingual Embeddings:** Generate semantic embeddings using BGE-M3.
- **Vector Database:** Store and retrieve relevant documents using ChromaDB.
- **RAG Pipeline:** Retrieve relevant context and generate answers grounded in the source book.
- **LLM Integration:** Support multiple language models, including Gemini, Groq, and Qwen.
- **Interactive UI:** A simple Arabic-friendly interface built with Streamlit.

---

## 🏗️ Project Architecture

The project follows a modular architecture:

```text
Herbes-Project/
│
├── config.py
│
├── Data_Ingestion/
│   └── Images/
│
├── Raw_Data/
│
├── Chunking/
│
├── Data_Preparation/
│
├── Embedding/
│
├── Vector_Database/
│
├── LLM/
│   ├── chain.py
│   └── llm_initialization.py
│
├── Evaluation/
│
├── UI/
│   ├── app.py
│   └── assets/
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Streamlit | User interface |
| LangChain | RAG pipeline orchestration |
| ChromaDB | Vector database |
| Sentence Transformers | Text embeddings |
| BGE-M3 | Embedding model |
| Hugging Face | OCR and language models |
| Gemini | LLM provider |
| Groq | LLM provider |
| Qwen | LLM provider |

---

## 🤖 Models

**OCR Model**
- `SalahALHaismawi/Nuqta-Arabic-OCR-4B`

**Embedding Model**
- `BAAI/bge-m3`

**Local Language Model**
- `Qwen/Qwen3-1.7B`

**Cloud LLM Providers**
- Google Gemini
- Groq
- Qwen

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/Herbes-Project.git
cd Herbes-Project
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it:

**Linux / macOS**
```bash
source venv/bin/activate
```

**Windows**
```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root directory.

Add your API keys:

```env
GEMINI_API_KEY=your_gemini_api_key
GROQ_API_KEY=your_groq_api_key
QWEN_API_KEY=your_qwen_api_key
HF_TOKEN=your_huggingface_token
```

Never upload your `.env` file or expose your API keys publicly.

### 5. Prepare the Data

Place the required source book and processed data files in the appropriate directories according to `config.py`.

The vector database should be built before running the application if it is not already available.

### 6. Run the Application

```bash
streamlit run UI/app.py
```

Open the local URL provided by Streamlit in your browser.

---

## 🔄 RAG Workflow

The application follows these main steps:

1. Extract Arabic text from the herbal medicine PDF using OCR.
2. Clean and preprocess the extracted text.
3. Split documents into hierarchical parent and child chunks.
4. Generate embeddings using BGE-M3.
5. Store embeddings and metadata in ChromaDB.
6. Retrieve relevant information based on the user's question.
7. Pass the retrieved context to the selected LLM.
8. Generate an Arabic answer grounded in the retrieved book content.

---

## ⚠️ Disclaimer

Herbes is an educational and informational project based on the contents of an Arabic herbal medicine book.

The generated answers are not medical advice and should not replace professional medical diagnosis or treatment.

---

## 👩‍💻 Author

**Basma Salem**

AI Engineer | Machine Learning Enthusiast

- GitHub: [@basmasalem21](https://github.com/basmasalem21)
- LinkedIn: [@basmasalem21](https://www.linkedin.com/in/basmasalem21/)

---

⭐ If you find this project interesting, feel free to explore the repository!
