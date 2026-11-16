# features of lists
# - mutable
# - duplicates
# - indexing
# - representation
# - ordered


# Lists are mutable, ordered, and allow duplicates
#index  0  1  2  3  4  5

nums = [1, 2, 3, 4, 5, 3]
print(nums)
print(nums[2])
print(type(nums))  # <class 'list'>


# List Constructor list()

nums = list((1, 2, 3, 4, 5, 3))
print(nums)
print(type(nums))  # <class 'list'>


names = ["Alice", "Bob", "Charlie"]
names[1] = "David"
# names[3] = "Alice"

print(names)
print(type(names))


# List methods

names = ["Alice", "Bob", "Charlie"]

names.append("Ram")
names.insert(2, "Sita")
names.pop()
names.remove("Sita")
names.clear()

del names

print(names)








# List methods

names = ["Alice", "Bob", "Charlie"]
names1 = ["David", "Eve", "Frank"]

lst1 = names.extend(names1)
print(lst1)

for i in names:
    print(i)

print(names.count("Alice"))
print(names.index("Bob"))
print(names.copy())
print(names.extend(names1))


# Sorting a list

n = [5, 7, 4, 1, 2]

narr = sorted(n)
print(narr)
print(n)

n.sort()
print(n)

n.reverse()
print(n)


# Copying a list

arr = [1, 2, 3]

newarr = arr.copy()
print(newarr)
print(arr)


# List Slicing

colors = ["red", "green", "blue", "yellow", "purple"]

colors[1:2] = ["black", "white"]
print(colors)