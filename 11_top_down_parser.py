# Recursive-descent top-down parser for: S -> NP VP; NP -> Det N; VP -> V NP
grammar = {
    "S": [["NP", "VP"]],
    "NP": [["Det", "N"]],
    "VP": [["V", "NP"]],
    "Det": [["the"], ["a"]],
    "N": [["boy"], ["girl"], ["ball"]],
    "V": [["sees"], ["likes"]]
}

def parse(symbol, tokens, pos=0):
    trees = []
    for rule in grammar[symbol]:
        states = [( [], pos )]
        for part in rule:
            new_states = []
            for children, p in states:
                if part in grammar and part[0].isupper():
                    for tree, end in parse(part, tokens, p):
                        new_states.append((children + [tree], end))
                elif p < len(tokens) and tokens[p] == part:
                    new_states.append((children + [part], p + 1))
            states = new_states
        trees.extend(( [symbol] + children, end) for children, end in states)
    return trees

tokens = "the boy sees a ball".split()
results = [tree for tree, end in parse("S", tokens) if end == len(tokens)]
print("Sentence:", " ".join(tokens))
print("Parse:", results[0] if results else "No parse")
