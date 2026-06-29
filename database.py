import sqlite3

def get_db_connection():
    try:
        conn = sqlite3.connect('expenses.db')
        conn.row_factory = sqlite3.Row
        return conn 
    except sqlite3.Error as e:
        print(f"Database connection failed: {e}")
        return None
    
    
def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT, 
            title TEXT NOT NULL,
            amount REAL NOT NULL,
            category TEXT NOT NULL,
            date TEXT NOT NULL,
            notes TEXT
        )
    ''')



    conn.commit()
    conn.close()

if __name__ == '__main__':
    init_db()
    print("Database created successfully!")