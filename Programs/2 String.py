"""
String
A string is a sequence of characters.
A character is simply a symbol. For example, the English language has 26 characters.
Computers do not deal with characters, they deal with numbers (binary). Even though you may see characters on your screen, internally it is stored and manipulated as a combination of 0s and 1s.
This conversion of character to a number is called encoding, and the reverse process is decoding. ASCII and Unicode are some of the popular encodings used.
In Python, a string is a sequence of Unicode characters. Unicode was introduced to include every character in all languages and bring uniformity in encoding.
"""

"""
Strings are immutable. 
This means that elements of a string cannot be changed once they have been assigned. We can simply reassign different strings to the same name.
"""

"""
String Methods
A) Initialization 
B) Insertion
C) Updation
D) Deletion
E) Access/Printing
F) Additional Function
"""

"""
String Initialization
"""

# Empty string using " "
str1 = ""
print(str1)
print(type(str1))

# Empty string using ' '
str1 = ''
print(str1)
print(type(str1))

# One Line string using " "
str1 = "RAVI"
print(str1)
print(type(str1))

# One Line string using ' '
str1 = 'RAVI'
print(str1)
print(type(str1))

# Multiline string using ""
str1 = """RAvi
Python
Course"""
print(str1)
print(type(str1))

# Multiline string using ""
str1 = '''RAVI
Python
Course'''
print(str1)
print(type(str1))



"""
String Insertion
"""

# 1 string format
str1 = "Mohit"
str2 = "Company: " + str1
print(str2)

# 2 string format
str1 = "Mohit"
str2 = "Company:"
print(str2,str1)

# 3 string format
str1 = "Mohit"
str2 = "Company:"
print(str2+str1)

# 4 string format
str1 = "Mohit"
str2 = "Company:"
str3 = str2 + " " + str1
print(str3)



"""
String Updation

Updation with slicing and indexing is not possible.
As Strings are immutable. 
This means that elements of a string cannot be changed once they have been assigned. We can simply reassign different strings to the same name.

Still, we have alternate of this using replace. 
"""

# update Bananas with apples
txt = "I like bananas"
x = txt.replace("bananas", "apples")
print(x)



"""
String Deletion

Deletion with slicing and indexing is not possible.
As Strings are immutable. 
This means that elements of a string cannot be changed once they have been assigned. We can simply reassign different strings to the same name.

Still, we have alternate of this using replace. 
"""

# delete like
txt = "I like bananas"
x = txt.replace("like ", "")
print(x)



"""
String Access/Printing
"""

# priting whole string
str1 = "RAVI"
print(str1)

# priting muplitple strings 
str1 = "RAVI"
str2= "Python"
print(str1,str2)

# using positive indexing
str1 = "RAVI"
print(str1[0])

# using positive Slicing
str1 = "RAVI"
print(str1[0:2])

# using Negative Indexing
str1 = "RAVI"
print(str1[-1])

# using Negative Slicing
str1 = "RAVI SUTHAR"
print(str1[-4:-1])



"""
String Additional Function
"""


""" Global Function """

# use of len global function
str1 = " Hello, Mohit! "
print(len(str1))

# use of type function
str1 = " Hello, Mohit! "
print(type(str1))

# use of del to delete variable
str1 = " Hello, Mohit! "
del str1
# print(str1)
# the above print will result into error



""" Data Type specific function """

# Converting to lower case
str1 = " Hello, Mohit! "
print(str1.lower())
print(str1)

# checking  lower case
str1 = "ravi"
print(str1.islower())
str1 = "Ravi"
print(str1.islower())

# Converting to Upper case
str1 = " Hello, Mohit! "
print(str1.upper())
print(str1)

# checking  upper case
str1 = "RAVI"
print(str1.isupper())
str1 = "Ravi"
print(str1.isupper())

# Converting to title case 
str1 = " hello, Mohit! "
print(str1.title())
print(str1)

# checking  title case
str1 = "Ravi"
print(str1.istitle())
str1 = "ravi"
print(str1.istitle())

# removing all spaces from start and last
str1 = " Hello, Mohit! "
str1 = str1.strip()
print(str1+"!")
print(type(str1))

# removing all spaces from start 
str1 = " Hello, Mohit! "
str1 = str1.lstrip()
print(str1+"!")
print(type(str1))

# removing all spaces from last
str1 = " Hello, Mohit! "
str1 = str1.rstrip()
print(str1+"!")
print(type(str1))

# find to find the index of occurance
txt = "Hello, welcome to welcome my world."
x = txt.find("welcome")
print(x)

# count no of times the word occurs
txt = "I love apples, apple are my favorite fruit"
x = txt.count("apple")
print(x)

# Check if all the characters in the text are alphanumeric
txt = "Company12"
x = txt.isalnum()
print(x)

# Check if all the characters in the text are letters
txt = "CompanyX"
x = txt.isalpha()
print(x)

# Check if all the characters in the text are digits
txt = "50800"
x = txt.isdigit()
print(x)

# Make the lower case letters upper case and the upper case letters lower case
txt = "Hello My Name Is PETER"
x = txt.swapcase()
print(x)


"""
Raw String
"""

# here all escape character will work
print("This is \ngood example")

# here each n every character will be a part of string
print(r"This is \ngood example")



"""
Split and join
"""

# split string 1
str1 = "Hello this is Python"
x = str1.split()
print(x)

# split string 2
str1 = "Hello*this*is*Python"
x = str1.split("*")
print(x)

# join list
list1 = ['Hello', 'this', 'is', 'Python']
str1 = " ".join(list1)
print(str1)



"""
Type Conversion
"""

# from integer
var1 = 4
str1 = str (var1)
print(type(var1))
print(type(str1))

# from float
var1 = 10.6
str1 = str (var1)
print(type(var1))
print(type(str1))

# from bool
var1 = True 
str1 = str (var1)
print(type(var1))
print(type(str1))

# from bool
var1 = False
str1 = str (var1)
print(type(var1))
print(type(str1))
