import os
import time

import psycopg
from psycopg.rows import dict_row
from flask import Flask, jsonify, request

app = Flask(__name__)


def get_connection():
    return psycopg.connect(
        host=os.environ["DB_HOST"],
        port=os.environ["DB_PORT"],
        dbname=os.environ["DB_NAME"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        connect_timeout=5,
        row_factory=dict_row
    )


def init_db():
    for attempt in range(1, 6):
        try:
            with get_connection() as conn:
                with conn.cursor() as cur:
                    cur.execute("""
                        CREATE TABLE IF NOT EXISTS notes (
                            id SERIAL PRIMARY KEY,
                            title VARCHAR(200) NOT NULL,
                            created_at TIMESTAMPTZ
                                DEFAULT CURRENT_TIMESTAMP
                        )
                    """)

            print("Database initialised successfully", flush=True)
            return

        except psycopg.OperationalError:
            print(
                f"Database connection attempt {attempt} failed",
                flush=True
            )

            if attempt == 5:
                raise

            time.sleep(3)


@app.route("/")
def home():
    return "Welcome to DevDeploy by Emmanuel Odewale!"


@app.route("/notes", methods=["GET"])
def get_notes():
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT id, title, created_at
                FROM notes
                ORDER BY id ASC
            """)
            notes = cur.fetchall()

    return jsonify(notes), 200


@app.route("/notes", methods=["POST"])
def create_note():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid JSON"}), 400

    title = data.get("title")

    if not isinstance(title, str) or not title.strip():
        return jsonify({"error": "Title is required"}), 400

    title = title.strip()

    if len(title) > 200 or "\x00" in title:
        return jsonify({"error": "Invalid title"}), 400

    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                INSERT INTO notes (title)
                VALUES (%s)
                RETURNING id, title, created_at
            """, (title,))

            note = cur.fetchone()

    return jsonify(note), 201


@app.route("/health")
def health():
    try:
        with get_connection() as conn:
            conn.execute("SELECT 1")

        return jsonify({
            "status": "ok",
            "database": "connected"
        }), 200

    except psycopg.OperationalError:
        return jsonify({
            "status": "unhealthy",
            "database": "disconnected"
        }), 503


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=8000)