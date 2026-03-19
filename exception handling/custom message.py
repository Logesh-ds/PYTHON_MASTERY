try:
    num = int(input("Enter a number: "))
    
    if num < 0:
        raise Exception("Negative number not allowed!")
    
    print("You entered:", num)

except Exception as e:
    print("Error:", e)