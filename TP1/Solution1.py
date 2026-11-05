#Problem 1 : Student Profile Card
name = "Sok Dara"
age = 20
major = "Data Science";
gpa = 3.67
is_scholar = True

print("=" * 30)
print(f"Name    : {name}") 
print(f"Age     : {age}")
print(f"Major   : {major}")
print(f"GPA     : {gpa:.2f}")
print(f"Scholar : {is_scholar}")
print("=" * 30)

for value in (name, age, major, gpa, is_scholar):
    print(repr(value), "->", type(value).__name__)

age = "20"
print(type(age))
print("This shows that Python uses dynamic typing. We don't have to declare a variable's data type beforehand and it also allows a variable to change its data type just by assigning a new value to it.")