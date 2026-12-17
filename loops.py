# for loops

for i in range(4):  # in range the value will range(start : end : step)  **very very important
    print(i+1)



list = [23,34,45,76,65,87]

for items in list:
    print(items)

name = "harshit"

for items in name:
    print(items)


# While loop
while(i < 10):
    print(i+1)
    i += 1
print("loop finished")    

#infinite loop 
# while True:
#     print("Hello")



#break statement
for i in range(1, 6):
    if i == 3:
        break
    print(i)

# continue statement
for i in range(1, 6):
    if i == 3:
        continue
    print(i)

#pass statement --> this doest execute any thing 
