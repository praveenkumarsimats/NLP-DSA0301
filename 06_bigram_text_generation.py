import random
from collections import defaultdict

text = "we enjoy natural language processing and we enjoy python"
tokens = text.split()
bigrams = defaultdict(list)
for first, second in zip(tokens, tokens[1:]):
    bigrams[first].append(second)

random.seed(2)
word = "we"
generated = [word]
for _ in range(9):
    choices = bigrams.get(word)
    if not choices:
        break
    word = random.choice(choices)
    generated.append(word)
print("Training text:", text)
print("Generated text:", " ".join(generated))
