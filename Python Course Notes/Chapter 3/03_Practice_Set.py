# This is the practie set for Chapter 3

# Q1
# Display a user entered name followed by good afternoon using the inp func
'''
name = input("What is your name: ")
greetings = "Good Afternoon, "
print(greetings + name)
'''

# Q2
# Write a letter format which includes users name and date at their place
'''
name = input("What is your name: ")
date = input("What is todays date: ")
# lettername = print("Dear", + name)
dear = "Dear "
print(dear + name)
print(" You are selected!")
print(date)
'''

# Q3
# Write a program to detect double spaces in a string
'''
story = "My  name  is  jahhan  pansari"
print(story.count("  "))

# Question 4 is in continuation to replace the double spaces with sing once

print(story.replace("  ", " "))
'''

# Q5
# Format the following letter using escape squesnce charecters

letter = "Dear Harry, This Python course is helpful. Thanks!"
print("Dear Harry,\n\tThis Python Course is helpful.\n\tThanks!")