num = 7

for i in range(num):
    print("*"*i)
print()

for i in range(num):
    print(" " * (num-i-1),"*" * i)
print()
    

for i in range(num):
    print("*"*(num-i-1))
print()
    

for i in range(num):
    print(" " * (num-i-1),"*" * (2*i+1))
print()