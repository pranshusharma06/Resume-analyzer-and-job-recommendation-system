
import sqlite3
from pathlib import Path

# Database file location
DB_PATH = Path(__file__).parent / "resume_analyser.db"


# 1. Establish database connection
def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


# 2. Create the three tables
def create_tables():

    conn = get_connection()
    cursor = conn.cursor()

    # Master skills table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS master_skills (
            skill_id INTEGER PRIMARY KEY AUTOINCREMENT,
            skill_name TEXT NOT NULL UNIQUE,
            category TEXT
        )
    """)

    # Candidate skills table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS candidate_skills (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            candidate_id INTEGER NOT NULL,
            skill_id INTEGER NOT NULL,
            FOREIGN KEY (skill_id)
                REFERENCES master_skills(skill_id),
            UNIQUE(candidate_id, skill_id)
        )
    """)
    # Unidentified skills table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS unidentified_skills (
        
        candidate_id INTEGER PRIMARY KEY AUTOINCREMENT ,
        skill_name TEXT NOT NULL COLLATE NOCASE,
        status TEXT DEFAULT 'pending',
        UNIQUE(candidate_id, skill_name)
    )
""")     

    conn.commit()
    conn.close()


# 3. Add skills to master database
def add_master_skill(skill_name, category):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT OR IGNORE INTO master_skills
        (skill_name, category)
        VALUES (?, ?)
    """, (skill_name, category))

    conn.commit()
    conn.close()


# 4. Save extracted skills for a candidate
def save_candidate_skills(candidate_id, skills):

    conn = get_connection()
    cursor = conn.cursor()

    for skill in skills:
        skill = skill.strip().lower()

        cursor.execute("""
            SELECT skill_id
            FROM master_skills
            WHERE LOWER(TRIM(skill_name)) = ?
        """, (skill,))

    result = cursor.fetchone()

    if result:
            skill_id = result[0]

            cursor.execute("""
                INSERT OR IGNORE INTO candidate_skills
                (candidate_id, skill_id)
                VALUES (?, ?)
            """, (candidate_id, skill_id))


    conn.commit()
    conn.close()
#saves the unidentified skills for a candidate    
def save_unidentified_skills(candidate_id, skills):

    conn = get_connection()
    cursor = conn.cursor()

    for skill in skills:
        cursor.execute("""
            INSERT OR IGNORE INTO unidentified_skills
            (candidate_id, skill_name)
            VALUES (?, ?)
        """, (candidate_id, skill))

    conn.commit()
    conn.close()
#for creating the new id for each candidate    
def create_candidate():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO candidates DEFAULT VALUES
    """)

    candidate_id = cursor.lastrowid

    conn.commit()
    conn.close()

    return candidate_id      
#deletes a skill from the master skills database      
def delete_master_skill(skill_name):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM master_skills
        WHERE LOWER(skill_name) = LOWER(?)
    """, (skill_name,))

    conn.commit()

    if cursor.rowcount > 0:
        print(f"{skill_name} deleted successfully!")
    else:
        print("Skill not found!")

    conn.close()

# 5. Initialize database
if __name__ == "__main__":
    create_tables()
    print("Database and tables created successfully!")
