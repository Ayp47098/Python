side_one=int(input("Enter the side one of the triangle: " ))
side_two=int(input("Enter the side two of the triangle: " ))
side_three=int(input("Enter the side three of the triangle: " ))


if side_one+side_two+side_three==180 and side_one > 0 and side_two > 0 and side_three > 0:
    print("Triangle is valid")
else:
    print("Triangle is not valid")