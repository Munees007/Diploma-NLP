# EX1: Tokenization by word and sentence using spaCy

# Required Library:
# pip install spacy
# python -m spacy download en_core_web_sm

import spacy

nlp = spacy.load("en_core_web_sm")

text = input("Enter a sentence: ")

doc = nlp(text)

print("\nWord Tokenization:")
for token in doc:
    print(token.text)

print("\nSentence Tokenization:")
for sent in doc.sents:
    print(sent.text)