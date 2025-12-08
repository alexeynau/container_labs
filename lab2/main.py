import os
from flask import Flask, jsonify
from sqlalchemy import create_engine, text

app = Flask(__name__)

DB_URL = (
    f"postgresql://{os.getenv('POSTGRES_USER', 'postgres')}:"
    f"{os.getenv('POSTGRES_PASSWORD', 'postgres')}@"
    f"{os.getenv('POSTGRES_HOST', 'db')}:"
    f"{os.getenv('POSTGRES_PORT', '5432')}/"
    f"{os.getenv('POSTGRES_DB', 'demo')}"
)

engine = create_engine(DB_URL)


@app.route("/ping")
def ping():
    return jsonify({"msg": "pong"})


@app.route("/users")
def users():
    with engine.connect() as conn:
        rows = conn.execute(text("SELECT id, name FROM users")).fetchall()
    return jsonify([{"id": r.id, "name": r.name} for r in rows])


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
