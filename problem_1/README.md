# Problem Statement 1 — Solutions

Compact Python implementations for **Problem Statement 1** of the AccuKnox AI Security Engineer Trainee assignment.

## Setup

```bash
pip install -r requirements.txt
```

## Scripts & Assumptions

1. **`task1_books_api_sqlite.py`**
   - **Assumption:** Uses the public Open Library Search API (`openlibrary.org`) as the external REST API for books (`title`, `author`, `publication_year`), with an offline fallback list if the request fails.
   - Run: `python task1_books_api_sqlite.py`

2. **`task2_student_scores_chart.py`** (with **`mock_api.py`**)
   - **Assumption:** Fetches student scores from the local mock REST API (`mock_api.py` on `http://127.0.0.1:8000/scores`), with an inline fallback if the server isn't running.
   - Computes the average score and saves a bar chart to `student_scores_chart.png`.
   - Run:
     ```bash
     # Terminal 1
     python mock_api.py
     # Terminal 2
     python task2_student_scores_chart.py
     ```

3. **`task3_csv_to_sqlite.py`**
   - **Assumption:** Reads `users.csv` with `name` and `email` columns and inserts records into `users.db` using `INSERT OR IGNORE` on unique emails.
   - Run: `python task3_csv_to_sqlite.py`

## Remaining Submission Items (Personal Links)
- Link to the **most complex Python code** you have written.
- Link to the **most complex database code** you have written.
