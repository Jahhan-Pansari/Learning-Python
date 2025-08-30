'''
Files are a way to save your files for ever
A python program can talk read or edit a file.
Ypes of Filexs:
.txt (text files)
.jpg (Binary Files)
How can we read, edit and delete files using python programming.
'''

# Open a file function
'''
open("filename.filetype", "mode of openning")
'''
# Filename: The name of your file
# Filetype: The types of files, Eg. jpg, jpeg, txt...
# Mode of opening:

# How to read a txt file

f = open('sample.txt', "r")
data = f.read
print(data)
f.close()