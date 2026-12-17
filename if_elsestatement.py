# if else conditon


if True:
    print ("this will always true")   # this will print only then when if condition becomes true otherwise nothing will print


age = int(input("Enter your age :"))

if age > 18:
    print("you are adult")
else:                            #if condition false then else executed 
    print("you are minor")



#if -elif-else conditon 

if (age>18):
    print("you are adult")
elif age == 15:
    print("you are less than 3 to adult")
else:
    print("you are minor")



#nested if- else

if (age>18):
    if(age < 20):
        print("you are less than 20")
elif age == 15:
    print("you are less than 3 to adult")
else:
    print("you are minor")







# MATCH - CASE IN PYTHON 

# match expression:
#     case value1:
#         # Code execute hoga
#     case value2:
#         # Code execute hoga
#     case value3:
#         # Code execute hoga
#     case _:
#         # Default code

day = 4
match day:
    case 1:
        print("sunday")
    case 2:
        print("monday")
    case 3:
        print("tuesday")
    case 4:
        print("wednesday")
    case 5:
        print("thursday")
    case _:
        print("friday")