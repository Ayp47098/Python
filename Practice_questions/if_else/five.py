number=int(input("Enter the number: "))
original_number=number
total=0

digits=len(str(number)) #count number of digits
while number > 0:
    digit=number%10
    total=total+(digit**digits)
    number=number//10

if original_number==total:
    print("Armstrong number")
else:
    print("Not an armstrong number")