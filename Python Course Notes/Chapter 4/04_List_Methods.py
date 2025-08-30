l1 = [1, 8, 4, 9, 3, 23]
l1.sort()
# Sorts the list in descending order (Small to Big)
print(l1)
# When we use the sort function it sorts the original 1st list itself it doesnt creates a newone.
l1.reverse()
# Reverse th list means ascending the list (Big to small)
l1.append(45) 
# This will add the number or string or anything in the bracket at the end of the list
l1.insert(0, 300)
# So this will add 300 at the first and become the index no 0
# Here the first number is the address for the charector 
# in the list and and the second number is the charecter itself
'''
In short inserts 300 at index 0
'''
l1.pop(0) 
# This will delete the number on index 2 means it will delete 300 in the list 
# as at the last update 300 was at index 0
l1.remove(23)
# This will remove the number 23 from the list
# ....