# import datetime
# # datetime.
# today = datetime.date.today()



# from datetime import date
# date
# # today = date.today()



# print(f"Today's date is {today}")

# import uuid

# print(uuid.uuid4())
# print(uuid.uuid1())
# print(uuid.uuid2())
# print(uuid.uuid3())
# ------------------------

# from uuid import uuid4

# print(uuid4())


# from camelcase import CamelCase

# case= CamelCase()
# sentence = 'hello we are just trying pip install modules'
# print(case.hump(sentence))

# import requests

# show_result = requests.get('https://fakestoreapi.com/products/')

# print(show_result.json())


from assignment import *
if((num1 > num2) & (num1 > num3)):
    print(f"{num1} is greater")
elif((num2 > num1) & (num2 > num3)):
    print(f"{num2} is greater")
else:
    print(f"{num3} is greater")