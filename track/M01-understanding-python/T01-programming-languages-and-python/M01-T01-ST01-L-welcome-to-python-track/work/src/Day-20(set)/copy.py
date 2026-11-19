# 1. Shallow Copy
# A shallow copy creates a new outer object, but the nested objects are still shared between the original and copied objects.

import copy
a = [[1, 2], [3, 4]]
b = copy.copy(a)
b[0][0] = 100
print("Original:", a)   #Original: [[100, 2], [3, 4]]
print("Copied:", b)     # Copied: [[100, 2], [3, 4]]



# 2. Deep Copy
# A deep copy creates a completely independent copy, including all nested objects.

import copy
a = [[1, 2], [3, 4]]
b = copy.deepcopy(a)
b[0][0] = 100
print("Original:", a)   # Original: [[1, 2], [3, 4]]
print("Copied:", b)     # Copied: [[100, 2], [3, 4]]




# Set - {} unordered, unindexed, no duplicates
# Mutable (items are unchangeable but add or remove is possible)

fruits = {"apple", "banana", "kiwi", "apple"}
print(fruits, type(fruits))

# Set Constructor
stu_info = set(("Ram", 23, 89.65, "a"))
print(stu_info, type(stu_info))

fruits2 = set(("apple", "banana", "kiwi"))
print(fruits2, type(fruits2))

# Set Methods

# add()
fruits = {"apple", "banana", "kiwi", "apple"}
nfruits = {"orange", "lemon", "grapes"}

fruits.update(nfruits)
print(fruits)

# remove()
fruits.remove("banana")
print(fruits)

# discard()
fruits.discard("apple")
print(fruits)

# pop() - last element removed (arbitrary element)
fruits.pop()
print(fruits)

# clear()
fruits.clear()
print(fruits)

# del
del fruits
# print(fruits)

# Loop
fruits = {"apple", "banana", "kiwi"}

for i in fruits:
    print(i)

# Immutable Frozenset
fruits = frozenset({"apple", "banana", "kiwi"})
print(fruits, type(fruits))

for i in fruits:
    print(i)

# fruits.add("orange")  # Error: frozenset is immutable
# print(fruits)













# ==================================
# PYTHON SET - ALL METHODS
# ==================================

# Creating sets
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print("Set A:", a)
print("Set B:", b)


# 1. add()
a.add(10)
print("Add:", a)


# 2. update()
a.update({20, 30})
print("Update:", a)


# 3. remove()
a.remove(10)
print("Remove:", a)


# 4. discard()
a.discard(20)
print("Discard:", a)


# 5. pop()
x = a.pop()
print("Pop:", x)
print("After Pop:", a)


# 6. copy()
c = a.copy()
print("Copy:", c)


# 7. union()
print("Union:", a.union(b))


# 8. intersection()
print("Intersection:", a.intersection(b))


# 9. difference()
print("Difference A-B:", a.difference(b))
print("Difference B-A:", b.difference(a))


# 10. symmetric_difference()
print("Symmetric Difference:",
      a.symmetric_difference(b))


# 11. issubset()
x = {1, 2}
y = {1, 2, 3, 4}

print("Subset:", x.issubset(y))


# 12. issuperset()
print("Superset:", y.issuperset(x))


# 13. isdisjoint()
p = {1, 2, 3}
q = {4, 5, 6}

print("Disjoint:", p.isdisjoint(q))


# 14. intersection_update()
x = {1, 2, 3, 4}
y = {3, 4, 5, 6}

x.intersection_update(y)
print("Intersection Update:", x)


# 15. difference_update()
x = {1, 2, 3, 4}
y = {3, 4, 5, 6}

x.difference_update(y)
print("Difference Update:", x)


# 16. symmetric_difference_update()
x = {1, 2, 3, 4}
y = {3, 4, 5, 6}

x.symmetric_difference_update(y)
print("Symmetric Difference Update:", x)


# 17. clear()
a.clear()
print("Clear:", a)


# ==================================
# OTHER SET OPERATIONS
# ==================================

# Membership
s = {10, 20, 30}

print(10 in s)
print(50 not in s)

# Length
print("Length:", len(s))

# Loop
for i in s:
    print(i)


# ==================================
# FROZENSET
# ==================================

f = frozenset({1, 2, 3, 4})

print("Frozenset:", f)
print("Union:", f.union({4, 5, 6}))
print("Intersection:", f.intersection({2, 3, 5}))
print("Difference:", f.difference({3, 4}))
