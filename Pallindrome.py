name = input("enter any word: ")

reverse = name[::-1]

if name == reverse:
    print("it is a pallindrome")
else:
    print("it is not a pallindrome")