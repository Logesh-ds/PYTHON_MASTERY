# solution 1
# swapping two numbers without using a third variable

a = int(input("Enter first number (a): "))
b = int(input("Enter second number (b): "))

print("Before swapping: a =", a, "b =", b)

# Swapping logic
a = a + b  # a now becomes 15
b = a - b  # b becomes 5 (15 - 10)
a = a - b  # a becomes 10 (15 - 5)

print("After swapping: a =", a, "b =", b)

# solution 2

# a = 10
# b = 5

# a,b = b,a
# print("After swapping: a =", a, "b =", b)