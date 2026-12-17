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
print(name.upper())