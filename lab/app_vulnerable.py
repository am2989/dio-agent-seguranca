"""Laboratório didático: autenticação vulnerável a SQL Injection.
Executa apenas SQLite em memória; não abre portas de rede.
"""
import sqlite3

def create_database():
    connection = sqlite3.connect(":memory:")
    connection.execute("CREATE TABLE users (username TEXT, password TEXT)")
    connection.execute("INSERT INTO users VALUES (?, ?)", ("alice", "demo-password"))
    return connection

def authenticate(connection, username, password):
    # INTENCIONALMENTE VULNERÁVEL: entrada do utilizador concatenada na query.
    query = (
        "SELECT username FROM users WHERE username = '"
        + username
        + "' AND password = '"
        + password
        + "'"
    )
    return connection.execute(query).fetchone() is not None

if __name__ == "__main__":
    db = create_database()
    print("Laboratório local de SQL Injection (SQLite em memória)")
    username = input("Utilizador de teste: ")
    password = input("Palavra-passe de teste: ")
    print("Autenticado:", authenticate(db, username, password))
