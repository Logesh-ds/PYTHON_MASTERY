weight = float(input("enter your weight:"))
unit = input("kg or pounds(K/L):")

if unit =="K" or unit =="k":
    weight=weight * 2.205
    print(f"you are {round(weight)}lbs")

elif unit =="L" or unit =="l":
    weight=weight / 2.205
    print(f"you are {round(weight)}kgs")

else:
    print(unit,"was not valid")
