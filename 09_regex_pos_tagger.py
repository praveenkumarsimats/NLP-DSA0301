import re

patterns = [
    (r".*ing$", "VERB"),
    (r".*ly$", "ADV"),
    (r".*ous$", "ADJ"),
    (r".*s$", "NOUN-PL"),
    (r".*", "NOUN")
]
def tag(word):
    for pattern, label in patterns:
        if re.fullmatch(pattern, word.lower()):
            return label

for word in ["walking", "slowly", "famous", "books", "student"]:
    print(word, "->", tag(word))
