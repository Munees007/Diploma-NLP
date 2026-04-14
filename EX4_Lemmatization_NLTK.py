# EX4: Perform Lemmatization using NLTK

# Required Library:
# pip install nltk

# Run once in Python:
# import nltk
# nltk.download('punkt')
# nltk.download('wordnet')

from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize

lemmatizer = WordNetLemmatizer()

text = input("Enter a sentence: ")

words = word_tokenize(text)

print("\nLemmatization Output:")
for word in words:
    print(word, "->", lemmatizer.lemmatize(word))