# Reverse a string.
text=input("Enter a string: ")
reverse=""

for char in text:
    reverse=char +reverse
print("Reversed string is :",reverse)

#alternative method [::-1] also reverses the string [start:end:stop]