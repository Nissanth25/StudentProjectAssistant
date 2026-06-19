from __future__ import annotations

import json
import os
import sqlite3
from datetime import datetime
from io import BytesIO
from pathlib import Path

from flask import Flask, flash, redirect, render_template, request, send_file, url_for

from ai_generator import generate_full_project_mentor_content
from pdf_generator import build_pdf_report


BASE_DIR = Path(__file__).resolve().parent
DATABASE_PATH = BASE_DIR / "database.db"


def create_app() -> Flask:
    app = Flask(__name__)
    app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "dev-secret-key-change-me")
    app.config["DATABASE"] = str(DATABASE_PATH)

    def get_db_connection() -> sqlite3.Connection:
        connection = sqlite3.connect(app.config["DATABASE"])
        connection.row_factory = sqlite3.Row
        return connection

    def init_database() -> None:
        connection = get_db_connection()
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS submissions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                project_title TEXT NOT NULL,
                project_domain TEXT NOT NULL,
                project_description TEXT NOT NULL,
                generated_json TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
            """
        )
        connection.commit()
        connection.close()

    def insert_submission(title: str, domain: str, description: str, generated: dict) -> int:
        connection = get_db_connection()
        cursor = connection.execute(
            """
            INSERT INTO submissions (
                project_title,
                project_domain,
                project_description,
                generated_json,
                created_at
            ) VALUES (?, ?, ?, ?, ?)
            """,
            (
                title,
                domain,
                description,
                json.dumps(generated, ensure_ascii=True),
                datetime.utcnow().isoformat(timespec="seconds"),
            ),
        )
        connection.commit()
        submission_id = cursor.lastrowid
        connection.close()
        return submission_id

    def get_submission(submission_id: int) -> sqlite3.Row | None:
        connection = get_db_connection()
        row = connection.execute(
            "SELECT * FROM submissions WHERE id = ?",
            (submission_id,),
        ).fetchone()
        connection.close()
        return row

    init_database()

    @app.get("/")
    def index():
        return render_template("index.html")

    @app.post("/generate")
    def generate():
        title = request.form.get("project_title", "").strip()
        domain = request.form.get("project_domain", "").strip()
        description = request.form.get("project_description", "").strip()

        if not title or not domain or not description:
            flash("Please fill in all required fields before generating the project report.", "danger")
            return redirect(url_for("index"))

        generated = generate_full_project_mentor_content(title, domain, description)
        submission_id = insert_submission(title, domain, description, generated)
        return redirect(url_for("result", submission_id=submission_id))

    @app.get("/result/<int:submission_id>")
    def result(submission_id: int):
        submission = get_submission(submission_id)
        if submission is None:
            flash("The requested project report could not be found.", "warning")
            return redirect(url_for("index"))

        generated = json.loads(submission["generated_json"])
        return render_template(
            "result.html",
            submission=submission,
            generated=generated,
        )

    @app.post("/download-pdf/<int:submission_id>")
    def download_pdf(submission_id: int):
        submission = get_submission(submission_id)
        if submission is None:
            flash("The PDF could not be generated because the report no longer exists.", "warning")
            return redirect(url_for("index"))

        generated = json.loads(submission["generated_json"])
        pdf_bytes = build_pdf_report(
            project_title=submission["project_title"],
            project_domain=submission["project_domain"],
            project_description=submission["project_description"],
            generated=generated,
        )

        output = BytesIO(pdf_bytes)
        filename = f"AI_Final_Year_Project_Mentor_{submission_id}.pdf"
        return send_file(
            output,
            mimetype="application/pdf",
            as_attachment=True,
            download_name=filename,
        )

    @app.get("/health")
    def health():
        return {"status": "ok"}

    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=True)