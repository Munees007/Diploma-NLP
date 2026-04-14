# EX10: Sentiment Analysis using TextBlob

# Required Library:
# pip install textblob

from textblob import TextBlob

text = input("Enter a sentence: ")

blob = TextBlob(text)

print("\nSentiment Polarity:", blob.sentiment.polarity)
print("Sentiment Subjectivity:", blob.sentiment.subjectivity)