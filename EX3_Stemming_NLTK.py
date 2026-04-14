# EX3: Perform Stemming using NLTK

# Required Library:
# pip install nltk

# Run once in Python:
# import nltk
# nltk.download('punkt')

from nltk.stem import PorterStemmer
from nltk.tokenize import word_tokenize

ps = PorterStemmer()

text = input("Enter a sentence: ")

words = word_tokenize(text)

print("\nStemming Output:")
for word in words:
    print(word, "->", ps.stem(word))