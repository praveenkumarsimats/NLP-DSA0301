# Install once: pip install nltk
# First run may need: nltk.download('averaged_perceptron_tagger_eng')
import nltk

sentence = "The quick student writes Python programs"
tokens = nltk.word_tokenize(sentence) if hasattr(nltk, "word_tokenize") else sentence.split()
try:
    tagged = nltk.pos_tag(tokens)
except LookupError:
    print("NLTK POS model is missing. Run:")
    print("import nltk; nltk.download('averaged_perceptron_tagger_eng')")
    raise
print(tagged)
