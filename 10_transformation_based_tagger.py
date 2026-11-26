# A tiny rule-based demonstration of transformation-based tagging.
sentence = ["They", "book", "tickets", "daily"]
tags = ["NOUN", "NOUN", "NOUN", "NOUN"]
print("Initial:", list(zip(sentence, tags)))

# Transformation: words following a pronoun are tagged as VERB in this demo.
pronouns = {"I", "you", "he", "she", "they", "we"}
for i in range(1, len(sentence)):
    if sentence[i - 1].lower() in pronouns:
        tags[i] = "VERB"

print("After rule:", list(zip(sentence, tags)))
