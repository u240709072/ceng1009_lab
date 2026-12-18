# infile = open("studentdata.txt", 'r')
# for line in infile:
#     values = line.split()
#     name = values[0]
#     scores = values[1:]
#
#     total = 0
#     for score in scores:
#         total += int(score)
#
#     average = total / len(scores)
#     print(name, "Average",average)
# infile.close()
# ******************************************************************************
# infile = open("studentdata.txt", 'r')
# for line in infile:
#     values = line.split()
#     name = values[0]
#     scores = values[1:]
#
#     total = 0
#     for score in scores:
#         total += int(score)
#
#     average = total / len(scores)
#     print(name, "Average",average,"min",min(scores),"max",max(scores))
# infile.close()
# ******************************************************************************
# import turtle
# wn = turtle.Screen()
# wn.setup(660,460)
# wn.setworldcoordinates(-260,-260,400,200)
#
# t = turtle.Turtle()
# t.speed(0)
# t.hideturtle()
# infile= open("mystery.txt","r")
# t.fillcolor("red")
#
# for line in infile:
#     values = line.split()
#     if len(values) == 0:
#         continue
#     if values[0] == "UP":
#         t.penup()
#     elif values[0] == "DOWN":
#         t.pendown()
#     else:
#         x=int(values[0])
#         y=int(values[1])
#         t.goto(x,y)
# infile.close()
# wn.exitonclick()
# ***********************************************************************************************
# outfile = open('numbers.txt', 'w')
# for i in range(5):
#     num = input("enter a number "+str(i+1)+":")
#     outfile.write(num+"\n")
# outfile.close()
# infile = open('numbers.txt', 'r')
# total = 0
# for line in infile:
#     total += int(line)
# infile.close()
# print(total)
# *********************************************************************************************
# def count_world(filename,target):
#     count = 0
#     infile = open(filename, 'r')
#     for line in infile:
#         for word in line.split():
#             word = word.strip(".,!/?%&+()'")
#             if word in target:
#                 count += 1
#     infile.close()
#     return count
# result = count_world("python_text.txt","Python")
# print(result)
# ***********************************************************************************************
# infile = open('students.txt', 'r')
# names = []
# for line in infile:
#     name = line.strip()
#     if name != '':
#         names.append(name)
# infile.close()
# print(names)
# names.sort()
# outfile = open('sorted_students.txt', 'w')
# for name in names:
#     outfile.write(name + '\n')
# outfile.close()
# *************************************************************************************************

# def remove_blank_lines(source, destination):
#     infile = open(source, 'r')
#     outfile = open(destination, 'w')
#     kept = 0
#     for line in infile:
#         if line.strip() != '':
#             outfile.write(line)
#             kept += 1
#     infile.close()
#     outfile.close()
#     return kept
# remove_blank_lines("messy.txt", "clean.txt")
# **************************************************************************************************
def  filter_even(filename):
    with open(filename) as file:
        for line in file:
            for item in line.split():
                number = int(item)
                if number % 2 == 0:
                    print(number)
filter_even("values.txt")
