fruits = ["apple", "banana", "mango", "grapes", "orange"]
print("Original fruit list:", fruits)

fruits.append("pineapple")
print("After adding pineapple:", fruits)

fruits.remove("banana")
print("After removing banana:", fruits)


# ---------------- TUPLE ----------------

student_info = ("Abdul Wahid", 19, "Haripur")

print("\nName:", student_info[0])
print("Age:", student_info[1])
print("City:", student_info[2])


# ---------------- SET ----------------

numbers_set = {1, 2, 3, 4, 2, 3, 5}
print("\nOriginal set:", numbers_set)

numbers_set.add(6)
print("Set after adding 6:", numbers_set)


# ---------------- DICTIONARY ----------------

student = {
    "Name": "Abdul Wahid",
    "Age": 19,
    "Course": "BSAI"
}

print("\nName from dictionary:", student["Name"])

student["Age"] = 20
print("Updated age:", student["Age"])

student["City"] = "Haripur"
print("Dictionary after adding city:", student)


# ---------------- LIST TO SET ----------------

num_list = [10, 20, 30, 20, 40, 10, 50, 60, 50, 70]
print("\nList of 10 numbers:", num_list)

unique_set = set(num_list)
print("Unique values after converting to set:", unique_set)
