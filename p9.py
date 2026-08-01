sentence = input("Enter a sentence: ")

sentence = sentence.lower()
words = sentence.split()

frequency = {}

for word in words:
    if word in frequency:
        frequency[word] = frequency[word] + 1
    else:
        frequency[word] = 1

print("\nWord Frequencies:")
for word in frequency:
    print(word, ":", frequency[word])