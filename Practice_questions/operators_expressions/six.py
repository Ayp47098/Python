# Find percentage and grade of student.
maths=float(input("Enter the marks of maths: "))
science=float(input("Enter the marks of science: "))
english=float(input("Enter the marks of english:"))
computer=float(input("Enter the marks of computer:"))
history=float(input("Enter the marks of history:"))

total=maths+science+english+computer+history
percentage=(total/500)*100

print("total marks:",total)
print("percentage:",percentage)

if percentage>=90:
    print("Grade:A")
elif percentage>=75:
    print("Grade:B")
elif percentage>=60:
    print("Grade:C")
elif percentage>=40:
    print("Grade:D")
else:
    print("Grade:Fail")