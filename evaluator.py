"""Deterministic, explainable baseline evaluator; not a human interview judge."""
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def evaluate_answer(answer: str, reference: str, concepts: list[str]) -> dict:
    answer = answer.strip()
    if not answer:
        raise ValueError('Please enter an answer before evaluating.')
    normalized = re.sub(r'\s+', ' ', answer.lower())
    found = [c for c in concepts if re.search(r'(?<!\w)' + re.escape(c.lower()) + r'(?!\w)', normalized)]
    missing = [c for c in concepts if c not in found]
    vectorizer = TfidfVectorizer(ngram_range=(1, 2), stop_words='english')
    try:
        vectors = vectorizer.fit_transform([reference, answer])
        similarity = float(cosine_similarity(vectors[0:1], vectors[1:2])[0, 0])
    except ValueError:
        similarity = 0.0
    concept_coverage = len(found) / len(concepts) if concepts else 1.0
    score = round(100 * (0.65 * similarity + 0.35 * concept_coverage))
    if score >= 75:
        feedback = 'Your answer covers the reference reasonably well. Add a concise example to strengthen it.'
    elif score >= 45:
        feedback = 'Good start. Make the explanation more specific and address the missing technical concepts.'
    else:
        feedback = 'Your answer needs more of the key technical ideas. Review the reference answer and try again.'
    return {'score':score,'similarity_pct':round(similarity*100,1),
            'concept_coverage_pct':round(concept_coverage*100,1),
            'found':found,'missing':missing,'feedback':feedback}
