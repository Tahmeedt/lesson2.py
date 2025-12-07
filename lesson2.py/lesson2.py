
name = "Penguin"
age = 15
is_student = True
weight = 38.5

print(f"Name: {name}")
print(f"Data Type of name is {type(name)}")
print(f"Age: {age}")
print(f"Data Type of age is {type(age)}")
print(f"is_student: {is_student}")
print(f"Data Type of is_student is {type(is_student)}")
print(f"Weight: {weight}")
print(f"Data Type of weight is {type(weight)}")

print("\n After Type Casting...")
age = str(age)
print(age)
print(f"Data type of age is: {type(age)}")
weight = int(weight)
print(weight)
print(f"Data type of weight is: {type(weight)}")
