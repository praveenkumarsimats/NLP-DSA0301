def plural(noun):
    lower = noun.lower()
    if lower.endswith(("s", "x", "z", "ch", "sh")):
        return noun + "es"
    if len(noun) > 1 and lower.endswith("y") and lower[-2] not in "aeiou":
        return noun[:-1] + "ies"
    return noun + "s"

nouns = ["cat", "bus", "box", "baby", "dish"]
for noun in nouns:
    print(noun, "->", plural(noun))
