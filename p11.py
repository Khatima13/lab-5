text = input("Enter text: ")

text = text.lower()

frequency = {}

for ch in text:
    if ch.isalpha():
        if ch in frequency:
            frequency[ch] = frequency[ch] + 1
        else:
            frequency[ch] = 1

print("\nCharacter Frequencies:")
for ch in sorted(frequency):
    print(ch, ":", frequency[ch])