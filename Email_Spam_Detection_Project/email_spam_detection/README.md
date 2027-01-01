# MailShield — Email Spam Detection (Major Project)

A Flask web application that classifies email text as **Spam** or **Ham (normal email)** using machine learning. It supports single email checking, CSV bulk scanning, and local prediction history. The interface does not display model evaluation metrics.

## Features
- Email subject and body classification into Spam or Ham.
- TF-IDF text feature extraction.
- Logistic Regression classification model.
- CSV bulk scan (up to 500 messages per upload).
- SQLite scan history and dashboard counts; clear-history control.
- Displays the predicted class and estimated spam probability.
- Responsive web interface.

## Folder layout
- `app.py` — Flask routes, prediction, batch upload, and history.
- `train_model.py` — dataset validation and model training.
- `data/spam.csv` — starter labeled sample dataset.
- `models/spam_pipeline.joblib` — saved trained model.
- `templates/` — HTML pages.
- `static/style.css` — UI styles.
- `requirements.txt` — Python dependencies.

## Run locally
1. Install Python 3.10+.
2. Open a terminal in this folder.
3. Install dependencies:
   ```bash
   python -m pip install -r requirements.txt
   ```
4. Train the model:
   ```bash
   python train_model.py
   ```
5. Start the web app:
   ```bash
   python app.py
   ```
6. Open `http://127.0.0.1:5000` in your browser.

## Dataset
The included `data/spam.csv` is a starter labeled dataset. The CSV should contain a label column and a message/text column. Labels should identify Ham and Spam messages.

## Limitations
- This is a college project prototype, not a production email security service.
- It analyzes email text only and does not inspect sender reputation, message headers, attachments, URLs, or a live inbox.
- Spam probability is a model estimate, not a guarantee that an email is safe.
- Flask debug mode is intended only for local development.

## Suggested future work
Authenticated user accounts, authorized mailbox integration, explainable text highlights, URL/header analysis, user feedback, and secure deployment.
