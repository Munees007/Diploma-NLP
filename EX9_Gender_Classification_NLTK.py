# EX9: Gender Classification using NLTK

# Required Library:
# pip install nltk

# Run once:
# import nltk
# nltk.download('names')

import nltk
from nltk.corpus import names
import random

def gender_features(word):
    return {'last_letter': word[-1]}

male_names = [(name, 'male') for name in names.words('male.txt')]
female_names = [(name, 'female') for name in names.words('female.txt')]

all_names = male_names + female_names
random.shuffle(all_names)

features = [(gender_features(n), gender) for (n, gender) in all_names]

train_set = features[500:]
test_set = features[:500]

classifier = nltk.NaiveBayesClassifier.train(train_set)

name = input("Enter a name: ")

print("\nGender Prediction:", classifier.classify(gender_features(name)))