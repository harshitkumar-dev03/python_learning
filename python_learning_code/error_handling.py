# error handling in python
try:
    num = input("enter a number")
    b = ( 7 + num)
    print(b)
except Exception as e :
    print("some error ocuured" , e)
