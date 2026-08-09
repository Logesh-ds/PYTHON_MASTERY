data =  [10,20,30,30,30,40,50,50,60,60,60,70,80,90,10,100,100,100,100,100,100,100,100,100,100,100]

duplicated_list = set(data)
unique = list(duplicated_list)
unique.sort()
print(unique)