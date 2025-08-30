dictionary = {
    "Swift": "Very fast",
    "Mouse": "An animal",
    "Marks": [1, 5, 10]
}
#   Key      Value

print(dictionary.keys())
# Prints all the keys of the dictionary the class of it is dict keys
print(dictionary.values())
# Prints all the values of the dictionary the class of it is dict values
print(dictionary.items())
# Prints all the keys and items of the whole dictionary
print(dictionary)
updateDict = {
    "Jahhan": "Human"
}
dictionary.update(updateDict) 
# This will add all the items of the update list to the old dict
print(dictionary)
# Now there is a key Named Jahhan and its value is human and now I again update the dictionary
reupdateDict = {
    "Jahhan": "Boy"
}
dictionary.update(reupdateDict) 
# So it will change the old value instead of adding new it will make Jahhan a human to Jahhan a boy.
print(dictionary.get("Jahhan"))
# This and the print(dictionary["Jahhan"]) will show the same result and if i make it jahhan 2 so then .get method will show none
# where else squarebracket method will throw an KeyError.