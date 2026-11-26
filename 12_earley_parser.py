# Compact Earley recognizer. Grammar: S -> NP VP; NP -> Det N; VP -> V NP
grammar = {"S": [["NP", "VP"]], "NP": [["Det", "N"]],
           "VP": [["V", "NP"]], "Det": [["the"], ["a"]],
           "N": [["boy"], ["ball"]], "V": [["sees"]]}
tokens = "the boy sees a ball".split()
chart = [set() for _ in range(len(tokens) + 1)]
# State = (lhs, rhs tuple, dot, start)
chart[0].add(("S0", ("S",), 0, 0))
for i in range(len(tokens) + 1):
    changed = True
    while changed:
        changed = False
        for lhs, rhs, dot, start in list(chart[i]):
            if dot < len(rhs):
                nxt = rhs[dot]
                if nxt in grammar:  # predictor
                    for prod in grammar[nxt]:
                        st = (nxt, tuple(prod), 0, i)
                        if st not in chart[i]:
                            chart[i].add(st); changed = True
                elif i < len(tokens) and nxt == tokens[i]:  # scanner
                    chart[i + 1].add((lhs, rhs, dot + 1, start))
            else:  # completer
                for plhs, prhs, pdot, pstart in list(chart[start]):
                    if pdot < len(prhs) and prhs[pdot] == lhs:
                        st = (plhs, prhs, pdot + 1, pstart)
                        if st not in chart[i]:
                            chart[i].add(st); changed = True
accepted = ("S0", ("S",), 1, 0) in chart[len(tokens)]
print("Sentence:", " ".join(tokens))
print("Accepted by Earley parser:", accepted)
