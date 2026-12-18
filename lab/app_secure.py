"""Laboratório didático: consulta parametrizada contra SQL Injection.
Executa apenas SQLite em memória; não abre portas de rede.
"""
import sqlite3

def create_database():
    connection = sqlite3.connect(":memory:")
    connection.execute("CREATE TABLE users (username TEXT, password TEXT)")
    connection.execute("INSERT INTO users VALUES (?, ?)", ("alice", "demo-password"))
    return connection

def authenticate(connection, username, password):
    # CORREÇÃO: os valores são enviados como parâmetros, não como sintaxe SQL.
    query = "SELECT username FROM users WHERE username = ? AND password = ?"
    return connection.execute(query, (username, password)).fetchone() is not None

if __name__ == "__main__":
    db = create_database()
    print("Laboratório local de SQL Injection (SQLite em memória)")
    username = input("Utilizador de teste: ")
    password = input("Palavra-passe de teste: ")
    print("Autenticado:", authenticate(db, username, password))
