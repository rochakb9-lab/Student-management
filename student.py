
students = list()

def add_student(names,age):
    student = {
        "name" : names,
        "age" : age
    } 
    students.append(student)
    print("Student added successfully!")

name = input("Enter your name: ")
age = input("Enter your age: ")

add_student(name,age)





