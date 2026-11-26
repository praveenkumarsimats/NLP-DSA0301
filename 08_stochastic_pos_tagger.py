from collections import Counter, defaultdict

training = [
    [("I", "PRON"), ("love", "VERB"), ("NLP", "NOUN")],
    [("Python", "NOUN"), ("is", "VERB"), ("useful", "ADJ")],
    [("students", "NOUN"), ("learn", "VERB"), ("quickly", "ADV")]
]
counts = defaultdict(Counter)
for sentence in training:
    for word, tag in sentence:
        counts[word.lower()][tag] += 1

def tag_word(word):
    if word.lower() in counts:
        return counts[word.lower()].most_common(1)[0][0]
    return "NOUN"  # default for unseen words

sentence = "I love Python"
print([(w, tag_word(w)) for w in sentence.split()])
