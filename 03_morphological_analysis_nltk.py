# Install once: pip install nltk
import nltk
from nltk.stem import PorterStemmer
from nltk.tokenize import word_tokenize

# Tokenization can use punkt; this simple example uses split to avoid downloads.
text = "The students are studying languages and playing games."
stemmer = PorterStemmer()

print("Word\tStem")
for word in text.lower().replace(".", "").split():
    print(f"{word}\t{stemmer.stem(word)}")
