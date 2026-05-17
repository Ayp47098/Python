# Check whether character is vowel or consonant.
character=input("Enter a character:").lower()

if character in ['a','e','i','o','u']:
    print("vowel")
else:
    print("consonant")