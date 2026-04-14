# EX8: Find Synsets using WordNet (NLTK)

# Required Library:
# pip install nltk

# Run once:
# import nltk
# nltk.download('wordnet')

from nltk.corpus import wordnet

word = input("Enter a word: ")

synsets = wordnet.synsets(word)

if synsets:
    syn = synsets[0]
    print("\nSynset Name:", syn.name())
    print("Meaning:", syn.definition())

    # Handle example properly
    if syn.examples():
        print("Example:", syn.examples())
    else:
        print("Example: No example available")

else:
    print("No synsets found")