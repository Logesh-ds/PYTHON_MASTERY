# Set Program Example

# Creating a set
numbers = {1, 2, 3, 4, 5}
print("Original Set:", numbers)

# Adding an element
numbers.add(6)
print("After adding 6:", numbers)

# Removing an element
numbers.remove(3)
print("After removing 3:", numbers)

# Creating another set
set2 = {4, 5, 6, 7, 8}

# Union
print("Union:", numbers.union(set2))

# Intersection
print("Intersection:", numbers.intersection(set2))

# Difference
print("Difference:", numbers.difference(set2))