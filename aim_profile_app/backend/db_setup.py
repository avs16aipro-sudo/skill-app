import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), 'candidates.db')

def init_db():
    if os.path.exists(DB_PATH):
        os.remove(DB_PATH) # Reset for fresh start in this demo

    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()

    # 1. Create Tables
    print("Creating 'Real' Database Tables...")
    c.execute('''
        CREATE TABLE users (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            role TEXT NOT NULL
        )
    ''')
    
    c.execute('''
        CREATE TABLE user_skills (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            skill_name TEXT,
            FOREIGN KEY(user_id) REFERENCES users(id)
        )
    ''')
    
    # 2. Insert Data (Extracted from AppContext.jsx)
    print("Seeding Tables with Real Candidates...")
    users = [
        (1, "Alice", "Frontend Dev"),
        (2, "Bob", "Backend Dev"),
        (3, "Charlie", "Data Scientist"),
        (4, "Dave", "Chef")
    ]
    c.executemany('INSERT INTO users (id, name, role) VALUES (?,?,?)', users)

    skills = [
        (1, "React"), (1, "CSS"),
        (2, "Node.js"), (2, "Express"), (2, "SQL"),
        (3, "Python"), (3, "Pandas"), (3, "Machine Learning"),
        (4, "Cooking")
    ]
    c.executemany('INSERT INTO user_skills (user_id, skill_name) VALUES (?,?)', skills)

    conn.commit()
    print(f"Database initialized at: {DB_PATH}")
    
    # Verify
    c.execute("SELECT users.name, user_skills.skill_name FROM users JOIN user_skills ON users.id = user_skills.user_id")
    rows = c.fetchall()
    print(f"Verified {len(rows)} skill-user associations.")
    
    conn.close()

if __name__ == '__main__':
    init_db()
