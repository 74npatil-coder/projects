# class Nikhil:
#     lan="python"
#     salary=1900000
#     age=22
#     def __init__(self,lan,age):
#         self.lan=lan
#         self.age=age

#     def get_info(sf):
#         print(f"The langauage is {sf.lan} and the salary is {sf.salary} and the age is {sf.age}")
#     @staticmethod
#     def headline():
#         print('Godd afternoon nikhil')
#     def skil(self):
#         print(self.skill)
        

# n=Nikhil("javascripit",20)
# print(n.lan,n.age,n.salary)
# # n.get_info()
# # n.headline()
# # n.skill="python squl powerbi tablue excel data anlyst machine lerarin deep learning nlp gen ai expert"
# # n.skil()


# class Programer:
#     company="Microsoft"
#     def __init__(self,name,salary,pin):
#         self.name=name
#         self.salary=salary
#         self.pin=pin

# p=Programer("Nikhil",2000000,77)
# print(p.name,p.salary,p.pin,p.company)
# c=Programer("Himanshu",2200000,76)
# print(c.name,c.salary,c.pin,c.company)



# class Calculator:
#     def __init__(self,n):
#         self.n=n
#     def squre(self):
#         print(self.n**2)
#     def qube(self):
#         print(self.n**3)
#     def sqrt(self):
#         print(self.n**1/2)
#     @staticmethod
#     def say():
#         print("hello")
# c=Calculator(5)
# c.squre()
# c.qube()
# c.sqrt()
# c.say()

# class Normal:
#     a=4
# o=Normal
# print(o.a)
# o.a=0
# print(o.a)

# import random
# class Train:
#     def __init__(self,fro,to,trainNo):
#         self.fro=fro
#         self.to=to
#         self.trainNo=trainNo

#     def book_ticket(self):
#         print(f"The ticket is book from:{self.fro} to:{self.to}")
        
#     def get_status(self):
#         print(f"The train no. {self.trainNo} Is coming to station")
#     def get_fare(self):
#         print(f"the train No:{self.trainNo} from:{self.fro}, to:{self.to} get fare {random.randint(444,999)}")

# t=Train("mumbai","delhi",123456)
# t.book_ticket()
# t.get_fare()
# t.get_status()


# class Employee:
#     company="Microsoft"
#     age=21
#     name="Nikhil"
#     def show(self):
#         print(f"The name is {self.name} age {self.age} in company {self.company}")

# class Code:
#     language="JavaScript"
#     def languages(self):
#         print(f"THe  language {self.language}")

# class Newcode(Employee,Code):
#     # company="TATA"
#     # language="Python"
#     def showdetail(self):
#         print(f"The new company is {self.company} and language is {self.language}")

# c=Newcode()
# c.show()
# c.languages()
# c.showdetail()


# Parent class
# class Car:
#     def format(self):
#         print("The froamt of the car is nised")
# # Child class
# class Company(Car):
#     def colour(self):
#         print("the the clour oof tthe care is blue")

# d=Company()
# d.format()
# d.colour()


class Father:
    def skill(self):
        print("the father is skill inovative and farming")
class Mother(Father):
    def skills(self):
        print("the mohter is creative and cooking specialist")
class Child(Mother):
    def bskill(self):
        print("The child have both skill from father and mother")

c=Child()
c.skill()
c.skills()
c.bskill()

