# Campus Complaint Portal

A Django app where students report campus issues and admins track and resolve them.

**Live demo:** https://gargiarora.pythonanywhere.com

## Features
- Student sign up, login and complaint tracking
- Automatic category prediction (TF-IDF + logistic regression)
- Rule-based urgency tagging
- Duplicate detection using multilingual sentence embeddings (Hinglish matching is still weak)
- Admin dashboard with search and filters

## Model
72% accuracy (5-fold cross-validation) across six categories, on 240 hand-written sample complaints. Real-world accuracy has not been tested yet.

## Run locally (Windows)
```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python train_model.py
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Tech stack
Django, scikit-learn, sentence-transformers, pandas, Bootstrap, SQLite

## Screenshots
![Student page](screenshot.png)