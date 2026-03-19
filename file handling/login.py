feedback = input("Enter your feedback:")

with open("feedback_log.txt","a") as log:
    log.write(feedback + "\n")
    print()
    
print("Thanks! your feedback is saved")
    