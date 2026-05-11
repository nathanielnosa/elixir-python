# # :::: LIST :::::
# # fruits = [ ]
# # fruits = ['apple','orange','pine-apple','strawberry','banana']
# # numbers = [1,2,3,4,6,7,8,9]
# # mixing = ['John',"James",25, True, 5.7, 'Mariam', 'Blessing', 'Arike',32]

# # print(fruits)
# # print(numbers)
# # print(mixing)z

# # ::: case study:::
# # fruits = ['apple','orange','pine-apple','strawberry','banana']

# # # get value
# # print(fruits[3])

# # # get length
# # print(len(fruits))

# # # add to a list
# # fruits.append('cashew')
# # print(fruits)

# # remove from the list
# # fruits.remove('banana')
# # print(fruits)

# # # insert into list
# #  fruits.insert(3,'Mango')
# # print(fruits)

# # # remove by position
# # print(fruits)
# # fruits.pop(2)
# # print(fruits)

# # print(fruits)
# # fruits.reverse()
# # fruits.sort()
# # fruits.clear()
# # new_fruits = fruits.copy()
# # new_fruits.append('cashew')
# # print(fruits.count("apple"))
# # print(fruits.index("banana"))

# # list1 = [1,2,3]
# # list2= [4,5,6]
# # list1.extend(list2)
# # print(list1)

# # :::: TUPLE::: 
# # fruits = ()
# fruits = ('apple','orange','pine-apple','strawberry','banana')
# # print(fruits)
# # print(fruits[4])
# # del fruits
# # print(len(fruits))
# # fruitss = ('cashew',)
# # print(type(fruitss))


# # ::: SET ::::
# # fruits_set = {}
# fruits_set = {'apple', 'orange', 'pine-apple', 'strawberry', 'banana'}
# print(fruits_set)
# # print('orange' in fruits_set)
# # del fruits_set
# # fruits_set.add('grape')
# # print(fruits_set)
# # fruits_set.update(['mango','cherry'])
# # fruits_set.remove('Orange')
# # fruits_set.discard('orange')
# print(fruits_set)

# ::: DICTIONARY :::
# person = {key : value}

# person = {
#     'first_name': 'Nathaniel',
#     'last_name': 'Nosa',
#     'age': 25,
#     'height': 5.7,
#     'is_married': True,
#     'skills': ['javascript', 'python', 'react'],
#     'shirt_size': ('Medium','Large')
# }

# print(person)
# print(person['first_name'])
# print(person.get('first_name'))
# print(person['skills'])
# print(person['skills'][1])
# person['phone_number'] = +2348123456789

# print(person.keys())
# print(person.values())
# print(person.items())

# person2 = person.copy()
# person2['first_name'] = 'Bright'
# person2['address'] = {'city':'lagos'}
# print(person2)
# print(len(person))

# :::: LIST OF DICTIONARY :::
# students = [
#     {
#         'key':"value"
#     }
# ]

# students = [
#     {
#         "first_name": "Nathaniel",
#         "age" : 26,
#         "hobbies": ["reading","gym","coding","swimming"],
#         "is_admin": True,
#     },
#     {
#         "first_name": "Dave",
#         "age" : 28,
#         "hobbies": ["sleeping","cooking","dancing"],
#         "is_admin": False,
#     },
#     {
#         "first_name": "Blessing",
#         "age" : 26,
#         "hobbies": ["drawing","sleeping","cooking","dancing"],
#         "is_admin": False,
#     },
#     {
#         "first_name": "Arike",
#         "age" : 29,
#         "hobbies": ["movie","sleeping","cooking","dancing"],
#         "is_admin": False,
#     },
# ]

# print(students)
# print(students[1])
# print(students[1]['first_name'])
# print(students[3].get('age'))
# print(students[3]['age'])
# print(students[3]['hobbies'])
# print(students[3]['hobbies'][2])



# :::: ASSIGNMENT ::::
# name = "Nathaniel Nosa"
# age = 25
# time = "10:00 pm"

# print(f'My name is {name}, i am {age} years old, and I usually workout at {time}')

# data_one = "Hello"
# conv_data = int(data_one)
# data_float = 5.7
# conv_float_to_string = str(data_float)
# print(conv_float_to_string)
# print(type(conv_float_to_string))

# full_name="nathaniel nosa"
# # print(len(full_name))
# # print(full_name.upper())
# # print(full_name.count('a'))
# print(full_name.replace('nosa','bright'))

# students = ['ola','bright','blessing','dave','azeez']
# print(students)
# print(len(students))
# students.remove('dave')
# students.pop(2)
# students.append('mariam')
# students.insert(2,'adeola')
# print(students[2])

