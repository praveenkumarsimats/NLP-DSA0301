NLP PYTHON LAB PROGRAMS (1–26)
=================================

This ZIP contains:
- 26 Python source programs (.py)
- 26 sample console output text files (.txt)
- 26 sample output images (.png) in Output_Images/

HOW TO RUN
1. Install Python 3.10 or later.
2. Open a terminal in this folder.
3. Run a program, for example:
       python 01_regular_expressions.py

OPTIONAL LIBRARIES
Install only the libraries needed for the program you want to run:
    pip install nltk
    pip install spacy
    python -m spacy download en_core_web_sm
    pip install scikit-learn
    pip install openai
    pip install transformers torch sentencepiece

NLTK DATA
Some NLTK examples require downloadable datasets/models:
    python -c "import nltk; nltk.download('wordnet'); nltk.download('averaged_perceptron_tagger_eng')"

PROGRAM NOTES
- Programs 1, 2, 4, 6, 8–15, 18, 21–24 use built-in Python (or are self-contained demos).
- Programs 3, 5, 7, 17, 19 use NLTK.
- Program 16 uses spaCy and the en_core_web_sm model.
- Program 20 uses scikit-learn.
- Program 25 calls the OpenAI API. Set OPENAI_API_KEY before running. The GPT-3.5 instruct model may not be available to every API account; model access and billing are controlled by OpenAI.
- Program 26 downloads a Hugging Face translation model on first run and needs internet access and sufficient memory.

IMPORTANT
The PNG files are sample output/reference images, not screenshots captured from every user's computer. Output from NLP libraries and online models can vary by installed version, model, API access, and network availability. Some programs use intentionally small teaching examples rather than production-grade NLP systems.
