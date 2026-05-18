def firstFunction():
    return "Hello world"

def my_function(name = "friend"):
  print("Hello", name)

my_function("Tobias")
my_function()

#Keyword Arguments
#Positional Arguments

#You can mix positional and keyword arguments in a function call.
#However, positional arguments must come before keyword arguments

my_function("dog", name = "Buddy", age = 5)
############################################################
#The *args parameter allows a function to accept any number of positional arguments.
#Inside the function, args becomes a tuple containing all the passed arguments

def my_function6(*args):
  print("Type:", type(args))
  print("First argument:", args[0])
  print("Second argument:", args[1])
  print("All arguments:", args)

my_function6("Emil", "Tobias", "Linus")

def my_function9(greeting, *names):
  for name in names:
    print(greeting, name)

my_function9("Hello", "Emil", "Tobias", "Linus")

#Arbitrary Keyword Arguments
#The **kwargs parameter allows a function to accept any number of keyword arguments

def my_function1(**myvar):
  print("Type:", type(myvar))
  print("Name:", myvar["name"])
  print("Age:", myvar["age"])
  print("All data:", myvar)

my_function1(name = "Tobias", age = 30, city = "Bergen")

#Using **kwargs with Regular Arguments
def my_function2(username, **details):
  print("Username:", username)
  print("Additional details:")
  for key, value in details.items():
    print(" ", key + ":", value)

my_function2("emil123", age = 25, city = "Oslo", hobby = "coding")