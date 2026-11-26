# Rule-based dialog act recognition demo.
def dialog_act(sentence):
    s = sentence.lower().strip()
    if s.endswith("?") or s.startswith(("what", "where", "when", "why", "how")):
        return "QUESTION"
    if s.startswith(("please", "could you", "can you")):
        return "REQUEST"
    if any(x in s for x in ("hello", "hi", "good morning")):
        return "GREETING"
    if any(x in s for x in ("thank you", "thanks")):
        return "THANKS"
    return "STATEMENT"

dialog = ["Hello there!", "Can you help me?", "Please open the file.", "Thank you."]
for line in dialog:
    print(line, "->", dialog_act(line))
