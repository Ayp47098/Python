# Create calculator using operators.
number_one=int(input("Enter the first number: "))
number_two=int(input("Enter the second number: "))
operator=input("Enter the operator(+,-,/,*)")
if operator=="+":
    print("Result:",number_one + number_two)
elif operator=="-":
    print("Result:",number_one - number_two)
elif operator=="*":
    print("Result:",number_one*number_two)
elif operator=="/":
        if number_two !=0:
             print("Result:",number_one / number_two)
    
        else:
            
            print("division by zero is not possible")
else:
     print("invalid operator")