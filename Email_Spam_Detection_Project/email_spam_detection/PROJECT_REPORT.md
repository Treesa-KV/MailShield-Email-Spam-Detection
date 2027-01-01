# Major Project Synopsis — MailShield: Email Spam Detection Using Machine Learning

## Abstract
MailShield is a web-based machine-learning prototype that identifies email text likely to be spam. It uses TF-IDF feature extraction and a Logistic Regression classifier. The application accepts email text through a browser, supports CSV batch scanning, records prediction history in SQLite, and displays the prediction with an estimated spam probability. Model evaluation metrics and comparison results are not included in the application.

## Problem Statement
Unwanted and fraudulent messages consume users' time and may contain misleading offers or links. Manual identification can be difficult. The project provides a simple interface that classifies email text as Spam or Ham (normal email).

## Objectives
1. Prepare and validate a labeled text dataset.
2. Convert email text into TF-IDF features.
3. Train a Logistic Regression classification model.
4. Build a browser-based email analysis interface.
5. Enable batch CSV classification.
6. Maintain local prediction history.

## Modules
- Dataset loading and validation
- Text preprocessing and TF-IDF feature extraction
- Logistic Regression model training
- Single email prediction
- CSV bulk prediction
- Dashboard and SQLite prediction history

## Technology Stack
Python, Flask, Pandas, Scikit-learn, TF-IDF, Logistic Regression, Joblib, SQLite, HTML, CSS, and JavaScript.

## System Workflow
Labeled dataset → data validation and cleaning → TF-IDF feature extraction → Logistic Regression training → save trained model → enter email text or upload CSV → prediction as Spam or Ham → display result and estimated spam probability → save scan history.

## Limitations and Future Enhancements
The current system analyzes email subject and body text only and does not connect to a real mailbox. It does not inspect sender identity, headers, attachments, or link reputation. Future improvements include authenticated accounts, authorized mailbox integration, larger datasets, URL and header analysis, explainability, user feedback, and secure deployment.

## Dataset Acknowledgement
If the UCI SMS Spam Collection is used, cite: Almeida, T. A. and Hidalgo, J. M. (2011), SMS Spam Collection, UCI Machine Learning Repository, DOI: https://doi.org/10.24432/C5CC84. Verify the repository's current license and dataset conditions when distributing the project.
