# Tiny PCFG: choose the most likely parse rule for a simple sentence.
rules = {
    "S": [(["NP", "VP"], 1.0)],
    "NP": [(["Det", "N"], 0.8), (["N"], 0.2)],
    "VP": [(["V", "NP"], 0.7), (["V"], 0.3)]
}
sentence = "the dog sees cat"
parse_probability = 1.0
chosen = []
for lhs in ["S", "NP", "VP", "NP"]:
    options = rules.get(lhs, [])
    if options:
        rhs, prob = max(options, key=lambda item: item[1])
        chosen.append(f"{lhs} -> {' '.join(rhs)} ({prob})")
        parse_probability *= prob
print("Sentence:", sentence)
print("Most likely rules:")
print("\n".join(chosen))
print("Rule probability product:", round(parse_probability, 4))
