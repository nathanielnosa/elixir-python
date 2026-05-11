# ::: FILE HANDLING IN PYTHON :::
# :: create /write
with open("data.txt","w") as my_file:
    my_file.write("Hello world, welcome to python programming\n")
    my_file.write("How are you doing today?\n")
    my_file.write("Let see what it will print\n")



# # :: append
# with open("data.txt", "a") as my_file:
#     my_file.write("This is the new line\n")

# my_file.write("This is the new line")

# ::Read
# my_file = open('data.txt',"r")
# content = my_file.read()
# print(content)
# my_file = open('data.txt',"r")
# for line in my_file:
#     print(line)

# try:
#     with open("data.txt", "r") as file:
#         print(file.read())
# except FileNotFoundError:
#     print("File does not exist")


# DIRECTORIES
# import os

# print(os.getcwd())
# print(os.listdir())

# os.mkdir("password_python")
# os.makedirs('hello/world')
# os.rmdir('password_python')
# os.remove('data.txt')
# os.removedirs('hello/world')

# cont = os.path.exists('datass.txt')
# print(cont)

# cont = os.path.isdir('data.txt')
# cont = os.path.isfile('data.txt')
# cont = os.path.isdir('folderA')
# cont = os.path.join('folderA','data.txt')
# print(cont)

# def save_user(username,email):
#     with open('log.txt','w') as new_file:
#         new_file.write(f'Username: {username}\n')
#         new_file.write(f'Email: {email}\n')
# print(save_user('ncode','drproncode@gmail.com'))


# csv
# import csv

# data = [["Name", "Age"],
# ["Nathaniel", 25],
# ["Academy", 20]]

# with open("students.csv",'w',newline="") as csv_file:
#     writer = csv.writer(csv_file)
#     writer.writerows(data)

# # reading
# with open("students.csv", "r") as file:
#     reader = csv.reader(file)
#     for row in reader:
#         print(row)


# json
# import json

# data = {
#     "name":"Nathaniel",
#     "age":28,
#     "is_admin":True
# }

# with open('profile.json','w') as json_file:
#     json.dump(data, json_file)
    
# with open('profile.json', 'r') as json_file:
#         content = json.load(json_file)
#         print(content)


import os

os.removedirs('folderB/niyi')