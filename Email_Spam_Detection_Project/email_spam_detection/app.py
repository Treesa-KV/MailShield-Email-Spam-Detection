"""Flask web app for ML-based spam detection, CSV batch scanning, and history."""
from pathlib import Path
import csv, io, sqlite3
from datetime import datetime
import joblib
from flask import Flask, render_template, request, redirect, url_for, flash, send_file

BASE = Path(__file__).resolve().parent
MODEL_PATH = BASE / "models" / "spam_pipeline.joblib"
DB_PATH = BASE / "spam_history.db"
app = Flask(__name__)
app.secret_key = "change-this-secret-key-before-deployment"


def db():
    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row
    return con

def init_db():
    with db() as con:
        con.execute("""CREATE TABLE IF NOT EXISTS scans (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            subject TEXT DEFAULT '', message TEXT NOT NULL,
            prediction TEXT NOT NULL, spam_probability REAL NOT NULL,
            scanned_at TEXT NOT NULL, source TEXT NOT NULL DEFAULT 'manual'
        )""")

def get_model():
    if not MODEL_PATH.exists():
        return None
    return joblib.load(MODEL_PATH)

def classify(text):
    model = get_model()
    if model is None:
        raise RuntimeError("Model not trained yet. Run python train_model.py first.")
    pred = int(model.predict([text])[0])
    probs = model.predict_proba([text])[0]
    spam_idx = list(model.classes_).index(1)
    probability = float(probs[spam_idx] * 100)
    return ("SPAM" if pred == 1 else "HAM", probability)

def save_scan(subject, message, prediction, probability, source="manual"):
    with db() as con:
        con.execute("INSERT INTO scans(subject,message,prediction,spam_probability,scanned_at,source) VALUES(?,?,?,?,?,?)",
                    (subject[:250], message, prediction, probability, datetime.now().strftime("%Y-%m-%d %H:%M:%S"), source))

@app.route("/")
def index():
    with db() as con:
        total = con.execute("SELECT COUNT(*) FROM scans").fetchone()[0]
        spam = con.execute("SELECT COUNT(*) FROM scans WHERE prediction='SPAM'").fetchone()[0]
        ham = total - spam
        recent = con.execute("SELECT * FROM scans ORDER BY id DESC LIMIT 5").fetchall()
    return render_template("index.html", total=total, spam=spam, ham=ham, recent=recent)

@app.route("/check", methods=["GET", "POST"])
def check_email():
    result = None
    if request.method == "POST":
        subject = request.form.get("subject", "").strip()
        message = request.form.get("message", "").strip()
        if not message:
            flash("Please enter the email message body.", "error")
        elif len(message) > 100000:
            flash("Message is too long. Limit is 100,000 characters.", "error")
        else:
            try:
                prediction, probability = classify((subject + "\n" + message).strip())
                save_scan(subject, message, prediction, probability)
                result = {"prediction": prediction, "probability": probability, "subject": subject}
            except RuntimeError as e:
                flash(str(e), "error")
    return render_template("check.html", result=result)

@app.route("/bulk", methods=["GET", "POST"])
def bulk_scan():
    rows = []
    if request.method == "POST":
        file = request.files.get("file")
        if not file or not file.filename.lower().endswith(".csv"):
            flash("Upload a CSV file with a message/text column.", "error")
        else:
            try:
                df_text = file.stream.read().decode("utf-8-sig")
                reader = csv.DictReader(io.StringIO(df_text))
                if not reader.fieldnames:
                    raise ValueError("CSV is empty or missing column headers.")
                headers = {h.lower().strip(): h for h in reader.fieldnames}
                message_col = next((headers[k] for k in ("message", "text", "email", "content", "v2") if k in headers), None)
                subject_col = next((headers[k] for k in ("subject", "title") if k in headers), None)
                if not message_col:
                    raise ValueError("CSV must contain a message, text, email, content, or v2 column.")
                for row in reader:
                    msg = (row.get(message_col) or "").strip()
                    if not msg: continue
                    subject = (row.get(subject_col) or "") if subject_col else ""
                    prediction, probability = classify((subject + "\n" + msg).strip())
                    save_scan(subject, msg, prediction, probability, "bulk CSV")
                    rows.append({"subject": subject, "message": msg, "prediction": prediction, "probability": probability})
                    if len(rows) >= 500: break
            except Exception as e:
                flash(f"Could not process CSV: {e}", "error")
    return render_template("bulk.html", rows=rows)

@app.route("/history")
def history():
    with db() as con:
        rows = con.execute("SELECT * FROM scans ORDER BY id DESC LIMIT 300").fetchall()
    return render_template("history.html", rows=rows)


@app.route("/clear-history", methods=["POST"])
def clear_history():
    with db() as con: con.execute("DELETE FROM scans")
    flash("Detection history cleared.", "success")
    return redirect(url_for("history"))

init_db()
if __name__ == "__main__":
    app.run(debug=True)
