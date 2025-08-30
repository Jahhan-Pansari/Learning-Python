def percent(marks):
    p = ((marks[0] + marks[1] + marks[2] + marks[3])/400 )*100
    return p

marks1 = [45, 78, 86, 77]
percentage1 = percent(marks1)

marks2 = [75, 98, 88, 78]
percentage2 = percent(marks2)
print(percentage1, percentage2)

# We can use the def function to make a function to reuse it any time and as much times as we want.
'''
The format is :- 
def func1():
    print("Hello World")
This can be called any number of times anywhere in the program.
Whenever I have to call the func
put the name and the parenthisis
for eg. func1()
'''
