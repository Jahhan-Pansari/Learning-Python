# Creatong a empty set
b = set()
print(type(b)) # --> Class Set

# The below method is the way to add items in an empty set
b.add("Jahhan")
b.add(10)
# b.add([1, 3, 2, 4]) We cant add list in a set as we can change them
b.add((1, 3, 2, 4)) # We can add tuple as we cant change them
# b.add({4:5}) We cant add dictionary's in a set as we can change them
print(b)

'''
Sets are unordered
Are unindexed
there is no way to change the sets
No duplicate value
'''

# Adding a value repeatedly it does not chage the set.

print(len(b)) # Prints the length of this set
b.remove(10) # removes 5 from the set.
print(b)

print(b.pop()) # This pops a random Item from the set.
print(b)

# print(b.clear()) this makes the set empty as it clears everything available
# print(b)

