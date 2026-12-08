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

# class Bank:
#     def __init__(self):
#         self.__balance = 10000

#     def withdraw(self,amount):
#         if amount <= self.__balance:
#             self.balance = self.__balance-self.amount
#             print("MONEY WITHDRAWN") 

#         else:
#             print("Insufficient amount")

#     def show_balance(Self):
#         print("Balance:", Self.__balance)        

# b1=Bank()
# b1.withdraw(2000)
# b1.show_balance()                   

# class Student:
#     def __init__(self):
#         print("Object created")

#     def __del__(Self):
#         print("Object deleted")
# s1=Student()
# del s1            

# class Employee:
#     def __init__(self,name,ID,Salary):
#         self.name=name
#         self.ID=ID
#         self.salary= Salary

#     def display(self):
#         print("Employee name:",self.name)
#         print("Employee ID:",self.ID)
#         print("Employee Salary:",self.Salary)
# e1=Employee("Name",0,2889)

# class Person:
#     def show_name(self):
#         print("MY name is vaishnavi")

# class Student(Person):
#      def show_roll(self):
#         print("My roll number is 82")

# s1=Student()
# s1.show_name()
# s1.show_roll()            
          
# class Person:
#     def display(self):
#         print("I am a person")


# class Student(Person):
#     def display(self):
#         super().display()
#         print("I am a student")


# s1 = Student()
# s1.display()

# class Number:
#     def __init__(self,value):
#         self.value = value

#     def __lt__(self, another):
#         return self.value==another.value  
        
# n1=Number(10)
# n2=Number(10)
# print(n1<n2)

# class Person:
#     def __init__(self,name):
#         self.name=name

#     def display(self): 
#         print("Name:",self.name)    

# class Student(Person):
#     def __init__(self,name,roll):
#         super().__init__(name)
#         self.roll=roll

#     def display(self):
#         super().display()
#         print("Roll number:",self.roll)


# s1= Student("Rahul",101)
# s1.display()        
    
# class  Calculator:
#     def __init__(self,value):
#         self.value=value

#     def __add__(self,another):
#         return self.value+another.value  

# n1=Calculator(15)
# n2=Calculator(25)
# print(n1+n2)      

# class Calculator:
#     @staticmethod
#     def add(a,b):
#         print("addition:",a+b)

# class Student:
#     College = "IMCC"

#     @classmethod
#     def display_collage(cls):
#         print("College:",cls.College)


# Calculator.add(10,20)
# Student.display_collage()

# class Book:
#     def __init__(Self,name,author):
#         Self.name=name
#         Self.author=author

# class Library:
#     def __init__(self):
#         self.books=[]
#         self.author=[]

#     def add_book(self,book):
#         self.books.append(book)

#     def display_books(self):
#         for book in self.book:
#             print("book name:",Book.name)    
#             print("Auhor:",Book.author)



# b1=Book("py","Jhon")
# b2=Book("JAVA","James")


# lib=Library()
# lib.add_book(b1)
# lib.add_book(b2)

# lib.display_books()

# import math

# print(math.sqrt(2))

# import random

# print(random.randint(1, 10))
# print(random.choice(["Red", "Blue", "Green"]))

# import datetime

# totday=datetime.date.today()
# print(totday)

# import random

# num = random.randint(1,100)

# print(num)

# try:
#     a = 10
#     b = 0

#     print(a / b)

# except ZeroDivisionError:
#     print("Cant divide by zero")

# finally:        
#  print("Prog complete")

# try:

#  age = 19

#  if age<18:
#     raise ValueError("Age needs to be  above 18")

# except ValueError as e:
#     print(e)

# try:
#     a = int(input("Enter n1:"))
#     b = int(input("Enter n2:"))
#     print(a/b)

# except ZeroDivisionError:
#     print("Cant divide by zero")

# finally:
#     print("Code completed")

# try:
#     a = int(input("Enter a"))
#     b = int(input("Enter b"))
#     print(a/b)

# except ZeroDivisionError:
#     print("Cant perform zerodivision")

# finally:
#     print("Code complete")

# import threading

# def task():
#     print("task is running")

# t1=threading.Thread(target=task)

# t1.start()
# t1.join()

# print("Task completed")
# import threading

# def task():
#     print("task started")

# t1=threading.Thread(target=task)

# t1.start()
# t1.join()
# t1.sleep()

# print("Task complete")

# import threading
# def task():
#     print("Task is running")

# t1=threading.Thread(target=task)
# t1.start() 
# t1.join()  

# print("Complete the program")

# import asyncio

# async def task():
#     print("Task started")
#     await asyncio.sleep(2)
#     print("Task completed")
# asyncio.run(task())

class Student:
    def __init__(self, student_id, name, age, department, marks):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.department = department
        self.marks = marks

    def display(self):
        print("ID:", self.student_id)
        print("Name:", self.name)
        print("Age:", self.age)
        print("Department:", self.department)
        print("Marks:", self.marks)

s1 = Student(101, "Rahul", 20, "MCA", 85)
s1.display()