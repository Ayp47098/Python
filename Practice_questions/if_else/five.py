# Check Armstrong number.

number=int(input("Enter the number: "))

original_number=number
total=0

#count number of digits

digits=len(str(number))

while number > 0:
    digit=number%10
    total=total+(digit**digits)
    number=number//10
if original_number==total:
    print("armstrong number")
else:
    print("Not an armstrong number")