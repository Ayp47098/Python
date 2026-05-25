# Find sum of digits.
number=int(input("Enter the number: "))

total=0

while number>0:
    digit=number%10
    total=total+digit
    number=number//10
print("Sum of digits is: ",total)
