# EX2: Eliminate Stop Words using spaCy

# Required Library:
# pip install spacy
# python -m spacy download en_core_web_sm

import spacy

nlp = spacy.load("en_core_web_sm")

text = input("Enter a sentence: ")

doc = nlp(text)

filtered_words = [token.text for token in doc if not token.is_stop]

print("\nAfter removing stop words:")
print(filtered_words)