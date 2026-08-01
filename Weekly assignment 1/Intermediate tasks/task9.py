def longest(sentence):
    words = sentence.split()
    return max(words, key=len)

sentence = input("Enter a sentence: ")

print(longest(sentence))