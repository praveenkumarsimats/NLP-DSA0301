# Build a simple parse tree for "the cat sleeps".
tree = ("S", [
    ("NP", [("Det", ["the"]), ("N", ["cat"])]),
    ("VP", [("V", ["sleeps"])])
])
def show(node, level=0):
    label, children = node
    print("  " * level + label)
    for child in children:
        if isinstance(child, tuple):
            show(child, level + 1)
        else:
            print("  " * (level + 1) + child)
print("Parse tree:")
show(tree)
