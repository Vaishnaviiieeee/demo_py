# class student:

#     def __init__(self):
#         self.name = "vaishnavi"
#         self.rollno = 84


#     def display(self):
#         print("Hello student")

# s1 = student()

# print(s1.name)
# print(s1.rollno)

# class student:
#     def __init__ (self, name, rollno, marks,course):
#         self.name = name
#         self.rollno = rollno
#         self.marks = marks
#         self.course = course

#     def display(self):
#         print("Student name:", self.name)
#         print("Student roll number:", self.rollno)
#         print("Student marks:", self.marks)
#         print("Student Course:", self.course)

# s1 = student("Vaishnavi", 84,90,"MCA")

# s1.display()

# class Employee:

#     def __init__(self,name, ID, salary):
#         self.name = name
#         self.ID = ID
#         self.salary = salary

#     def display(self):
#         print("Employee name:",self.name)    
#         print("Employee ID:",self.ID)    
#         print("Employee salary:",self.salary)    

# e1 = Employee("Rahul",101,2500)

# e1.display()

# class Employee:

#     def set_details(self, name, ID, salary):
#         self.name = name
#         self.ID = ID
#         self.salary = salary

#     def display(self):
#         print("Employee name:",self.name)    
#         print("Employee ID:",self.ID)    
#         print("Employee salary:",self.salary)    

# e1 = Employee()

# e1.set_details("Rahul", 101, 25000)

# e1.display()

# class Student:

#     def set_details(self, name, age):
#         self.name = name
#         self.age = age

#     def display(self):
#         print("Name:",self.name)
#         print("Age:",self.age)

# s1 = Student()

# s1.set_details("Amit", 20)

# s1.display()

# class liabrary:

#     def set_details(self,name,author,price):
#         self.name=name
#         self.author=author
#         self.price=price

#     def display(self):
#         print("Book name:",self.name)
#         print("Author:",self.author)
#         print("Price:",self.price)    

# b1 = liabrary()
# b1.set_details("Python Basics","Jhon",450)

# b2 = liabrary()
# b2.set_details("Java Programming","Smith",550)

# b1.display()
# b2.display()

# Setter
# class Student:
#     def set_name(self,name):
#         self.name = name

#     def get_name(self):
#         return self.name    

# s1 = Student()
# s1.set_name("Vaishnavi")
# print(s1.get_name())

# class Student:
#     def set_name(self,name):
#         self.name = name
#     def get_name(self):
#         return self.name
# s1=Student()
# s1.set_name("Vaishnavi")
# print(s1.get_name())       

class Bank:
    def __init__(self):
        self.__balance = 10000

    def withdraw(self,amount):
        if amount <= self.__balance:
            self.balance = self.__balance-self.amount
            print("MONEY WITHDRAWN") 

        else:
            print("Insufficient amount")

    def show_balance(Self):
        print("Balance:", Self.__balance)        

b1=Bank()
b1.withdraw(2000)
b1.show_balance()                   