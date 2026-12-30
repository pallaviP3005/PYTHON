# Factorial using iteration and recursion

n = int(input("Enter a number: "))

# Without Recursion
fact = 1
for i in range(1, n+1):
    fact = fact * i

print("Factorial without recursion:", fact)

# With Recursion
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n-1)

print("Factorial with recursion:", factorial(n))
