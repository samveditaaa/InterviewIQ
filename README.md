# InterviewIQ — Mock Interview Studio

**A professional, self-paced technical mock interview web application.**

InterviewIQ helps candidates practice answering interview questions across 10 career tracks. It presents multiple prompts in sequence, withholds results until the round ends, and generates a detailed scorecard for review.

## Features
- **10 interview tracks**: Software Developer, Frontend Developer, Backend Developer, Data Analyst, ML Engineer, Data Engineer, QA Engineer, DevOps / Cloud Engineer, Cybersecurity Analyst, Product / Business Analyst.
- **80 original technical questions** (eight per track) with representative answer references and learning concepts.
- **Mock interview rounds** with 7 or 8 randomly selected questions, one question per screen, and progress tracking.
- **Final performance review** with average heuristic score, concept coverage, per-question feedback, sample answers and CSV export.
- **Responsive Streamlit interface**, with a professional interview setup screen and no feedback spoilers between questions.
- Session-only answers: this version does **not** write interview responses into the former shared SQLite history.

## Run locally
```bash
python -m pip install -r requirements.txt
streamlit run app.py
```

## Free hosting
Sign into [Streamlit Community Cloud](https://share.streamlit.io/), choose *Create app*, then select repository `samveditaaa/InterviewIQ`, branch `main`, entrypoint `app.py`. If previously deployed, Community Cloud normally redeploys updated `main` branch commits.

## Scoring limitations
This is an explainable baseline NLP exercise, **not** an AI recruiter, voice interview simulator, or validated estimate of interview success. TF-IDF cosine similarity and exact term coverage can undervalue correct paraphrases. Scorecard feedback is intended for learning only.

## Question-bank references
Topics were chosen with reference to occupational responsibilities and professional learning curricula. **All interview prompts and reference answers were independently authored**, not copied from third-party interview question collections.

- [O*NET — Software Developers](https://www.onetonline.org/link/summary/15-1252.00)
- [O*NET — Data Scientists](https://www.onetonline.org/link/summary/15-2051.00)
- [Microsoft Learn — Data Engineering](https://learn.microsoft.com/en-us/training/paths/get-started-data-engineering/)

## Source files
- `app.py`: multi-question Streamlit interview experience
- `questions.py`: 80 questions and reference concepts
- `evaluator.py`: baseline TF-IDF scoring
- `tests/test_evaluator.py`: evaluator unit tests
- `requirements.txt`: runtime dependencies
- `history.py`: legacy optional SQLite history module; not used by the new mock session

**Author: Samvedita Soumya**
