a = """
this is multiline string
it is
"""

b = "this is,my string"
print(b[2])

for x in b:
    print(x)

print(len(b))

print("this" in b)

print("this" not in b)

#slicing
#Get the characters from position 2 to position 5 (not included):
print(b[2:5])
print(b[:5])  #prints from start

print(b.upper())

print(b.lower())

print(b.replace("this","that"));

print(b.strip()) #trim whitspace from the beginning and the end

e = b.split(",")

print(e)

m = "this is my second string"

print(f"this is an example of f string {m}");

#escape character
#\', \", \n, \t. \\

print(b.isdigit())

print(b.index("i"));
#---------------------------------------------------
#Comparsion operators: ==,<,>,<=,>=,!=
#--------------------------------------------------
#Logical operators: and or not


