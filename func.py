# ::FUNCTION::
# def bright():
#     print("be bright")

# bright()

# def greet():
#     print("Hello everyone, how are you today ?")
# greet()


# def data():
#     name = "Ore"
#     age = 25
#     sex = "Male"
#     height = 5.2
#     weight = 50
#     wifi_password = "Onerepublic1@"
#     print(name, age, sex, height, weight, wifi_password)

# data()

# def greet(name):
#     print(f"Hello how are you {name}")

# greet('Bright')

# def say_hello(name,age):
#     print(f"Hello {name} are you {age} years old")

# say_hello('Nathaniel',28)

# def say_name(name='nathaniel'):
#     print(f"hello {name}")

# say_name('Dave')

# ::: RETURN KEY WORD :::

# def bright():
#     return("be bright")

# print(bright())

# def greet():
#     return "Hello everyone, how are you today ?"
# print(greet())


# def data():
#     name = "Ore"
#     age = 25
#     sex = "Male"
#     height = 5.2
#     weight = 50
#     wifi_password = "Onerepublic1@"
#     return(name, age, sex, height, weight, wifi_password)

# data()

# def greet(name):
#     return(f"Hello how are you {name}")

# greet('Bright')

# def say_hello(name,age):
#     return(f"Hello {name} are you {age} years old")

# say_hello('Nathaniel',28)

# def say_name(name='nathaniel'):
#     return(f"hello {name}")

# print(say_name('Dave'))


# ::: Lambda
# def sum_num(num1,num2):
#     num1 = int(input("Enter first number: "))
#     num2 = int(input("Enter second number: "))
#     return num1 + num2

# print(sum_num('num1','num2'))

# sum_num = lambda num1,num2 : num1 + num2
# print(sum_num(10,10))


# def calculate(*args):
#     print(args)

# calculate(10, 20, 30, 40, 50, 60, 70, 80, 90, 100)


# def add_numbers(*args):
#     total = 0
#     for num in args:
#         total += num
#     return total

# print(add_numbers(1,4,7,9))
# print(add_numbers(1, 2, 3, 4, 5))




# def student_info(**kwargs):
#     for key, value in kwargs.items():
#         print(f"{key}: {value}")


# student_info(name="Nathaniel", age=20, course="Python")



# def user_profile(name, *args, **kwargs):
#     print("Name:", name)
#     print("Scores:")
#     total = 0
#     for score in args:
#         total += score
#         print(f"total score: {total}")
#     for key, value in kwargs.items():
#         print(f"{key}: {value}")

# user_profile("Nathaniel",70, 80, 90,age=20,course="Computer Science")


# numbers = [1, 2, 3, 4, 5]
# print(min(numbers))
# print(sum(numbers))
# print(max(numbers))


# def addition(x,y):
#     return x + y

# print(addition(3,5))

# def add_param(x,y=5):
#     return x + y

# print(add_param( 5))

# def add_sub(x,y,z):
#     addition = x + y + z
#     subtract = (x + y) - z
#     return(addition, subtract)

# print(add_sub(2,3,4))

# fruits = ['apple','orange','mango','cashew']

# for fruit in fruits:
#     print(fruit)

# name = 'Nathaniel'
# for i in range(6):
#     print(name)


# num = int(input('Enter number to factorize: '))
# fact =1

# for i in range(1, num+1):
#     fact *= i    
# print(fact)


# num = int(input('Enter number to multiply: '))
# for i in range(1,13):
#     print(f'{num} x {i} = {num * i}')

# num = int(input('Enter number to multiply: '))
# for i in range(1,num+1):
#     print('\n')
#     for j in range(1,13):
#         print(f'{i} x {j} = {i * j}')

# food ordering

print(
    '''
    ################################################
    ## Welcome to our restaurant, here is our menu:##
    ################################################
'''
)
menu = {
    1: ('Rice',500),
    2: ('Beans', 200),
    3: ('Fish', 800),
    4: ('Eba', 1500),
    5: ('Fufu', 1200),
}

orders = []
total_bill =0

# function to display our menu
def display_menu():
    for key,value in menu.items():
        print(f"{key}. {value[0]} - #{value[1]}")

while True:
    display_menu()
    try:
        choice = int(input('Select a food you want: '))
        quantity = int(input('Select the quantity of food you want: '))
    except:
        print('Invalid input, please enter a number.')
        continue
    
    if choice in menu:
        food_name, price = menu[choice]
        cost = price * quantity
        total_bill +=cost
        orders.append((food_name, quantity,price, cost))

        print(f'{food_name} has been added to your order')
    else:
        print('Invalid choice, please select a valid food item.')
    
    order_again = input('Do you want to place another order? (yes/no): ')
    
    if order_again.lower() != 'yes':
        break

print('''
    -------------------------------------------
    ##                  YOUR ORDERS      #####
    -------------------------------------------
''')

for food_name,qty,price,cost in orders:
    print(f'{food_name} x {qty} - #{price} = #{cost}')

print('''
    -----------TOTAL BILL ------------------
''')

print(f'Total Bill: #{total_bill}')

# for i in range(3):
#     chance = 2
#     ent_pwd = input('Enter password: ')
#     name = input('Enter your name: ')
#     pwd = "ncode12345"
#     if ent_pwd == pwd:
#         print(f'Access granted, you are welcome {name}')
#         break
#     else:
#         print(f'Access denied, you have {chance - i} chance left')
#         continue



