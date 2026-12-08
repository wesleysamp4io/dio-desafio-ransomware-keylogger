"""Versão corrigida do laboratório DIO: consulta SQL parametrizada."""
import sqlite3
from pathlib import Path

from flask import Flask, render_template_string, request

BASE_DIR = Path(__file__).resolve().parent
DEFAULT_DB = BASE_DIR / "appsec-lab.db"

FORM = """
<!doctype html>
<html lang="pt-br">
<head><meta charset="utf-8"><title>Login - laboratório DIO</title></head>
<body>
  <h1>Login de laboratório (versão corrigida)</h1>
  <form method="post" action="/login">
    <label>Usuário <input name="username" autocomplete="off"></label><br>
    <label>Senha <input name="password" type="password"></label><br>
    <button type="submit">Entrar</button>
  </form>
</body>
</html>
"""


def inicializar_banco(database_path: Path) -> None:
    database_path.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(database_path) as conn:
        conn.execute(
            "CREATE TABLE IF NOT EXISTS users "
            "(id INTEGER PRIMARY KEY, username TEXT UNIQUE, password TEXT)"
        )
        conn.execute(
            "INSERT OR IGNORE INTO users (username, password) VALUES (?, ?)",
            ("aluno", "dio123"),
        )


def create_app(database_path: Path = DEFAULT_DB) -> Flask:
    app = Flask(__name__)
    app.config["DATABASE"] = str(database_path)
    inicializar_banco(Path(app.config["DATABASE"]))

    @app.get("/")
    def index():
        return render_template_string(FORM)

    @app.post("/login")
    def login():
        username = request.form.get("username", "")
        password = request.form.get("password", "")

        # CORRIGIDO: valores separados da estrutura SQL.
        query = (
            "SELECT username FROM users "
            "WHERE username = ? AND password = ?"
        )
        with sqlite3.connect(app.config["DATABASE"]) as conn:
            user = conn.execute(query, (username, password)).fetchone()

        if user:
            return "Login realizado (versão corrigida).", 200
        return "Credenciais inválidas.", 401

    return app


if __name__ == "__main__":
    print("Laboratório local: http://127.0.0.1:5000")
    print("Credenciais fictícias: aluno / dio123")
    create_app().run(host="127.0.0.1", port=5000, debug=False)
