# Very simple pronoun reference resolution using the latest named person.
text = "Ravi met Arun. He gave him a book."
names = ["Ravi", "Arun"]
last_name = names[-1]
print("Text:", text)
print("He ->", last_name, "(nearest-name heuristic)")
print("him ->", names[0], "(illustrative heuristic)")
print("Note: Real reference resolution needs context and grammar.")
