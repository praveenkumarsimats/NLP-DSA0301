# Check subject-verb number agreement using a small CFG-style rule set.
singular_subjects = {"he", "she", "it", "the boy", "the girl"}
plural_subjects = {"they", "we", "you", "the boys", "the girls"}
singular_verbs = {"runs", "eats", "plays"}
plural_verbs = {"run", "eat", "play"}

def check(sentence):
    parts = sentence.lower().split()
    if len(parts) < 2:
        return False
    subject = " ".join(parts[:-1])
    verb = parts[-1]
    if subject in singular_subjects:
        return verb in singular_verbs
    if subject in plural_subjects:
        return verb in plural_verbs
    return False

for s in ["he runs", "they run", "he run", "the boys plays"]:
    print(s, "->", "Correct" if check(s) else "Incorrect")
