# 🔥 Cadalyzer

**RAG-Based Thermodynamics Numerical Answering Agent**

Cadalyzer is an intelligent question-answering tool for thermodynamics. Type a numerical problem and it retrieves the relevant formulas and reference material from its knowledge base, then generates a **step-by-step numerical solution**.

🔗 **Repository:** https://github.com/edwinv96/cadalyser

---

## ❓ Problem Statement

- Generic AI tools often give wrong or incomplete answers to thermodynamics numericals
- Students struggle to find the right formula for a given problem
- Complete step-by-step solutions are hard to find

## 💡 Solution

Cadalyzer uses **Retrieval-Augmented Generation (RAG)**. Instead of guessing from general training data, the LLM is grounded in real thermodynamics textbooks, notes and formula sheets, which gives much higher accuracy on domain-specific numericals.

## ✨ Features

- 💬 Ask numerical thermodynamics questions in plain language
- 📚 Answers grounded in a thermodynamics knowledge base
- 🧮 Complete step-by-step solutions, not just final answers
- 🔍 Semantic retrieval of relevant formulas, definitions and solved examples
- 🖥️ Clean React web interface showing formatted solutions

## 🧠 How It Works

1. **Build the knowledge base:** thermodynamics PDFs, textbook notes and formula sheets are loaded, split into chunks and converted into vector embeddings
2. **Retrieve:** when a question arrives, the most relevant chunks (formulas, definitions, solved examples) are fetched from the vector database
3. **Generate:** the retrieved context and the question are passed to an LLM, which produces a step-by-step numerical solution

```
Question → Embedding → Vector Search → Relevant Chunks → LLM → Step-by-Step Solution
```

## 🏗️ Architecture

| Component | Role |
|---|---|
| Document Loader | Extracts and chunks text from PDFs and notes |
| Vector Database | Stores embeddings for fast similarity search |
| RAG Pipeline | Retrieves context and feeds it to the LLM |
| LLM | Generates the final step-by-step answer |
| Backend API | Connects the frontend to the RAG pipeline |
| React Frontend | Interface for asking questions and viewing solutions |

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Frontend | React.js |
| Backend | Python, Flask / FastAPI |
| RAG Framework | LangChain / LlamaIndex |
| Vector Database | FAISS / ChromaDB |
| Embeddings | Sentence Transformers |
| LLM | OpenAI / Gemini / Llama |
| PDF Parsing | PyPDF2 / pdfplumber |

## 📦 Installation

```bash
# Clone the repository
git clone https://github.com/edwinv96/cadalyser.git
cd cadalyser

# Backend setup
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Linux / macOS
pip install -r requirements.txt

# Frontend setup
cd frontend
npm install
```

## ⚙️ Configuration

Create a `.env` file in the project root:

```
API_KEY=your_llm_api_key_here
```

## 🚀 Usage

```bash
# 1. Build the knowledge base (first time only)
python ingest.py

# 2. Start the backend
python app.py

# 3. Start the frontend (in a new terminal)
cd frontend
npm start
```

Open `http://localhost:3000` in your browser and ask a thermodynamics question.

## 💡 Example

```
Q: A Carnot engine operates between 500 K and 300 K. Find its efficiency.

Step 1: Formula
        η = 1 − (T_cold / T_hot)

Step 2: Substitute values
        η = 1 − (300 / 500)

Step 3: Calculate
        η = 0.4

Answer: Efficiency = 40%
```

## 📁 Project Structure

```
cadalyser/
├── frontend/          # React UI
├── data/              # Thermodynamics PDFs and notes
├── ingest.py          # Load, chunk and embed documents
├── app.py             # Backend API and RAG pipeline
├── requirements.txt   # Python dependencies
└── README.md
```

## 🚧 Challenges

The biggest challenge was collecting reliable thermodynamics PDFs and notes and preprocessing them into chunks suitable for the RAG pipeline.

## 🗺️ Future Improvements

- [ ] Add more thermodynamics reference material
- [ ] Show source citations with every answer
- [ ] Render equations with LaTeX
- [ ] Add chat history

## 🤝 Contributing

1. Fork the project
2. Create your branch (`git checkout -b feature/new-feature`)
3. Commit your changes (`git commit -m "Add new feature"`)
4. Push to the branch (`git push origin feature/new-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License.

## 👤 Author

**Edwin**
GitHub: [@edwinv96](https://github.com/edwinv96)
