# Count positive and negative numbers in list.
numbers=[10,-5,7,-2,0,15,-8]

positive=0
negative=0

for num in numbers:
    if num > 0:
        positive=positive+1
    elif num <0:
        negative=negative+1
print("Positive number:",positive)
print("Negative number:",negative)