# Install: pip install scikit-learn
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

docs = [
    "Natural language processing studies human language.",
    "Python is used for machine learning.",
    "Text retrieval ranks documents for a query."
]
query = "language processing"
vectorizer = TfidfVectorizer()
matrix = vectorizer.fit_transform(docs + [query])
scores = cosine_similarity(matrix[-1], matrix[:-1]).flatten()
for idx in scores.argsort()[::-1]:
    print(f"Document {idx + 1}: score={scores[idx]:.3f} | {docs[idx]}")
