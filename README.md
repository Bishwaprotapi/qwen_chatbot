# Qwen Chatbot

A Flask-based AI chatbot application powered by Qwen3:4b model with multilingual support (Bangla, Banglish, English). Features intelligent caching using SQLite database for faster responses.

## Features

- **Multilingual Support**: Understands and responds in Bangla, Banglish, and English
- **AI-Powered**: Uses Qwen3:4b model via Ollama API for intelligent responses
- **Smart Caching**: SQLite database stores Q&A pairs for faster retrieval
- **FIFA World Cup 2026 Knowledge**: Pre-loaded with World Cup facts and information
- **Concise Responses**: Optimized to provide short, direct answers (max 2 sentences)
- **Web Interface**: Clean and responsive chat interface

## Tech Stack

- **Backend**: Flask (Python web framework)
- **AI Model**: Qwen3:4b (via Ollama API)
- **Database**: SQLite (for Q&A caching)
- **HTTP Client**: Requests library
- **Frontend**: HTML/CSS/JavaScript with streaming support

## Installation

1. Clone the repository:
```bash
git clone https://github.com/Bishwaprotapi/qwen_chatbot.git
cd qwen_chatbot
```

2. Create a virtual environment:
```bash
python -m venv .venv
.venv\Scripts\activate  # On Windows
source .venv/bin/activate  # On Linux/Mac
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Install and run Ollama with Qwen3:4b model:
```bash
ollama pull qwen3:4b
ollama serve
```

5. Run the application:
```bash
python app.py
```

6. Open your browser and navigate to `http://localhost:5000`

## Project Structure

```
qwen_chatbot/
├── app.py              # Main Flask application
├── chatbot/
│   ├── __init__.py
│   ├── ai.py          # AI response logic and database operations
│   └── prompt.py      # System prompt with knowledge base
├── database/
│   └── qa_database.db # SQLite database (auto-created)
├── static/            # CSS and JavaScript files
├── templates/         # HTML templates
└── requirements.txt   # Python dependencies
```

## Usage

- Type your question in Bangla, Banglish, or English
- The chatbot will respond in the same language
- Frequently asked questions are cached for faster responses
- Responses are kept concise (maximum 2 sentences)

## Author

**Bishwaprotap Ray**

**Role**: Software Developer Intern | AI & Machine Learning Engineer

**Education**: B.Sc. in Computer Science & Engineering  
International University of Business Agriculture and Technology

**Specialization**: AI, Machine Learning, LLM, FastAPI, Voice Assistant Development

**Location**: Dhaka, Bangladesh

**Contact**:
- **Mobile**: +8801788974534
- **Email**: baburay214@gmail.com
- **LinkedIn**: https://www.linkedin.com/in/bishwaprotap-ray/
- **GitHub**: https://github.com/Bishwaprotapi

## License

This project is open source and available under the MIT License.
