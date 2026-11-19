
# Dictionaries - {key:value}
# Key is immutable and value can be anything
# Values can be duplicated

dict1 = {
    "name": "John",
    "age": 30,
    "city": ["New York", "USA", "Germany"]
}

dict1["name"] = "Doe"

print(dict1)
print(dict1.keys())
print(dict1.values())
print(dict1.items())
print(type(dict1))
print(dict1["name"])
print(dict1["city"][1])


# Constructor

stu_info = dict(name="Ram", age=30, city="USA")

# Adding elements
stu_info["salary"] = 50000

# Updating elements
stu_info["salary"] = 30000

stu_info.update({"salary": 20000})

# Removing elements
stu_info.pop("age")

stu_info.popitem()  # Removes last inserted item

del stu_info["city"]

# Clear dictionary
stu_info.clear()

# Delete dictionary
del stu_info

# print(stu_info)


# Loop dictionaries

dict1 = {
    "name": "John",
    "age": 30,
    "city": ["New York", "USA", "Germany"]
}

# Loop through values
for i in dict1.values():
    print(i)


# Dictionary Methods

print(dict1.get("name"))
print(dict1.get("salary", 0))

# fromkeys()
print(dict1.fromkeys(["name", "age", "city"]))

# setdefault()
print(dict1.setdefault("name", "John"))

# copy()
dict2 = dict1.copy()
print(dict2)
