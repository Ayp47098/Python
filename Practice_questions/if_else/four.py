# Check palindrome number
number=int(input("Enter the number: "))

# if number == number[::1]:
#     print("Palindrome number")
# else:
#     print("It's not a palindrome number")
# [start:end:stop] slicing in python

#another way to solve this problem

original_number=number
reverse=0
# // floor divsion operator is for finding quotient let's suppose 121//10==12
# % this operator is used for finding remainder

while number > 0:
    digit=number%10
    reverse=reverse*10+digit
    number=number//10
if original_number==reverse:
    print("Palindrome number")
else:
    print("Not a Palindrome number")