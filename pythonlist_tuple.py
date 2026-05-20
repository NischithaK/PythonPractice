#list tutorial
a = ["mango","banana","campoy"]

print(len(a))

list1 = ["abc", 34, True, 40, "male"]

print(a[2:5]);

print("apple" in a);

list1.insert(2,99);
print(list1);

list1.append(21);

#to concatenate two list:
list1.append(a)
print(list1)

#The extend() method does not have to append lists, you can add any iterable object (tuples, sets, dictionaries etc.).
b={1: "ab",2:"cd"} #if we add dictionary, then only dictionary keys will be added
list1.extend(b)
print(list1)

list1.remove("abc");
print(list1);

del list1[0]
print(list1);

for x in list1:
    print(x);

#Loop through indexes:
for x in range(len(list1)):
   print(list1[x])

list1.clear()
print(list1)

#List comprehension is something is doing an action in a single line instead of loop
#newlist = [expression for item in iterable if condition == True]
newlist = [x for x in list1 if x != "apple"]

list1.sort(); 
#for string it will sort in alphabetical order(Case sensitive)
#for number ascending order

#copy list
mylist = ["a", "b","c"]
newList1 = mylist.copy();

#list append
thirdList = mylist+newList1

#list reverse
thirdList.reverse()
#############################################################
#tuple tutorial
#Tuple items are ordered, unchangeable, and allow duplicate values.

myTuple =(2,4,5,6,7)
print(myTuple)
print(len(myTuple))

print(myTuple[1])
print(myTuple[2:4])

x = list(myTuple);
x[1] = 21
myTuple = tuple(x);
print(myTuple)

for y in myTuple:
    print(y)

secTuple = ("mango","apple")
w = secTuple+myTuple

print(secTuple.index("mango"))



