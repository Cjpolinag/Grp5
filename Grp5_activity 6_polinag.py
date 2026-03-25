# Create a script that runs a condition in an if statement (returns True or False)
def check_grade(grade):
    return grade >= 75   # This already returns True or False

# Input
grade = int(input("Enter your grade: "))
result = check_grade(grade)

# Output
print("Passed:", result)

print()

# LIST (String, Int, Boolean)
my_list = ["John Chris M. Polinag", 19, True]

# TUPLE (String, Int, Boolean)
my_tuple = ("BSIT - 1O", 1, False)

# SET (String, Int, Boolean)
my_set = {"Rice", 2, True}

# DICTIONARY (String, Int, Boolean)
my_dict = {
    "name": "John Chris M. Polinag",
    "course": "BSIT - 1O",
    "age": 19,
    "is_working_student": False
}

print("---- Display Outputs ----")
print("List:", my_list)
print("Tuple:", my_tuple)
print("Set:", my_set)
print("Dictionary:", my_dict)

print("\n---- Accessing Data ----")
# Access List
print("List Name:", my_list[0])
print("List Age:", my_list[1])
print("List Status:", my_list[2])

# Access Tuple
print("Tuple Course:", my_tuple[0])
print("Tuple Year:", my_tuple[1])
print("Tuple Status:", my_tuple[2])

# Access Dictionary
print("Dictionary Name:", my_dict["name"])
print("Dictionary Course:", my_dict["course"])
print("Dictionary Age:", my_dict["age"])
print("Dictionary Working Student:", my_dict["is_working_student"])