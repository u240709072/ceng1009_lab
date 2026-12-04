# def combine_lists(list1, list2):
#     combined = list1 + list2
#     print(combined)
# a = [1, 2, 3, 4, 5]
# b = [1, 2, 3, 4, 5]
# combine_lists(a, b)
# *******************************************
# def print_common_elements(list1, list2):
#     for element in list1:
#         if element in list2:
#             print(element)
# a = [1,2,3,4]
# b = [1, 2, 3]
# print_common_elements(a, b)
# ********************************************
# def isPalindrome(list):
#     if  list == list[::-1]:
#         print("Palindrome")
#     else:
#         print("Not Palindrome")
# isPalindrome([1, 2, 3, 2,1])
# ********************************************
# def SecondLargets(list):
#     largets = max(list)
#     second = None
#     for i in list:
#         if i != largets:
#             if second is None or i > second:
#                 second = i
#     return second
# a = SecondLargets([10,23,13,24,45,6,42,12,15,63])
# print(a)
# **********************************************
# def filterRange(list):
#     temp = []
#     for i in list:
#         if 10<=i<=50:
#             temp.append(i)
#     return temp
# a= [5,10,15,20,25,50,60,35,40]
# print(filterRange(a))
# *************************************************
# def interleaveStrings(s1, s2):
#     result = ""
#     for i in range (len(s1)):
#         result = result +s1[i]+s2[i]
#     return result
# print(interleaveStrings("CAT", "DOG"))
# # *****************************************************
# def factorial(n):
#     if n == 0:
#         return 1
#     else :
#         return n * factorial(n-1)
# def isStrong(n):
#     total = 0
#     for  i in str(n):
#         total += factorial(int(i))
#     if total == n:
#         return True
#     else:
#         return False
# print(isStrong(145))
# *********************************************************
# passed = 0
# failed = 0
# alist=[]
# while True:
#     score = int(input("enter the score:"))
#     if score >=60 and score <= 100:
#         passed = passed + 1
#     else:
#         failed = failed + 1
#     alist.append(score)
#     total = 0
#     for i in range (len(alist)):
#         total += alist[i]
#     if score == -1:
#         for i in range (len(alist)):
#             print("entered score",alist[i])
#         print("passed",passed)
#         print("failed",failed)
#         print("average",total/len(alist))
#         break
# ********************************************************
def modify(x, numbers):
    x += 5
    numbers[0] = x
    numbers.append(x * 2)
    return x
a = 3
list1 = [1, 2, 3]
list2 = list1
list3 = list1[:]
b = modify(a, list1)
list2[1] = a + b
list3.append(b)
print(a, b)
print(list1)
print(list2)
print(list3)