"""
Operator

Operators are special symbols in Python that carry out arithmetic or logical computation. 
The value that the operator operates on is called the operand.

Types of Operator
1. Arithmetic operators
2. Assignment operators
3. Comparison operators
4. Logical operators
5. Identity operators
6. Membership operators
7. Bitwise operators
"""



"""
> Python Arithmetic Operators
Arithmetic operators are used with numeric values to perform common mathematical operations.
1. Addition +
2. Subtraction -
3. Multiplication *
4. Division /
5. Modulus %
6. Exponentiation **
7. Floor division //
"""


""" Addition + 
Adds values on either side of the operator."""

# example 1
print( 2 + 2 )

# example 2
a = 10
b = 20
c = a + b
print("Addition =",c)


""" Subtraction - 
Subtracts right hand operand from left hand operand."""

# example 1
print( 3 - 2 )

# example 2
a = 10
b = 20
c = a - b
print("Subtraction =",c)


""" Multiplication * 
Multiplies values on either side of the operator"""

# example 1
print( 3 * 2 )

# example 2
a = 10
b = 20
c = a * b
print("Multiplication =",c)


""" Division / 
Divides left hand operand by right hand operand"""

# example 1
print( 3 / 2 )

# example 2
a = 10
b = 20
c = a / b
print("Division =",c)


""" Modulus % 
Divides left hand operand by right hand operand and returns remainder"""

# example 1
print( 3 % 2 )

# example 2
a = 10
b = 20
c = a % b
print("Modulus =",c)

# Example 3
print(3%4)

# Example 4
print(-3%4)

# Example 5
print(-2%4)

# Example 6
print(-1%4)

# Example 7
print(-1%4)

# Example 8
print(-1%-4)

# Example 9
print(-7%4)

# Example 10
print(6%-4)

# Example 11
print(-7%-4)

# Example 12
print(7%-4)

# Example 13
print(-7%5)

# Example 14
print(-7%-4)

# Example 15
print(-8%7)

# Example 16
print(-4%3)

# Example 17
print(-7%-6)

# Example 18
print(-4%9)


""" Exponentiation ** 
Performs exponential (power) calculation on operators"""

# example 1
print( 3 ** 2 ) # as same as 3*3

# example 2
a = 10
b = 4
c = a ** b #as same as 10*10*10*10
print("Exponentiation =",c)


""" Floor division // 
integer division / complete division / floor division
The division of operands where the result is the quotient in 
which the digits after the decimal point are removed. 
But if one of the operands is negative, the result is floored, 
i.e., rounded away from zero (towards negative infinity) −"""

# Rule - The direction of denominator decides the direction of final answer

# example 1
print( 3 // 2 )

# example 2
a = 10
b = 20
c = a // b
print("Floor division =",c)

# Example 3
print(3//4)

# Example 4
print(7//4)

# Example 5
print(-7//4)

# Example 6
print(-7//-4)

# Example 7
print(-8//5)

# Example 8
print(-8//-5)

# Example 9
print(-11/-6)

# Example 7
print(-11//-6)

# Example 8
print(-12//7)

# Example 9
print(-11//-5)

# Example 7
print(-13//8)

# Example 8
print(-4//-3)

# Example 9
print(-7//4)

# Example 7
print(-7//-4)


"""
> Python Assignment Operators
Assignment operators are used to assign values to variables.
1. Equals to =
2. Addition +=
3. Subtraction -=
4. Multiplication *=
5. Division /=
6. Modulus %=
7. Exponentiation **=
8. Floor division //=
"""


"""Equals to =
Assigns values from right side operands to left side operand
c = a + b assigns value of a + b into c """

# example 1
int2 = 20
print("Initial Value",int2)
int2 = 40
print("Final Value",int2)

# example 2
int1 = 10
int2 = 20
print("Initial Value",int2)
int2 = int1
print("Final Value",int1)

"""Addition +=
It adds right operand to the left operand and assign the result to left operand
c += a is equivalent to c = c + a """

# way 1
int1 = 10
print("Initial Value",int1)
int1 = int1 + 5 
print("Final Value",int1)

# way 2
int1 = 10
print("Initial Value",int1)
int1 += 5 
print("Final Value",int1)


"""Subtraction -=
It subtracts right operand from the left operand and assign the result to left operand
c -= a is equivalent to c = c - a """

# way 1
int1 = 10
print("Initial Value",int1)
int1 = int1 - 5 
print("Final Value",int1)

# way 2
int1 = 10
print("Initial Value",int1)
int1 -= 5 
print("Final Value",int1)


"""Multiplication *=
It multiplies right operand with the left operand and assign the result to left operand
c *= a is equivalent to c = c * a """

# way 1
int1 = 10
print("Initial Value",int1)
int1 = int1 * 5 
print("Final Value",int1)

# way 2
int1 = 10
print("Initial Value",int1)
int1 *= 5 
print("Final Value",int1)


"""Division /=
It divides left operand with the right operand and assign the result to left operand
c /= a is equivalent to c = c / a """

# way 1
int1 = 10
print("Initial Value",int1)
int1 = int1 / 5 
print("Final Value",int1)

# way 2
int1 = 10
print("Initial Value",int1)
int1 /= 5 
print("Final Value",int1)


"""Modulus %=
It takes modulus using two operands and assign the result to left operand
c %= a is equivalent to c = c % a """

# way 1
int1 = 13
print("Initial Value",int1)
int1 = int1 % 5 
print("Final Value",int1)

# way 2
int1 = 13
print("Initial Value",int1)
int1 %= 5 
print("Final Value",int1)


"""Exponentiation **=
Performs exponential (power) calculation on operators and assign value to the left operand
c **= a is equivalent to c = c ** a """

# way 1
int1 = 10
print("Initial Value",int1)
int1 = int1 ** 2 
print("Final Value",int1)

# way 2
int1 = 2
print("Initial Value",int1)
int1 **= 5 
print("Final Value",int1)


"""Floor division //=
It performs floor division on operators and assign value to the left operand
c //= a is equivalent to c = c // a """

# way 1
int1 = 11
print("Initial Value",int1)
int1 = int1 // 2 
print("Final Value",int1)

# way 2
int1 = 11
print("Initial Value",int1)
int1 //= 5 
print("Final Value",int1)




"""
> Python Comparison Operators
Comparison operators are used to compare two values
1. Equal equal ==
2. Not equal !=
3. Greater than >
4. Less than <
5. Greater than or equal to >=
6. Less than or equal to <=
"""


"""Equal equal ==
Equal to - True if both operands are equal"""

# example 1
print(4==6)

# example 2
var1 = 10
var2 = 20
var3 = 10
print(var1==var2)
print(var1==var3)


"""Not equal !=
Not equal to - True if operands are not equal"""

# example 1
print(4!=6)

# example 2
var1 = 10
var2 = 20
var3 = 10
print(var1!=var2)
print(var1!=var3)


"""Greater than >
Greater than - True if left operand is greater than the right"""

# example 1
print(4>6)

# example 2
print(6>6)

# example 3
var1 = 10
var2 = 20
var3 = 30
print(var1>var2)
print(var1>var3)


"""Less than <
Less than - True if left operand is less than the right"""

# example 1
print(4<6)

# example 2
print(6<6)

# example 3
var1 = 10
var2 = 20
var3 = 30
print(var1<var2)
print(var1<var3)


"""Greater than or equal to >=
Greater than or equal to - True if left operand is greater than or equal to the right"""

# example 1
print(4>=6)

# example 2
print(6>=6)

# example 3
var1 = 10
var2 = 20
var3 = 10
print(var1>=var2)
print(var1>=var3)


"""Less than or equal to <=
Less than or equal to - True if left operand is less than or equal to the right"""

# example 1
print(4<=6)

# example 2
print(6<=6)

# example 3
var1 = 10
var2 = 20
var3 = 30
print(var1<=var2)
print(var1<=var3)




"""
> Logical operators
"""

""" AND operator
If both the operands are true then condition becomes true."""

""" OR Operator
If any of the two operands are non-zero then condition becomes true."""

""" NOT Operator
Used to reverse the logical state of its operand."""




"""
> Identity operators
"""

""" is operator
Evaluates to true if the variables on either side of the operator point to the 
same object and false otherwise."""

""" not is operator
Evaluates to false if the variables on either side of the operator point 
to the same object and true otherwise."""




"""
> Membership operators
Python’s membership operators test for membership in a sequence, 
such as strings, lists, or tuples. 
"""

""" in
Evaluates to true if it finds a variable in the specified sequence and false otherwise."""

""" not in
Evaluates to true if it does not finds a variable in the specified sequence and false otherwise."""




"""
> Bitwise operators
"""



