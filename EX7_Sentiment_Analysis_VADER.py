# EX7: Perform Sentiment Analysis using VADER

# Required Library:
# pip install nltk

# Run once in Python:
# import nltk
# nltk.download('vader_lexicon')

from nltk.sentiment import SentimentIntensityAnalyzer

sia = SentimentIntensityAnalyzer()

text = input("Enter a sentence: ")

score = sia.polarity_scores(text)

print("\nSentiment Score:")
print(score)