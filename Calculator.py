## easy program 
# print("enter the operator(+,-,*,/,%,**):")
# print(int(eval(input("calculation:"))))



operator=(input("enter the operator(+,-,*,/):"))
num1 = float(input("enter the number:"))
num2 = float(input("enter the number:"))

if operator =="+":
    result=num1+num2
    print(round(result,2))

elif operator =="-":
    result=num1-num2
    print(round(result,2))
    
elif operator =="*":
    result=num1*num2
    print(round(result,2))
    
elif operator =="/":
    result=num1/num2
    print(round(result,2))

else:
    print(f"{operator} is not valid ")
