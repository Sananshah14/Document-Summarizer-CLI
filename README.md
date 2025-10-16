# 🧠 Document Summarizer CLI

A command-line tool that summarizes `.txt`, `.md`, `.pdf`, and `.docx` documents using **Google Gemini AI**, and stores the results in a database.

---

## 🚀 Features

- 📄 Supports multiple file formats (`txt`, `md`, `pdf`, `docx`)
- 🤖 Uses **Google Gemini 2.5 Flash** for intelligent summarization
- 💾 Stores summaries in a SQL database (SQLite or PostgreSQL)
- ⚙️ Simple CLI built with **Click**
- 🔧 Modular structure for easy extension

---

## 🏗️ Project Structure
├── app.py # Main CLI for running summaries
├── db.py # Database setup and Summary model
├── llm_client.py # Google Gemini API integration
├── tasks.py # Optional async tasks
└── README.md # Project documentation
## Create and activate a virtual environment

python -m venv venv
source venv/bin/activate     # macOS/Linux
venv\Scripts\activate        # Windows
## Create a .env file in your project root:
DATABASE_URL=sqlite:///summaries.db
GEMINI_API_KEY=your_google_api_key_here

## To summarize a document:
python app.py summary path/to/your/file.pdf
