
import os
import time
import psycopg2

from flask import Flask, jsonify, request

app = Flask(__name__)


# Database connection
def get_db_connection():
    return psycopg2.connect(
        host=os.environ["DB_HOST"],
        port=os.getenv("DB_PORT", "5432"),
        database=os.environ["POSTGRES_DB"],
        user=os.environ["POSTGRES_USER"],
        password=os.environ["POSTGRES_PASSWORD"],
        connect_timeout=3
    )


# Create table and retry database connection
def init_db():
    for attempt in range(15):
        try:
            conn = get_db_connection()

            try:
                with conn:
                    with conn.cursor() as cur:
                        cur.execute("""
                            CREATE TABLE IF NOT EXISTS notes (
                                id SERIAL PRIMARY KEY,
                                content TEXT NOT NULL
                            )
                        """)
            finally:
                conn.close()

            print("Database is ready!", flush=True)
            return

        except psycopg2.OperationalError:
            print(
                f"Waiting for database... {attempt + 1}/15",
                flush=True
            )
            time.sleep(3)

    raise RuntimeError("Database connection failed")


# Route 1: Home
@app.route("/")
def home():
    return "Welcome to DevDeploy!"


# Route 2: Get notes from database
@app.route("/notes", methods=["GET"])
def get_notes():
    conn = get_db_connection()

    try:
        with conn:
            with conn.cursor() as cur:
                cur.execute(
                    "SELECT id, content FROM notes ORDER BY id"
                )
                rows = cur.fetchall()
    finally:
        conn.close()

    return jsonify([
        {"id": row[0], "content": row[1]}
        for row in rows
    ])


# Route 3: Create a new note
@app.route("/notes", methods=["POST"])
def add_note():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "JSON object required"}), 400

    content = data.get("content")

    if not isinstance(content, str) or not content.strip():
        return jsonify({"error": "Note content is required"}), 400

    content = content.strip()
    conn = get_db_connection()

    try:
        with conn:
            with conn.cursor() as cur:
                cur.execute(
                    "INSERT INTO notes (content) VALUES (%s) RETURNING id",
                    (content,)
                )
                note_id = cur.fetchone()[0]
    finally:
        conn.close()

    return jsonify({
        "id": note_id,
        "content": content
    }), 201


# Route 4: Health check
@app.route("/health")
def health():
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    init_db()
    app.run(
        host="0.0.0.0",
        port=8000,
        debug=False
    )
