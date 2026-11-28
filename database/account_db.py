import sqlite3
from database.init_db import database_file

def add_account(id_owner : int, balance : int) -> None | int:
    try:
        conn = sqlite3.connect(database_file)
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO accounts (owner_id, balance) VALUES (?, ?)''', 
            (id_owner, balance)
        )

        conn.commit()

        id_account = cursor.lastrowid
        return id_account
    except sqlite3.IntegrityError:
        conn.rollback()
        return None
    finally:
        conn.close()

def get_account(account_id : int, owner_id : int) -> dict | None:
    with sqlite3.connect(database_file) as conn:
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute('''
            SELECT * FROM accounts WHERE account_id = ? AND owner_id = ?
        ''', (account_id, owner_id)
        )
        account_row = cursor.fetchone()

        return dict(account_row) if account_row else None

def get_all_accounts(owner_id : int) -> list:
    with sqlite3.connect(database_file) as conn:
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute('''
            SELECT * FROM accounts WHERE owner_id = ?
        ''', (owner_id, )
        )
        accounts_row = [dict(account) for account in cursor.fetchall()]

        return accounts_row 

def delete_account(owner_id : int, account_id : int) -> bool:
    with sqlite3.connect(database_file) as conn:
        cursor = conn.cursor()
        cursor.execute('''
            DELETE FROM accounts WHERE owner_id = ? AND account_id = ?''', (owner_id, account_id)
            )
        conn.commit()
        return cursor.rowcount > 0

def change_status_account(status : str, account_id : int, owner_id : int) -> bool:
    conn = sqlite3.connect(database_file)
    try :
        cursor = conn.cursor()

        cursor.execute('''
            UPDATE accounts SET status = ?
            WHERE account_id =? AND owner_id =?''', 
            (status, account_id, owner_id))

        conn.commit()
        return cursor.rowcount > 0
    except sqlite3.Error:
        conn.rollback()
        return False
    finally:
        conn.close()