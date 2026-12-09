
import math
p=int(input(" enter principle value  " ))
r=float(input(" enter the annual intrest "))
t=int(input("enter the time in years"))
n=int(input("enter no.of times intrest compound per year"))
a=p*(1+r/n)**(n*t)
ci=a-p
print("final amount",a)
print("intrest earned only",ci)
