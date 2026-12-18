# read and write any files is handled in file I/O

# write any file 
# Method 1.

str = "hello my name is harshit i am a learner in python"

# with open("text.txt", "w") as f:
#     f.write(str)


# Method 2.

# fp = open("text.txt","w")
# fp.write(str)
# fp.close()


# Reading any file
# Method 1.

# with open("text.txt" , "r") as f:
#     b  = f.read()
#     print(b)


# fb = open("text.txt", "r")
# print(fb.read())
# fb.close



#append in file

with open("text.txt", "a") as f: 
    f.write("hello this is kartik")