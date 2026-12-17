# def function_name():
#     # Function body
#     # Code to execute

def greet():
    print("hello world")
greet()


# function with arguments

def letter(name , age):
    st = f" hey mam,\n this is {name} and my {age} is this and i am unable"
    print(st)


letter("kartik", 24)
letter("harshit" , 33)   


# return in function 

def average(val1, val2):
    return (val1+val2)/2
print(average(10,20))