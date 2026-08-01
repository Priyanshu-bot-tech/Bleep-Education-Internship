sentence = input("Enter a sentence: ")

lengths = [len(word) for word in sentence.split()]

print(lengths)