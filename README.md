# InterviewIQ — Interview Performance Evaluator

An explainable, NLP-based mock interview practice app for Software Developer, Data Analyst and ML Engineer roles.

## Features
- Role-specific interview question bank
- Typed answers evaluated with word/bigram TF-IDF cosine similarity
- Concept coverage, missing technical concepts and actionable feedback
- Score breakdown, practice history, trend chart and CSV export
- Streamlit UI with SQLite local storage

> The scoring algorithm is a **baseline heuristic**, not a trained hiring model or reliable assessment of speaking ability. Concept matching is literal, so paraphrases can be missed. Reference answers are examples, not exhaustive rubrics.

## Run locally

```bash
python -m pip install -r requirements.txt
streamlit run app.py
```

## Free deployment

On [Streamlit Community Cloud](https://share.streamlit.io/) deploy `samveditaaa/InterviewIQ`, branch `main` with `app.py` as entrypoint. Persistent shared storage is **not** provided by the local SQLite file in Streamlit Cloud. Never enter private information into a public demo. For per-user permanent history, add login and a managed database.

## Tests

```bash
python -m unittest discover -s tests -v
```

## Tech stack
Python, Streamlit, scikit-learn, TF-IDF, cosine similarity, Pandas, SQLite.

**Author:** Samvedita Soumya
