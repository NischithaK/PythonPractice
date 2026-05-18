#A set is a collection which is unordered, unchangeable*, and unindexed.
#Set itself is mutable → items can be added/removed
#Set items must be immutable → elements inside set cannot change
#means we cannot add mutable items to set, it should be non mutable
#For ex: we can add multiple tuples, string, numbers to it.. but not dictionaries/list as they are mutable
thisset = {"apple", "banana", "cherry"}
print(thisset)

thisset1 = {"apple", "banana", "cherry", "apple"}
print(thisset1)

#The values True and 1 are considered the same value in sets, and are treated as duplicates:

print(len(thisset1))

#You cannot access items in a set by referring to an index or a key.

for x in thisset1:
    print(x)

print("banana" in thisset1)
print("banana" not in thisset1)

thisset1.add("orange")
print(thisset1)

tropical = {"pineapple2", "mango2", "papaya2"}
#The object in the update() method does not have to be a set, 
#it can be any iterable object (tuples, lists, dictionaries etc.).
thisset1.update(tropical)
print(thisset1)

thisset1.remove("mango2"); #throws exception if the item doesnt exist
print(thisset1)

thisset1.discard("mango2") #doesnt throws exception if the item does nt exist
print(thisset1)

thisset1.clear()
print(thisset1)

del thisset1  #deletes the set completely
print(thisset1) #this line throws exception since the set is deleted completed






