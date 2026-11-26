# Extract noun phrases with a simple grammar and attach meanings.
import re
lexicon = {"student": "a person who studies", "book": "a written work",
           "python": "a programming language"}
sentence = "The student reads a book about Python."
tokens = re.findall(r"[A-Za-z]+", sentence.lower())
noun_phrases = []
for i, word in enumerate(tokens):
    if word in lexicon:
        phrase = (tokens[i-1] + " " + word) if i > 0 and tokens[i-1] in {"the", "a", "an"} else word
        noun_phrases.append((phrase, lexicon[word]))
print("Sentence:", sentence)
for phrase, meaning in noun_phrases:
    print(phrase, ":", meaning)
