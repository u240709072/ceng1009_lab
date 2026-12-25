# def divide(a, b):
#     try:
#         print("Başlıyor")
#         result = a / b
#         print("sonuç",result)
#     except ZeroDivisionError:
#         print("SIFIRA BÖLÜNMEZ")
#     print("bitti")
# divide(10,4)
# divide(10,0)
# *****************************************************************************,ü
# def readposint():
#     while True:
#         text = input("enter the positive integer: ")
#         try:
#             num = int(text)
#             if num > 0:
#                 return num
#             else:
#                 print("this is not a positive integer")
#         except ValueError:
#             print(text, "is not a integer")
# number = readposint()
# print("your number is",number)
# *********************************************************************************
# def calculater(text):
#     parts = text.split()
#     print(type(parts))
#     if len(parts) != 3:
#         return  "wrong expression"
#     operator = parts[1]
#     try:
#         a = float(parts[0])
#         b = float(parts[2])
#         if operator == "+":
#             return a+b
#         elif operator == "-":
#             return a-b
#         elif operator == "*":
#             return a*b
#         elif operator == "/":
#             return a/b
#         else:
#             return "wrong operator"
#     except ValueError:
#         return "it is not a number"
#     except ZeroDivisionError:
#         return "not division by zero"
# while True:
#     text = input("Enter expression: ")
#     if text == "q":
#         break
#     print(calculater(text))
# ******************************************************************************
# def process(data,index):
#     try:
#         value = data[index]
#         result = 100/value
#     except IndexError:
#         print("index out of range")
#     except ZeroDivisionError:
#         print("you can't divide by zero")
#     else:
#         print(result)
#     finally:
#         print("closing")
# nums = [4, 0, 5]
# process(nums, 0)
# process(nums, 1)
# process(nums, 7)
# ********************************************************************************
prices = {"elma": 10, "muz": 15, "armut": 20}
cart = {"elma": "3", "muz": "iki", "kiraz": "2", "armut": "1"}

def totalCost(prices,cart):
    total = 0
    for item in cart:
        try:
            quantity = int(cart[item])
            total += prices[item] * quantity
        except ValueError:
            print("it is invalid for item",item)
        except  KeyError :
            print("there is no any",item)
    return total
print(totalCost(prices,cart))