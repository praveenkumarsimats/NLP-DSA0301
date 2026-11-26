# Simplified Lesk algorithm using NLTK WordNet gloss overlap.
# Install: pip install nltk; download wordnet: nltk.download('wordnet')
from nltk.corpus import wordnet as wn
import re

def lesk(context, ambiguous):
    context_words = set(re.findall(r"\w+", context.lower()))
    best, best_score = None, -1
    for syn in wn.synsets(ambiguous):
        gloss_words = set(re.findall(r"\w+", syn.definition().lower()))
        score = len(context_words & gloss_words)
        if score > best_score:
            best, best_score = syn, score
    return best, best_score

context = "He deposited money at the bank."
sense, score = lesk(context, "bank")
print("Context:", context)
print("Best sense:", sense.name() if sense else "Not found")
print("Definition:", sense.definition() if sense else "Not found")
print("Overlap score:", score)
