# Print all Armstrong numbers between 1–1000.
for number in range(1,1101):
    temp=number
    total=0
    while temp>0:
        digit=temp%10
        total=total+(digit**3)
        temp=temp//10
    if total==number:
        print(number)