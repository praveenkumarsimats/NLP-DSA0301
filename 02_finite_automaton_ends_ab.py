def ends_with_ab(text):
    # DFA states: q0=start, q1=last char was a, q2=string ends in ab
    state = "q0"
    for ch in text:
        if state == "q0":
            state = "q1" if ch == "a" else "q0"
        elif state == "q1":
            state = "q2" if ch == "b" else ("q1" if ch == "a" else "q0")
        else:  # q2
            state = "q1" if ch == "a" else "q0"
    return state == "q2"

for word in ["ab", "aab", "abab", "aba", "abb", "hello"]:
    print(f"{word:6} ->", "Accepted" if ends_with_ab(word) else "Rejected")
