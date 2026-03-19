# class variable = shared among all instance of a class
#                  defined outside the constructer 
#                  allow you to share data among all objects created from that class


class student:
    
    class_year = 2025
    num_students = 0    
    
    def __init__(self,name,age):
        self.name = name
        self.age = age
        student.num_students += 1
        
student1 = student("spongbob", 30)
student2 = student("Patrick", 35)
student3 = student("squidward", 55)
student4 = student("sandy", 27)

print(f"my graduating class of {student.class_year} has {student.num_students} students")
print(student1.name,student1.age)
print(student2.name,student2.age)
print(student3.name,student3.age)
print(student4.name,student4.age)








