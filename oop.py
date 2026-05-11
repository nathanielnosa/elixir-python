# # # CLASSES
# # # class Car():
# # #     # # properties
# # #     def __init__(self,name,tires,mirrors,seats,windows):
# # #         self.name = name
# # #         self.tires = tires
# # #         self.mirrors = mirrors
# # #         self.seats = seats
# # #         self.windows = windows
# # #     # # method
# # #     def move(self):
# # #         return f'{self.name} has {self.tires} tires'

# # # # creating/initializing objects
# # # car1 = Car('camry',4,2,5,4)
# # # car2 = Car('venza',5,6,7,8)

# # # car1.tires = 8

# # # print(car1.tires)
# # # print(car2.windows)

# # # print(car1.name)
# # # print(car2.name)
# # # print(car1.move())
# # # print(car2.move())




# # # class of students
# # class Students:
# #     def __init__(self, full_name,email,phone,age,address):
# #         self.full_name = full_name
# #         self.email = email
# #         self.phone = phone
# #         self.age = age
# #         self.address = address
    
# #     def greet(self):
# #         return f'Hello my name is {self.full_name} and i am {self.age} years old'
        
# #     def run(self):
# #         return f'Hello my name is {self.full_name} and i can run'

# # # creating objects
# # s1 = Students('John Maxwell', 'johnmax@gmail.com',12121212,20,'Lagos')
# # s2 = Students('Mary Tonel', 'mary1@gmail.com',12121212,20,'Lagos')

# # print(s1.run())
# # instaces and class of class

# class Person:
#     def __init__(self, name, email, age):
#         self.name = name
#         self.email = email
#         self.age = age

#     def greetings(self):
#         return f"My name is {self.name}. I am {self.age} years old."


# class User(Person):
#     def __init__(self,name,email,age,sex):
#         super().__init__(name, email, age)
#         self.sex = sex

#     def gender(self):
#         return self.sex
    
# # creating objects

# p1 = Person('Ncode','ncode@gmail.com',20)
# u1 = User('John', 'john@gmail.com', 23, 'Male')

# class Circle:
#     pi = 3.142
    

# # create
# c1 = Circle()
# print(c1.pi)


class Planet:
    shape = 'sphere'
    def __init__(self, name, radius):
        self.name = name
        self.radius = radius
    
    def orbit(self):
        return f'{self.name} planet is a cool planet'
    
    @classmethod
    def common(cls):
        return f'all planet are {cls.shape} in shape'
        
# creating and object

p1 = Planet('Jupiter', 2000)

# print(p1.orbit())
# print(p1.common())

# print(Planet.shape)
