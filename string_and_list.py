# 1. creating a string
name = 'harshit' # knwon as single quotes string

name = "harshit" # knwon as double quotes string

name = ''' hello
 welcome to the python programming ''' # knwon as triple single quotes string

name = """ hello
 welcome to the python programming """ # knwon as triple single quotes string

#2. acessing character of string

my_name = "kartikdubey"
print(my_name[0]) 
print(my_name[1])  #this is positive index
print(my_name[2])

print(my_name[-1])
print(my_name[-2]) # this is negative index

# 3. String slicing    String[start: end : stop]
name = "PYTHON"
print(name[0:3])  # PYT
print(name[2:5])  # THO
print(name[:4])   # PYTH
print(name[2:])   # THON
print(name[:])    # PYTHON

#steps
print(name[1::3])
print(name[::2])
print(name[1::])
print(name[::-1])



#methods in string
name = "harshit"
print(name.capitalize())
print(name.upper())     #.........etc

# Strings are immutable              **********



# List in python  --> collectio of diffrent type of data types
# mainly lists  are mutable can be change


l1 = [2,34,45,67,89,"harry"]
print(l1)

#indexing in list
print(l1[0])
print(l1[0:4])
print(l1[::-1])

# methods in list 

l1.append(23)
l1.count(2)
l1.insert(2,3)
l1.pop(2)               # these are difrent methods in list
l1.remove(67)
l1.clear()
l1.reverse()
print(l1)