import time
correct_pin = '4324'
entered_pin = ''

while entered_pin !=correct_pin:
    entered_pin = input("enter your 4 digit pin:")
    if entered_pin == correct_pin:
        break
    else:
        
        time.sleep(0.75)
        print("try again!")

    
print("checking...")
time.sleep(1.99)
print("access granted")
