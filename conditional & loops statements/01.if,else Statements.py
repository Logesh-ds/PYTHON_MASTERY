marks = 75

if marks >= 90:
    print("Grade : A")

elif marks >= 70:
    print("Grade : B")

elif marks >= 50:
    print("Grade : C")
    
else :
    print("fail")
    

age = 18
has_license = 'yes'

if age >= 18 and has_license == 'yes':
        print("you can drive")
else :
        print("go and take license")
        
recharge_amount = 200
data_balance = 1.5

if recharge_amount >=399 or data_balance >= 1:
    print("you are eligible for bonus data")
else:
    print("you are not eligible")


order_amount = 1000
days = 'sat'
membership = 'no'

if order_amount >=1000 and days in['sat','sun'] or membership =='gold':
    print("20% dicount")
    
else :
    print("no discount")
    