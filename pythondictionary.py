thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}

#Dictionary items are ordered, changeable, and do not allow duplicates.
print(thisdict["brand"])

print(len(thisdict))

x = thisdict.get("model")
print(x)

print(thisdict.keys())

print(thisdict.values())

print(thisdict.items()) #will return each pair of key value

print("model" in thisdict)

del thisdict["model"]
print(thisdict)

mydict = thisdict.copy()
print(mydict)

thisdict.clear() #empties the dictionary
print(thisdict)

del thisdict
print(thisdict) #this will cause an error because "thisdict" no longer exists.