import sqlite3

database_file :str = "database/database.db"

def init_db():
    conn = sqlite3.connect(database_file)
    cursor = conn.cursor()
    cursor.execute('''PRAGMA foreign_keys = ON;''')
    cursor.execute('''CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT NOT NULL UNIQUE,
        password TEXT NOT NULL
        )
    ''')
    cursor.execute('''CREATE TABLE IF NOT EXISTS accounts (
        account_id INTEGER PRIMARY KEY AUTOINCREMENT,
        owner_id INTEGER NOT NULL,
        balance INTEGER NOT NULL CHECK (balance >= 0) DEFAULT 0,
        status TEXT NOT NULL DEFAULT 'active' CHECK (status IN ('active', 'frozen')),
        FOREIGN KEY (owner_id) REFERENCES users (id) ON DELETE CASCADE
        )
    ''')
    cursor.execute('''CREATE TABLE IF NOT EXISTS ledger (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        amount INTEGER NOT NULL CHECK (amount > 0),
        source_account INTEGER,
        destination_account INTEGER,
        kind TEXT NOT NULL CHECK (kind IN ('deposit', 'withdraw', 'transfer')),
        date_transfer TEXT DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (source_account) REFERENCES accounts (account_id),
        FOREIGN KEY (destination_account) REFERENCES accounts (account_id)
        )
    ''')
    conn.commit()
    conn.close()