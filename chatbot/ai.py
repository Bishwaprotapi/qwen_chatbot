import requests
from chatbot.prompt import SYSTEM_PROMPT
import sqlite3
import os

# Create a session for connection pooling
session = requests.Session()
session.headers.update({'Content-Type': 'application/json'})

# Database setup
db_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'database', 'qa_database.db')
os.makedirs(os.path.dirname(db_path), exist_ok=True)

def init_database():
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS qa_pairs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            question TEXT UNIQUE,
            answer TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

init_database()

def get_db_answer(question):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute('SELECT answer FROM qa_pairs WHERE question = ?', (question.lower().strip(),))
    result = cursor.fetchone()
    conn.close()
    return result[0] if result else None

def save_to_database(question, answer):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT OR REPLACE INTO qa_pairs (question, answer) VALUES (?, ?)
    ''', (question.lower().strip(), answer))
    conn.commit()
    conn.close()

def get_ai_response(message, stream=False):
    try:
        # Check database first
        db_answer = get_db_answer(message)
        if db_answer:
            return db_answer
        
        # Use AI model
        full_prompt = f"{SYSTEM_PROMPT}\n\nUser: {message}\nAssistant:"
        
        if stream:
            # Streaming response
            response = session.post(
                "http://localhost:11434/api/generate",
                json={
                    "model": "qwen3:4b",
                    "prompt": full_prompt,
                    "stream": True
                },
                timeout=300,
                stream=True
            )
            return response
        else:
            # Non-streaming response
            response = session.post(
                "http://localhost:11434/api/generate",
                json={
                    "model": "qwen3:4b",
                    "prompt": full_prompt,
                    "stream": False
                },
                timeout=300
            )
            
            data = response.json()
            result = data.get("response", "No response received")
            
            # Save to database if successful
            if result and not result.startswith("Error:"):
                save_to_database(message, result)
            
            return result

    except Exception as e:
        return f"Error: {str(e)}"