# Count vowels and consonants.

text=input("Enter a string: ").lower()

vowels=0
consonants=0
for char in text:
    if char.isalpha():
        if char in "aeiou":
            vowels=vowels+1
        else:
            consonants=consonants+1

print("Vowels:",vowels)
print("Consonants:",consonants)