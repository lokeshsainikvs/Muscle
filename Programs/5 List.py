"""
LIst
Lists are used to store multiple items in a single variable.
Lists are one of 4 built-in data types in Python used to store collections of data, the other 3 are Tuple, Set, and Dictionary, all with different qualities and usage.
Lists are created using square brackets: Unicode was introduced to include every character in all languages and bring uniformity in encoding.
"""

"""
Ordered
When we say that lists are ordered, it means that the items have a defined order, and that order will not change.
Changeable
The list is changeable, meaning that we can change, add, and remove items in a list after it has been created.
Allow Duplicates
Since lists are indexed, lists can have items with the same value:
"""

"""
Lists are mutable. 
This means that elements of a list can be changed. 
"""

"""
List Methods
A) Initialization 
B) Insertion
C) Updation
D) Deletion
E) Access/Printing
F) Additional Function
"""

"""
List Initialization
"""

# Declaration Way 1
list1 = list()
print(type(list1))

# Declaration Way 2
list1 = []
print(type(list1))

# Simple Creation of list with elements
list1 = ["A","B","C","D"]
print(list1)




"""
List Insertion
"""

# Adding new element in the last  - Single unit
list1 = ["A","B","C","D"]
list1.append("F")
print(list1)

# Adding new elements in the last  - multiple unit
list1 = ["A","B","C","D"]
list1.extend(["F","G","H"])
print(list1)

# Adding a new element on a specific Index
list1 = ["A","B","C","D","F"]
list1.insert(4,"E")
print(list1)




"""
List Updation
"""

# using indexing
list1 = ["A","B","C","D"]
list1[2] = "Ravi"
print(list1)

# using Slicing
list1 = ["A","B","C","D"]
list1[1:3] = ["Ravi","Ajay"]
print(list1)




"""
List Deletion
"""

# remove any element 
list1 = ["A","B","C","D"]
list1.remove("D")
print(list1)

# removing Last element
list1 = ["A","B","C","D"]
list1.pop()
print(list1)

# removing element from a specific index
list1 = ["A","B","C","D"]
list1.pop(2)
print(list1)

# Special power of pop
list1 = ["A","B","C","D"]
var1 = list1.pop(2)
print(list1)
print(var1)

# another way to delete values from a specific index
list1 = ["A","B","C","D"]
del list1[1]
print(list1)




"""
List Access/Printing
"""

# using normal indexing
list1 = ["A","B","C","D","E","F"]
print(list1[0])

# using positive range / Slicing
list1 = ["A","B","C","D","E","F"]
print(list1[0:2])

# using positive stepsize
list1 = ["A","B","C","D","E","F"]
print(list1[0:5:2])

# using Negative Indexing
list1 = ["A","B","C","D","E","F"]
print(list1[-1])

# using Negative Range / Slicing
list1 = ["A","B","C","D","E","F"]
print(list1[-4:-1])

# using Negative step size
list1 = ["A","B","C","D","E","F"]
print(list1[-2::-1])




"""
List Additional Function
"""

""" Global Function """

# temporary sorting
list1 = [5,1,2,4,3]
print(sorted(list1))
print(list1)

# Use of Membership Function 
list1 = ["A","B","C","D"]
print("A" in list1)
print("Z" in list1)

# finding maximum char
list1 = ["A","B","C","D"]
print(max(list1))

# finding maximum intger
list1 = [1,2,3,4,5]
print(max(list1))

# finding minimum char
list1 = ["A","B","C","D"]
print(min(list1))

# finding minimum intger
list1 = [1,2,3,4,5]
print(min(list1))

# finding sum intger
list1 = [1,2,3,4,5]
print(sum(list1))

# finding length of list
list1 = ["A","B","C","D"]
print(len(list1))




""" Data Type specific function """

# permanent sorting
list1 = [5,1,2,4,3]
list1.sort()
print(list1)

# extending list
list1 = ["A","B","C"]
list2 = ["X","Y","Z"]
list1.extend(list2)
print(list1)

# reverse the order
list1 = ["A","B","C","D"]
list1.reverse()
print(list1)

# copy List
list1 = ["A","B","C","D"]
list2 = list1.copy()
print(list2)

# join two list
list1 = ["A","B","C"]
list2 = ["X","Y","Z"]
list3 = list1 + list2
print(list3)

# count specific element
List = [1, 2, 3, 1, 2, 1, 2, 3, 2, 1]
print(List.count(1))

# find an element
List = [1, 2, 3, 1, 2, 1, 2, 3, 2, 1]
print(List.index(2))





"""
Sorting
"""

# temporary sorting
list1 = [5,1,2,4,3]
print(sorted(list1))
print(list1)

# permanent sorting
list1 = [5,1,2,4,3]
list1.sort()
print(list1)

