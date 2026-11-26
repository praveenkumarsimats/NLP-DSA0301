import re

text = "NLP is interesting. Python makes NLP easier. Contact: student@example.com"
pattern = r"\bNLP\b"

print("Text:", text)
print("Match:", re.match(r"NLP", text))
print("Search:", re.search(pattern, text).group())
print("All words:", re.findall(r"\b[A-Za-z]+\b", text))
print("Email:", re.findall(r"[\w.-]+@[\w.-]+\.\w+", text))
