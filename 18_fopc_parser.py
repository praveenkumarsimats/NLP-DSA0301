# Simple parser for atomic predicates and NOT/AND/OR expressions.
import re

TOKEN = re.compile(r"\s*(AND|OR|NOT|[A-Za-z_]\w*|[(),])")
def tokenize(text):
    return TOKEN.findall(text)

def parse_atom(tokens, i):
    name = tokens[i]; i += 1
    if i < len(tokens) and tokens[i] == "(":
        i += 1; args = []
        while i < len(tokens) and tokens[i] != ")":
            if tokens[i] != ",":
                args.append(tokens[i])
            i += 1
        return ("PRED", name, args), i + 1
    return ("VAR", name), i

def parse_expr(tokens, i=0):
    if tokens[i] == "NOT":
        node, j = parse_expr(tokens, i + 1)
        return ("NOT", node), j
    left, i = parse_atom(tokens, i)
    while i < len(tokens) and tokens[i] in ("AND", "OR"):
        op = tokens[i]; right, i = parse_atom(tokens, i + 1)
        left = (op, left, right)
    return left, i

expression = "Human(x) AND Mortal(x)"
tokens = tokenize(expression)
tree, _ = parse_expr(tokens)
print("Expression:", expression)
print("Parsed:", tree)
