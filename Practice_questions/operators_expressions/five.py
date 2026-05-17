# Find roots of quadratic equation.
import math 
a=float(input("Enter the value of a: "))
b=float(input("Enter the value of b: "))
c=float(input("Enter the value of c: "))

discriminant=(b**2)-(4*a*c)
root_one=(-b+math.sqrt(discriminant))/(2*a)
root_two=(-b-math.sqrt(discriminant))/(2*a)

print("First Root:",root_one)
print("Second Root:",root_two)