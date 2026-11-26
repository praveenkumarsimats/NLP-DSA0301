# Estimate local coherence using overlap of content words in adjacent sentences.
import re
text = "NLP helps computers understand language. Language contains words and meaning. Meaning is important for communication."
sentences = [s.strip() for s in re.split(r"[.!?]+", text) if s.strip()]
stop = {"the", "is", "and", "for", "a", "of", "to", "in"}
sets = []
for sentence in sentences:
    words = set(re.findall(r"[a-z]+", sentence.lower())) - stop
    sets.append(words)
scores = []
for a, b in zip(sets, sets[1:]):
    scores.append(len(a & b) / max(1, len(a | b)))
average = sum(scores) / len(scores) if scores else 0
print("Text:", text)
print("Adjacent sentence overlap:", [round(x, 2) for x in scores])
print("Coherence estimate:", round(average, 2))
