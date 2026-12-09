import math
a=float(input("enter value of a"))
b=float(input("enter value of b"))
c=float(input("enter value of c"))
if a+b>c and b+c>a and c+a>b:
    s=(a+b+c)/2
    a=math.sqrt((s*(s-a)*(s-b)*(s-c)))
    print("area of scalene triangle using herons formula ",a)
else:
    print("invalid values")
