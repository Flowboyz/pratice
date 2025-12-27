# line01 = "         *          "
# line02 = "        ***         "
# line03 = "       *****        "
# line04 = "      *******       "
# line05 = "     *********      "
# line06 = "    ***********     "
# line07 = "   ***WELCOME***    "
# line08 = "  ***************   "

# print(line01)
# print(line02)
# print(line03)
# print(line04)
# print(line05)
# print(line06)
# print(line07)
# print(line08)

# # datatypes

# first_name = "zamy"
# last_name = "flowboy"
# print (first_name + " " + last_name)

# if first_name == "zamy":
#  print('name is correct')
# else: 
#  print('name ~is incorrect')
# print(type(first_name))

# fullName = f"{first_name} {last_name}"
# print (fullName)

# # statement
# statement = "do you know "+ fullName 
# print(statement)

# # multiline
# multiline = """
# how are you doing
#                     i am alright and you
# i am alright also 
# how is your day
#                     it was good 
# """
# print(multiline)

# print (fullName .center(20, "="))

# # string index values
# print(fullName[3])
# print(first_name[2:])
# print(last_name[-1])

# #boolean data types
# anHuman = True
# x=(bool(False))
# print(type(x))
# # to check for instance if it is a boolean
# print(isinstance(x, float))
# #packing and unpacking
# anothertuple = (1, 2, 3, 3, 4, 7, 9 )
# (one, two, skip, *hey, last1, last2) = anothertuple
# print(one)  # 1
# print(two)  # 2
# print(hey)  # [3, 8]
# #skip = skip the present number
# #last1 = add a last no
# #last2 = add another no again

# #to count the number in a tuple

# print(anothertuple.count(1))  # 1



# #list and dictionary
#dictionary can be written in two types
# band = {
#     "names": "flowboy zamy",
#     "age": ["18", "14", "35"]
# }
# band2 = dict(
#         name ="flowboy zamy",
#         age = ["14", "15", "17"]
# )
# # print(band)
# #to change the values in a dictionary
# band["names"]= "sam sam"
# band.update({"lg" : "moba"}) 
# print(band)

#to remove vakue from a dictionary
# print(band.pop("age"))
# print(band)

#to remove the last item in a dictionary, the more u enter popitem the more it removes
# print(band.popitem())
# print(band.popitem())
# print(band)

#to clear a dictionary
# band2.clear()
# print(band2)

#-----------------------------------------------
# This program calculates the average grade of three subjects
# and tells if the student passed or failed.

# def calculate_average(math, english, science):
#     average = (math + english + science) / 3
#     return average

# def check_pass(average):
#     if average >= 50:
#         print("Congratulations, you passed!")
#     else:
#         print("Sorry, you failed.")

# # Get user input and convert to float
# math_score = float(input("Enter Math score: "))
# english_score = float(input("Enter English score: "))
# science_score = float(input("Enter Science score: "))

# # Calculate average
# average_score = calculate_average(math_score, english_score, science_score)

# # Display results
# print(f"Your average score is {average_score:.2f}")
# check_pass(average_score)
#----------------------------------------------------

# This program should convert temperature from Celsius to Fahrenheit
# and tell if the weather is hot or cold.

# def celsius_to_fahrenheit(celsius):
#     fahrenheit = celsius * 9/5 + 32
#     return fahrenheit

# def check_weather(temp):
#     if temp > 80:
#         print("It's a hot day!")
#     elif temp < 50:
#         print("It's cold outside!")
#     else:
#         print("The weather is nice.")

# temp_input = int(input("Enter temperature in Celsius: "))

# fahrenheit_temp = celsius_to_fahrenheit(temp_input)
# print(f"Temperature in Fahrenheit is  {fahrenheit_temp:.2f}" )
# #:.2f is used to limit the decimal points to 2
# check_weather(fahrenheit_temp)

#--------------------------------------------------
# This program should store items in a shopping list and print them.

# shopping_list = ["Bread", "Milk", "Eggs"]
# print(f"Your shopping list is: {shopping_list}")

# new_item = input("Enter a new item to add: ")
# shopping_list.append(new_item)

# print(f"Updated list: {shopping_list}")
#-----------------------------------------------

#while loop
# value = 1
# while value <= 10:
#     print(value)
#     if value == 6:
#         break
#     value += 1
    
# value = 4
# while value <= 100:
#     print (value)
#     if value == 50:
#         continue 
#     elif value != 70:
#         print  ('there is no 70')
#     value += 5
#------------------------------------
# def greet(name):
#     print(f"Hello, {name}!")
    
    
# greet("ade")
# greet("dasd")

 #-----------------------------------   
#Use range() to loop a fixed number of times.
# for i in range(5):
    # print("Python is fun!")
#----------------------------------
 #Loop Control Statements
# break → stop the loop completely
# continue → skip the rest of the code and move to the next loop
# for i in range(1, 6):
#     if i == 3:
#         continue  # skip 3
#     if i == 5:
#         break     # stop when i == 5
#     print(i)
#----------------------------------------
# def count_up_to(n):
#     for i in range(1, n + 1):
#         print(i)

# count_up_to(5)
#--------------------------------------------

# def greet(name):
#     print(f"Hello {name}")
#     return "How are you today?"

# result = greet("Ade")
# print(result)
#--------------------------------------------
# # Display multiplication table for a given number

# num = int(input("Enter a number: "))

# for i in range(1, 11):
#     print(num, "x", i, "=", num * i)

#--------------------------------------------
# Find the sum of all even numbers between 1 and 10

# def sum_even_numbers(start, end):
#     total = 0
#     for i in range(start, end + 1):
#         if i % 2 == 0:
#             total += i
#     print(f"Sum of even numbers between {start} and {end} is {total}")

#-------------=--------------------------------------=-=============
#recursive function to calculate factorial
# def factorial(n):
#     if n == 0: #base case
#         return 1
#     else:
#         return n * factorial(n-1) #recursive case
# number = int(input("Enter a number to compute its factorial: "))
# result = factorial(number)
# print(f"The factorial of {number} is {result}")

 #--------=========================-------------------------------------
 #decorator function
# def emphasize(func):
#     def inner():
#         text = func().upper()
#         return text + "!!!"
#     return inner

# @emphasize
# def message():
#     return "python is fun"

# print(message())

#generator function
# total = sum(x * x for x in range(10))
# print(total)
#=  ---------------------------------------------
# Fibonacci generator
# def fibonacci():
#   a, b = 0, 1
#   while True:
#     yield a
#     a, b = b, a + b

# # Get first 100 Fibonacci numbers
# gen = fibonacci()
# for _ in range(100):
#   print(next(gen))
#-------------------------------------------------
#generator has methods
# next() and send() and close()
#to use the next() method we call it like this print(next(gen))
#to use the send() method we call it like this gen.send(value)
#to use the close() method we call it like this gen.close() it closes the generator
# def simple_generator():
#     yield 1
#     yield 2
#     yield 3
# gen = simple_generator()
# print(next(gen))  # Output: 1  
# print(gen.send(None))  # Output: 2
# print(next(gen))  # Output: 3   
# gen.close()  # Closes the generator
# # print(next(gen))  # This will raise StopIteration as the generator is closed 

#assignment
#define a func() with a global scope and then with slight call the same function with a local scope
#create a game under closure

#to push to got hub
# git add .
# git commit  -m "********"
# git commit origin main

# to register your guthub in the terminal
#   git config --global user.name "Your Name"
# git config --global user.email "
#  assignment try and catch this
#  except NameError:
#     print("An error occurred.")
#------------------------------
#another way to print odd numbers
# odd_numbers = list(range(1,15,2))
# print (odd_numbers
# )   
 