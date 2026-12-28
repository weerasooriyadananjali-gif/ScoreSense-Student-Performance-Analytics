# ScoreSense: Student Performance Analytics

A web app to manage student marks and analyse performance.

## Features
- Add, edit, delete, search and CSV import, saved in SQLite
- Dashboard, leaderboard, subject statistics and mark heatmap
- Student profile with comparison radar and What-if simulator
- Support planner and K-Means learning groups
- Progress page: term-to-term improvement and drop
- Welcome banner and one-click demo data
- CSV class and student reports

## Grading
A: 75+, B: 65+, C: 50+, S: 35+, F: below 35.
Failing any subject gives an overall F. Change rules in `config.py`.

## Run it
    python -m venv .venv
    .venv\Scripts\activate        (Mac/Linux: source .venv/bin/activate)
    pip install -r requirements.txt
    streamlit run app.py

Then open Students > Import CSV and choose `data/sample_students.csv`.

## Test
    python -m pytest

## Screenshots
Save images of the Overview, Student profile and Support planner pages in `screenshots/` and link them here.

## GitHub
    git init
    git add .
    git commit -m "Add student performance analytics app"
    git branch -M main
    git remote add origin <your-repository-url>
    git push -u origin main
