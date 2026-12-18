# dictionary and their maethods

dict1 = {} # this is an empty dictionary


name = {"name" : "kartik", "class": "btech",
         "work": "devolper", "status":"single"}

marks = {"harshit": 23, "meera": 45,
          "sohan": 54, "rahul": 76}

marks["kartik"] = 34
print(name,marks)

print(marks["harshit"])
print(name.get("name"))
print(name.pop("class"))        # methods of dictionary
print(name.items())
print(name.keys())
print(name.values())

print(name)