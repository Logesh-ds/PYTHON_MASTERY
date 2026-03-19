#  with - by using with we don't need to use close() often.


with open("notes.txt","r") as file:
    for line in file:
        print(line.strip())