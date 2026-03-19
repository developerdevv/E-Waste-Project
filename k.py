# class Marks:
#     def __init__(self):
#         self.a = int(input("Enter a value"))
#         self.b = int(input("Enter a value"))
#         self.c = int(input("Enter a value"))
#         self.d = int(input("Enter a value"))
#         self.e = int(input("Enter a value"))

#     def total(self):
#         print(self.a+self.b+self.c+self.d+self.e)

#     def average(self):
#         print((self.a+self.b+self.c+self.d+self.e)/5)

# s = Marks()
# s.total()
# s.average()                
    

class BankAccount:
    def __init__(self,name,balance):
        self.name = name
        self.__balance = balance

    def deposit(self,amount):
        self.amount = amount  
        if self.amount>0:
            self.__balance += self.amount
        return f"amount deposited: {self.amount}"


    def withdraw(self,amount):
        self.amount = amount
        if self.balance >= self.amount:
             self.__balance -= self.amount
             return f"amount withdrawn: {self.amount}"
        else:
           return f"Invalid Amount"

    def display(self):
        return f"total balance is: {self.__balance}"

b = BankAccount("bob",1000)
b.deposit(500)
b.withdraw(1200)
b.display()        



# class Student:
#     def __init__(self,name):
#         self.name = name
#         self.m1 = int(input("Enter a value"))
#         self.m2 = int(input("Enter a value"))
#         self.m3 = int(input("Enter a value"))
#         self.m4 = int(input("Enter a value"))
#         self.m5 = int(input("Enter a value"))
#         self.l = [self.m1, self.m2, self.m3, self.m4, self.m5]

#     def total(self):
#         s=0
#         for i in self.l:
#             s+=i
#         print(s)

#     def average(self):
#         print((self.m1+self.m2+self.m3+self.m4+self.m5)/5)  


#     def grade(self):
#         average=(self.m1+self.m2+self.m3+self.m4+self.m5)/5
#         if average>=90:
#             print("Grade A")

#         elif average>=75 and self.average<=90:
#             print("Grade B")

#         elif average>=50 and self.average<=75:
#             print("Grade C")    

#         else:
#             print("Fail")       

# z=Student("bob")
# z.total()
# z.average()
# z.grade()         


# n = int(input("Enter an Integer"))
# for i in range(1,11):
#     print(n, "x" ,i, "=" ,n*i)


n = int(input("Enter an Integer: "))
f=1
for i in range(1,n+1):
    f*=i
print(f)


# n = int(input("Enter an Integer: "))
# n = abs(n)
# if n==0:
#     print("1")

# else:
#     a=0
#     while n>0:
#         n=n//10
#         a+=1
# print(a)


# n = int(input("Enter an Integer: "))
# n = abs(n)
# if n==0:
#     print("0")

# else:
#     a=0
#     while n>0:
#         x=n%10
#         a+=x
#         n=n//10


#     print(a)


# for i in range(1,6):
#   print(i, end=" ")


# for i in range(1,6):
#     print(i**2, end=" ")


# for i in range(1,11):
#     if i % 2 == 0:
#         print(i, end=" ")


# total = 0
# for i in range(1,1001):
#     total += i
# print(total)

# word = "ishii"
# for i in range(len(word)-1,-1,-1):
#     print(word[i],end=" ")

# vowels = "aeiouAEIOU"
# word = "dev"
# count = 0
# for i in word:
#     if i in vowels:
#         count += 1
# print(count)

a = 0
b = 1
print(a,b,end=" ")

for i in range(10):
    next = a + b
    print(next,end=" ")
    a,b = b,next

num = 10
factorial = 1

for i in range(1,num + 1):
    factorial *= i
print(factorial)

# a=10
# while a<=15:
#     print(a, end=" ")
#     a += 1

# a=1
# while a<=5:
#     print(a**3,end=" ")
#     a += 1


# a = 1
# while a <= 10:
#     if a % 2 != 0:
#         print(a, end=" ")
#     a += 1    

# a = 1
# product = 1
# while a <= 5:
#      product *= a
#      a += 1
# print(product)


# sentence = input("Enter a sentence = ")
# words = sentence.split()
# for word in words:
#     i = len (word)- 1
#     while i >= 0:
#         print (word[i], end=" ")
#         i -= 1
#     print (end= " ")


# class Student:
#     def __init__(self, name, roll):
#         self.name = name
#         self.roll = roll
#         print("Object Created")

# s = Student("dev",21)
# print(s.name)
# print(s.roll)

# class Demo:
#     def __init__(self):
#         print("Object Created")

#     def __del__(self):
#         print("Object Destroyed")    

# d = Demo()
# del d        


# a = int(10)
# b = float(5.5)
# c = a + b
# print(c)
# print(type(c))

# name = "Python"
# print(type(name))
# length = len(name)
# print(length)
# a = float(length)
# print(a)

# x = input("Enter any number: ")
# print(type(x))
# x = int(x)
# x = x + 20
# print(x, type(x))

# p = 12
# q = 5
# r = p/q
# print(r)

# input1 = int(input("Enter first number: "))
# input2 = float(input("Enter second number: "))
# input1 = int(input1)
# input2 = float(input2)

# result = input1 + input2
# result = str(result)
# print(f"Value is: {result}, Data Type is: {type(result)}")

# for i in range(1,6):
#     print(i)

# for i in range(1,6):
#     print(i, end=" ")
# print()        

# numbers = []
# for i in range(1,6):
#     numbers.append(i)
# print(numbers)
# print(len(numbers))


# string = "Python"
# for ch in string:
#     print(ch)

# characters = []
# for ch in string:
#     characters.append(ch)
# print(characters)

# count = 0
# for ch in string:
#     count += 1

# print(count)   


# for i in range(1,21):
#     if i % 2 == 0:
#         print(i)

# evenNumbers = []
# for i in range(1,21):
#     if i % 2 == 0:
#         evenNumbers.append(i)
       
# count = 0
# for i in evenNumbers:
#     count += i
# print(count)
# print(type(count))

# numbers = []
# for i in range(1,11):
#     numbers.append(i)

# num = []
# for i in range(1,11):
#     if i % 3 == 0:
#         num.append(i)

# count = 0
# for i in num:
#     count += 1
# count = float(count)

# print(num)
# print(count)
# print(type(count))
  
              
# n = int(input("Enter an Integer: "))

# table = []
# for i in range(1,11):
#     result = n * i
#     print(result)
#     table.append(result)

# print(table)
# print(max(table))     



# n = int(input("Enter an Integer: "))
# fact = 1
# for i in range(1, n + 1):
#     fact *= i

# digits = 0
# for d in str(fact):
#         digits += 1
# print(fact)        
# print(digits)


# a = 1
# count = 0
# while a <= 5:
#     print(a, end=" ")
#     count += 1
#     a += 1

# print()
# print(count)


# word = "Python"
# i = 0
# characters = []
# count = 0

# while i < len(word):
#     print(word[i])
#     characters.append(word[i])
#     count += 1
#     i += 1

# print(characters)
# print(count)


# x = int(input("Enter a number: "))
# if x > 0:
#     print("Positive")
# else:
#     print("Not Positive")

# print(x)    


# x = int(input("Enter a number: "))
# if x % 2 == 0:
#     print("Even")
# else:
#     print("Odd")  


# x = int(input("Enter first number: "))
# y = int(input("Enter second number: "))
# z = int(input("Enter third number: "))

# max_num = x

# if y > max_num:
#     max_num = y

# if z > max_num:
#     max_num = z 

# print(max_num)

# if max_num % 2 == 0:
#     print("Even")
# else:
#     print("Odd")   


# num = int(input("Enter marks: "))

# if num >= 90:
#     grade = "A"
# elif num >= 80:
#     grade = "B"
# elif num > 70:
#     grade = "C"
# else:
#     grade = "Fail"

# print(grade)
# if num > 35:
#     print("Pass")
# else:
#     print("Fail")                    


# x = int(input("Enter any number: "))

# if x % 3 == 0 and x % 5 == 0:
#     print("Divisible by 3 and 5")
# elif x % 3 == 0:
#     print("Divisible by 3 only")
# elif x % 5 == 0:
#     print("Divisible by 5 only")
# else:
#     print("Not Divisible by 3 or 5")   


# listu = [1,2,3,4,5]
# print(listu)
# print(listu[0])
# print(listu[-1])
# print(len(listu))

# listu = []
# listu.append(1)
# listu.append(2)
# listu.append(3)
# print(listu)
# listu.remove(1)
# print(listu)


# tup = (1,2,3,4)
# print(tup)
# print(tup[1])
# print(len(tup))

# x = int(input())
# if x in tup:
#     print("YES")
# else:
#     print("NO")    
    
# x = {1,1,2,3,4}
# print(x)
# x.add(5)
# x.remove(4)
# print(x)

# dictu = {
#   "name" : "dev"
#   "age" : 16
# }

# x = 2
# listu = []
# a = 0
# while x < 21:
#     listu.append(x)
#     print(x)
#     a += x
#     x += 2
    
# print(a, type(a))
# print(listu)

# listu = []
# n = int(input("Enter any Integer: "))
# i = 1
# while i < 11:
#     value = n*i
#     listu.append(value)
#     i += 1
#     print(value)

# print(listu)
# print(max(listu))



# n = int(input("Enter any Integer: "))
# fact = 1
# x = 1
# while x <= n:
#     fact *= x
#     x += 1
# print(fact)    

# temp = fact
# count = 0
# while temp > 0:
#     count += 1
#     temp //= 10

# print(count)     


# dictu = {
#    "name" : "dev",
#     "age" : 16
# }
# print(dictu)
# print(dictu["name"])
# dictu["age"] = 24
# print(dictu)

# dudu = {
#     "name" : "ishii",
#     "age" : 19,
#     "cuteness" : "infinity"
# }
# x = input()
# if x in dudu.keys():
#     print("Present")
# else:
#     print("Not")    
# print(dudu.keys())
# print(dudu.values())


# l = []
# for i in range(5):
#     i = int(input("Enter any number: "))
#     l.append(i)
# print(l)

# m = []
# for i in l:
#     if i % 2 == 0:
#         m.append(i)
# print(m)
# print(len(m))        

# tup = (1,2,3,4,5)
# x = list(tup)
# x.append(5)
# x = tuple(x)
# print(x)

# dictu = {
#     "dev" : 89,
#     "ishii" : 99
# }

# dictu["bob"] = 87
# print(dictu)
# dictu["dev"] = 55
# del dictu["bob"]
# print(dictu)

# l = [1,1,2,3,4,5,]
# m = []
# for i in l:
#     if i not in m:
#         m.append(i)
# print(m)       


# class Animal:
#     def __init__(self, a):
#         self.a = a
#         print("const")

#     def sound(self):
#         print("Animal")

# class Dog(Animal):
#     def __init__(self,c, a):
#         super().__init__(a)
#         self.c = c
#         print("con")
#     def sound(self, b):
#         super().sound()
#         self.b = b
#         print("bark")

# d = Dog(1,3)
# d.sound(2)   
# print(Dog.mro())  
# print(Animal.mro())           


# class student:
#     def __init__(self, marks):
#         self.__marks = marks

#     def set_marks(self):
#         self.__marks = 100
#     def get_marks(self):
#         return self.__marks

# s = student(69)
# s.set_marks()
# print(s.get_marks())        
      

# class bank:
#     def __init__(self, balance):
#         self.__balance = balance

#     def get_balance(self):
#         return self.__balance 

# b = bank(5000)
# print(b.get_balance())


# from abc import ABC, abstractmethod
# class Shape(ABC):
#     @abstractmethod
#     def area(self):
#         pass

# class square(Shape):
#     def area(self,s):
#         self.s = s
#         print(s*s)

# s = square()
# s.area(4)       
            

# class bird:
#     def fly(self):
#         print("bird")

# class sparrow(bird):
#     def fly(self):
#         super().fly()
#         print("sparrow")

# class ostrich(bird):
#     def fly(self):
#         print("ostrich")

# s = sparrow()
# o = ostrich() 
# s.fly()
# o.fly()            


# class person:
#     def __init__(self, nm):
#         self.nm = nm

# class Employee(person):
#     def __init__(self, sal,nm):
#         super().__init__(nm)
#         self.sal = sal

# e = Employee(1000, "bob")
# print(e.sal)
# print(e.nm)

# class vehicle:
#     def start(self):
#         print("veh")

# class car(vehicle):
#     def start(self):
#         super().start()
#         print("car")

# c = car()
# c.start()        


# class account:
#     def __init__(self, pin):
#         self.__pin = pin

#     def validate(self):
#         pn = 456
#         if pn == self.__pin:
#             print("Success")
#         else:
#             print("failed")    

# a = account(456)
# a.validate()
# b = account(69)
# b.validate()

# from abc import ABC, abstractmethod
# class employee(ABC):
#     @abstractmethod
#     def calc(self):
#         pass

# class full(employee):
#     def calc(self, sal):
#         self.sal = sal
#         print(self.sal)

# f = full()
# f.calc(435678)        


# class shape:
#     def area(self):
#         print("shape")

# class rectangle(shape):
#     def __init__(self, l, b):
#         self.l = l
#         self.b = b
    
#     def area(self):
#         return self.l * self.b

# class circle(shape):
#     def __init__(self, r):
#         self.r = r
    
#     def area(self):
#         return 3.14 * self.r * self.r

# shapes = [
#     rectangle(2,3),
#     circle(4)
# ]

# for shape in shapes:
#     print(shape.area())


# class user:
#     def __init__(self, password):
#         self.__password = password
  
#     def set_password(self, new_password):
#         self.__password = new_password

#     def get_password(self):
#         return self.__password   

# u = user("bcd")
# print(u.get_password())
# u.set_password("abc")
# print(u.get_password())         


# class teacher:
#     def __init__(self, subject):
#         self.subject = subject

# class mathTeacher(teacher):
#     def teach(self):
#         print("teach", self.subject)

# m = mathTeacher("phy")
# m.teach()                
    
# class Account:
#     def __init__(self, balance):
#         self.__balance = balance

#     def deposit(self, amount):
#         self.__balance += amount

#     def withdraw(self, amount):
#         if amount <= self.__balance:
#             self.__balance -= amount
#         else:
#             print("Insufficient balance")

#     def get_balance(self):
#         return self.__balance
    
# class SavingsAccount(Account):
#     def add_interest(self, interest):
#         self.deposit(interest)    

# acc = SavingsAccount(1000)

# print(acc.get_balance())
# acc.deposit(500)
# print(acc.get_balance())
# acc.withdraw(300)
# print(acc.get_balance())
# acc.add_interest(200)
# print(acc.get_balance())



        
    
# from abc import ABC, abstractmethod
# class Appliance(ABC):
#     @abstractmethod
#     def power_usage(self):
#         pass

# class WashingMachine(Appliance):
#     def power_usage(self):
#         return "Washing Machine"

# class Refrigerator(Appliance):
#     def power_usage(self):
#         return "Fridge"

# appliances = [
#     WashingMachine(),
#     Refrigerator()
# ]

# for appliance in appliances:
#     print(appliance.power_usage())




# class Notification:
#     def send(self):
#         print("sent")

# class EmailNotification(Notification):
#     def send(self):
#         print("Email")

# class SMSNotification(Notification):
#     def send(self):
#         print("SMS")

# notifications = [
#     EmailNotification(),
#     SMSNotification()
# ]

# for n in notifications:
#     n.send()                      



# class Employee:
#     def __init__(self, salary):
#         self.__salary = salary

#     def set_salary(self, salary):
#         if salary >= 0:
#             self.__salary = salary
#         else:
#             print("Salary cannot be negative")

#     def get_salary(self):
#         return self.__salary

# e = Employee(50000)
# print(e.get_salary())
# e.set_salary(60000)
# print(e.get_salary()) 



# class shape:
#     def __init__(self, name):
#         self.name = name
    
# class triangle(shape):
#     def __init__(self):
#         super().__init__(name)

# t = triangle()
# print(t.name)      
    


# from abc import ABC, abstractmethod
# class Database(ABC):
#     @abstractmethod
#     def connect(self):
#         pass
    
# class MySQLDatabase(Database): 
#     def connect(self):
#         print("MySQL")

# d = MySQLDatabase()
# d.connect()           
    



# from abc import ABC, abstractmethod
# class Employee(ABC):
#     def get_salary(self):
#         pass

# class Manager(Employee):
#     def __init__(self, salary):
#         self.__salary = salary

#     def get_salary(self):
#         return self.__salary

# employees = [
#     Manager(50000),
#     Manager(70000)
# ]

# for i in employees:
#     print(i.get_salary())            




# class Payment:
#     def pay(self):
#         print("pay")

# class CashPayment(Payment):
#     def pay(self):
#         print("cash")

# class CardPayment(Payment):
#     def pay(self):
#         print("card")                

# pays = [
#     CashPayment(),
#     CardPayment()
# ]        

# for i in pays:
#     i.pay()
    


# from abc import ABC, abstractmethod
# class Device(ABC):
#      def operate(self):
#          pass
     
# class Mobile(Device):
#      def __init__(self, brand):
#           self.__brand = brand

#      def get_brand(self):
#         return self.__brand

#      def operate(self):
#         print(self.__brand)

# m = Mobile("Huihui😁")
# m.operate()        
          



# class User:
#     def __init__(self, username):
#         self.__username = username

#     def get_username(self):
#         return self.__username

#     def set_username(self, username):
#         self.__username = username
    

# class Admin(User):
#     def access_panel(self):
#         print(self.get_username())

# u = Admin("Dev")
# print(u.get_username())
# u.access_panel()    





# from abc import ABC, abstractmethod
# class Transport(ABC):
#       def move(self):
#           pass

# class Car(Transport):
#      def move(self):
#           print("car")    

# class Boat(Transport):
#      def move(self):
#           print("boat")

# trans = [
#      Car(),
#      Boat()
# ]    

# for i in trans:
#      i.move()





from abc import ABC, abstractmethod
class shape(ABC):
      def area(self):
          pass
      
class square(shape):
     def __init__(self, s):
          self.s = s

     def area(self):
          print(self.s * self.s)       

class circle(shape):
     def __init__(self, r):
          self.r = r

     def area(self):
          print(3.14 * self.r * self.r)      
                       

shapes = [
     square(5),
     circle(3)
]          

for i in shapes:
     i.area()


# class Book:
#   def __init__(self, title, pages):
#     self.title = title
#     self.pages = pages

#   def __add__(self, other):
#     total = self.pages + other.pages
#     return Book(total)
  
#   def __str__(self):
#     return str(self.pages)



# a = Book("dev", 300)
# b = Book("ishii", 400)
# print(a+b)