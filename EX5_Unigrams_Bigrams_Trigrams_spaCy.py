# EX5: Find Unigrams, Bigrams and Trigrams using spaCy

# Required Library:
# pip install spacy
# python -m spacy download en_core_web_sm

import spacy

nlp = spacy.load("en_core_web_sm")

text = input("Enter a sentence: ")

doc = nlp(text)

words = [token.text for token in doc]

print("\nUnigrams:", words)

bigrams = [(words[i], words[i+1]) for i in range(len(words)-1)]
print("Bigrams:", bigrams)

trigrams = [(words[i], words[i+1], words[i+2]) for i in range(len(words)-2)]
print("Trigrams:", trigrams)