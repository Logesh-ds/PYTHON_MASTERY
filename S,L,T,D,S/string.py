driver_name = "Michel Jackson"

print(driver_name.lower())
print(driver_name.upper())
print(driver_name.capitalize())


ph_no = "9876543210"
masked = ph_no[:2]+"******"+ph_no[-2:]
print(masked)


#title()
song = "pOwerHouse"
artist = "ANIrudh RaviCHAndar"
formatted = f"{song.title()} - {artist.title()}"   # title - makes first letter of each capitalise and remaining letter small
print(formatted.strip())

#replace()
location = "chennai central"
changed_location = location.replace("chennai central","Thambaram")
print(changed_location)

#split() - spilts the string into to based on index o-1st part and 1-2nd part
message = "your uber booking id is : UB12345.Please keep it safe "
booking_id = message.split(":")[1].split(".")[0].strip()
print(booking_id)


#find()
feedback = "the driver was polite and the ride was smooth"
print("position is :",feedback.find("polite"))

name = "gowtham vasutheva menon"
initials = ".".join([word[0].upper()for word in name.split()])
print(initials)

#strip()
dirty_input = "    airport    "
clean = dirty_input.strip()
print(clean)


#count()
word1 = "the trip was amazing and the car was clean"
word_count = len(word1.split(""))
print(word_count)