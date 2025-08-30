# Concatinating two strings

# greeting = "Good morning, "
# name = "Jahhan"
# c = greeting + name
# print(c)

# You can print a single charecter from a string by indexing the string charecters
name = "Jahhan"
'''
name = "Jahhan"
# This is indexing
0   1   2   3   4   5
J   A   H   H   A   N 
print(name[0]) = J
print(name[1]) = A
print(name[2]) = H
print(name[3]) = H
print(name[4]) = A
print(name[5]) = N
'''

# String Slicing
'''
# This is indexing
0   1   2   3   4   5
J   A   H   H   A   N '''

# print(name[0:4]) = Jahh not Jahha
# print(name[1:4]) = ahh not Jahh
'''
If i saw python print(name[0:4])
it will print the charecters of 0, 1, 2, 3 but not 4
this is a rule of python in this way it doesn't prints the charecter assigned to 4
'''

# If i write
'''
print(name[0:]) = Jahhan
print(name[1:]) = ahhan
print(name[2:]) = hhan
......
'''
# The Output will start with that chareter which is assigned to our written number 
# Will go on till the end of the string.
print(name[1:])
