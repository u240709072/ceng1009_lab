# ages = {"Ayse":20,"Fatma":19,"Ali":25,"Can":30}
# print(ages)
# print(ages.keys())
# print(ages.values())
# for name in ages.keys():
#     print(name)
# for value in ages.values():
#     print(value)
# for key, value in ages.items():
#     print(key, value)
# print(ages["Fatma"])
# ages["İsmail"] = 40
# print(ages)
# del ages["Fatma"]
# print(ages)
# print("fatma" in ages)
# print(ages.get("İsmail"))
# ***********************************************************************
# fruits =["elma","armut","elma","cilek","kivi","muz","elma","muz"]
# counts = {}
# for fruit in fruits:
#     if fruit in counts:
#         counts[fruit] += 1
#     else:
#         counts[fruit] = 1
# print(counts)
# ****************************************************************************
# def letterTable(text):
#     alphabet="abcdefghijklmnoprstuvwxyz"
#     count = {}
#     for c in text.lower():
#         if c in alphabet:
#             if c in count:
#                 count[c] += 1
#             else:
#                 count[c] = 1
#     for letter in sorted(count):
#         print(letter, count[letter])
# letterTable("ThiS is String with Upper and lower case Letters")
# ***************************************************************************
# def add_fruit(invertory,fruit,quantity=0):
#     if fruit in invertory:
#         invertory[fruit]+=quantity
#     else:
#         invertory[fruit]=quantity
# new_inventory = {}
# add_fruit(new_inventory, 'strawberries', 10)
# # Test that 'strawberries' is in the inventory
# print('strawberries' in new_inventory) # Expected: True
# # Test that the quantity of strawberries is 10
# print(new_inventory['strawberries']) # Expected: 10
# # Add 25 more strawberries
# add_fruit(new_inventory, 'strawberries', 25)
# # Test that the quantity of strawberries is now 35 (10 + 25)
# print(new_inventory['strawberries']) # Expected: 35
# # Add a fruit with no quantity (defaults to 0)
# add_fruit(new_inventory, 'bananas')
# # Test that 'bananas' has quantity 0
# print(new_inventory['bananas']) # Expected: 0
# ***************************************************************
# def translator(text):
#     words = {"sir":"matey","hotel":"fleabag inn","student":"swabbie",
#              "boy":"matey","madam":"proud beauty","professor":"foul blaggart",
#              "hello":"avast","students":"swabbies"}
#     result = []
#     for word in text.split():
#         if word in words:
#             result.append(words[word])
#         else:
#             result.append(word)
#     return " ".join(result)
# print(translator("hello there students"))
# *******************************************************************
grades = {"Ayşe": [85, 92, 78], "Mehmet": [55, 61, 48],
 "Zeynep": [90, 88, 95], "Can": [70, 65, 8]}
def calculateAverage(scores):
    total = 0
    for score in scores:
        total += score
    return total / len(scores)
def getGrade(mark):
     if mark >= 90:
         return "A"
     elif mark >= 80:
         return "B"
     elif mark >= 70:
         return "C"
     elif mark >= 60:
         return "D"
     else:
         return "F"
def topStudent(grades):
    best = None
    for name in grades:
        if best == None or calculateAverage(grades[name]) > calculateAverage(grades[best]):
            best = name
    return best
def reportCard(grades):
    for name in grades:
        avg = calculateAverage(grades[name])
        print(name,round(avg,1),"-",getGrade(avg))
reportCard(grades)
print("best student",topStudent(grades))