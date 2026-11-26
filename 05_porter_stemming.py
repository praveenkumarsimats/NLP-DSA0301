# Install once: pip install nltk
from nltk.stem import PorterStemmer

words = ["playing", "played", "plays", "studies", "connection", "relational"]
stemmer = PorterStemmer()
for word in words:
    print(f"{word:15} -> {stemmer.stem(word)}")
