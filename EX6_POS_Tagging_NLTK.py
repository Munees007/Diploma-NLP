# EX6: Perform Parts of Speech Tagging using NLTK

# Required Library:
# pip install nltk

# Run once in Python:
# import nltk
# nltk.download('punkt')
# nltk.download('averaged_perceptron_tagger_eng')

import nltk
from nltk.tokenize import word_tokenize

text = input("Enter a sentence: ")

words = word_tokenize(text)

pos_tags = nltk.pos_tag(words)

print("\nPOS Tagging:")
for word, tag in pos_tags:
    print(word, "->", tag)