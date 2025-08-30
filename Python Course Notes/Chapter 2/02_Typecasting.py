'''If
a = "3000"
That is a string not an int as we have enclosed
it in double quotes. if i add hundred in a right now
print(a+100)
So it will show an error as we are adding a int in a str so in this case we can use typecasting'''

# Method of Type Casting
# a = "3000"
# print(a+100)
# Output = TypeError
# This is a wrong method 

a = 3000
a = int(a)      # << Do this before adding it
'''This formula detects if there are only number in a string so it changes the class 
from str to int only if the str contains digits and nothing else.'''
print(a+100)
# Output = 3100
# Correct Method

# This same method can be used to convert a str to int and a int to str also...

'''
str(31) = "31" Method for int to str
int("31") = 31 Method for str to int
float(31) = 31.0 Method for int to float
'''
