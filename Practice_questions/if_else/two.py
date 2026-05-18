# Find largest among 4 numbers.
number_one=int(input("Enter the first number: "))
number_two=int(input("Enter the second number: "))
number_three=int(input("Enter the third number: "))
number_four=int(input("Enter the fourth number: "))

if number_one == number_two == number_three == number_four:
    print("All numbers are equal,\nPlease add different number")
elif number_two >= number_one and number_two >= number_three and number_two >= number_four:
    print("Number two is the greatest")
elif number_three >= number_two and number_three >= number_one and number_three >= number_four:
    print("Number three is the greatest")
else:
    print("Number four is the greatest")
