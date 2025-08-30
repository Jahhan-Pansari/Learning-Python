story = "Once upon there was a boy named Jahhan who was learning python."

# String Functions

# There is a huge string named story how cam we find its length.
print(len(story))
# To find that does the string ends with this or not it returns true or false
# As this string ends with python. so the output is true.
print(story.endswith("python."))
# as I wrote a in the double quotes it will count the number of letters a in the whole string. 
# We can also write words digits symbols to count them in the string.
print(story.count("a"))
# this is used to capitalize the first alphabet in the string.
print(story.capitalize())
# This is used to find a partiular charecter or words or something in the string
# its answer will be a number which will be the index of the first letter of the word we wrote
# This only represents the 1st occurence.
print(story.find("Jahhan"))
# This is used to replace a part or a word to your choice for eg.
# This will replace all the jahhan word with Vedant.
print(story.replace("Jahhan", "Vedant"))