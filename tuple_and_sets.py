t1 = (2,34,45,7,56,2)
print(t1[1])

print(t1.count(2))
print(t1.index(34))

#t1[1] = 23 #tuple are immutable so this line through an error
print(t1) 

print(t1[0:5])

#tuple support indexing and methods 



# sets in python # collection of well-defined object


s1 = {11,12,13,14,15,16}
s2 = {23,45,65,75,87}
print(s1)

#print(s1[0]) # set is not indexed 
print(s1.union(s2))
print(s1.clear())
# s1.remove(4)
# s1.pop()
print(s1)
