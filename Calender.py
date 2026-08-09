import calendar

year = int(input("enter the year: "))
month = int(input("enter the month: "))

print(calendar.month(year, month))

# needed if printing the whole year 

# print(calendar.calendar(year)) 