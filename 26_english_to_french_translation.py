# Install: pip install transformers torch sentencepiece
# First run downloads the translation model from Hugging Face.
from transformers import pipeline

translator = pipeline("translation", model="Helsinki-NLP/opus-mt-en-fr")
text = "Natural language processing is useful."
result = translator(text, max_length=100)
print("English:", text)
print("French:", result[0]["translation_text"])
