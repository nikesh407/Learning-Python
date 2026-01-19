# Operators in python
# Q1) what is Operators in python ?
# answer: Operators is nothing but special symbols that performs certain task 
# or
# operators in python are special symbols or keywords used to perform operations on operands.(variables and values)
# operators = these are special symbols  and keywords ex: +, -, *, /, %, //, ** etc
# operands = it is the value on which the operator is appleied ex: a, b, 5, 10 etc

# Q2) types of operators in python ?
# answer: there are 7 types of operators in python
# 1) Arithmetic operators
#2)assigment operators 
#3) comparsion operators 
#4) logical operators 
#5) bitwise operators 
#6) membership operators 
#7) identity operators 

# Q3) explain each type of operators with example ?
# 1) Arithmetic operators: these operators are used to perform mathematical operations like addition, subtraction, multiplication etc
a = 10
b = 2
print("Addition:", a+b)
print("subtration:", a-b)
print("multiplication:", a*b)
print("division:", a/b)
print("modulus:" , a%b)
print("floordivision:", a//b)
print("exponentiation:", a**b)

# 2) Assignment operators: these operators are used to assign values to variables
c = 5 # assignment operator =
c -= 3 # subtraction assignment operator
c *= 2 # multiplication assignment operator
c /= 4 # division assignment operator
c %= 3 # modulus assignment operator
c //= 2 # floor division assignment operator
c **= 2 # exponentiation assignment operator
print("Value of c after various assignment operations:", c)
# 3) Comparison operators: these operators are used to compare two values and return a boolean result (True or False)
a = 10
b = 2
print("Equal to:", a==b)
print("Not Equal to:", a!=b)
print("Greater than:" , a>b)
print("less than :", a<b)
print("Greater than equal to:", a>=b)
print("Less than equal to:", a<=b)
# 4) Logical operators: these operators are used to combine multiple boolean expressions
# rule- and operator:
# True + True = True 
# True + False = False
# False + False = False 
# False + True = False

x = 10
y = 20   
print("Logical AND:", x>y and x<y)
print("Logical AND:",x==10 and y ==20)
print("Logical AND:",x>10 and y<20)      #and operators 

# rule- or operator:
# True + True = True    
# True + False = True
# False + False = False
# False + True = True

a= 10
b = 20 
print( a==b or a<b)

# rule- not operator:
#True = false  reverset answer deta hai true ka flse false ka true 
a=10
b =20
print( not(a==b and a==b))

# identity operators: these operators are used to compare the memory locations of two objects
a = [10,20,30]
b = a
c = [10,20,30]
print("is operator:", a is b)
print("is operator:", a is c)
print("is not operator:", a is not c)

# membership operators: these operators are used to test whether a value is present in a sequence (like list, tuple, string etc)
a = [10,20,30,40,50]
print("in operator:", 20 in a)
print("not in operator:", 50 not in a)
print("not in operator:", 60 not in a)

# bitwise operators: these operators are used to perform bit-level operations on binary numbers
a = 10  # binary: 1010
b = 4   # binary: 0100
print("Bitwise AND:", a & b)  # binary: 0000
print("Bitwise OR:", a | b)   # binary: 1110
print("Bitwise XOR:", a ^ b)  # binary: 1110
print("Bitwise NOT:", ~a)     # binary: 0101 (two's complement)
print("Left Shift:", a << 2)  # binary: 101000          
print("Right Shift:", a >> 2) # binary: 0010    

# Q4) precedence of operators in python ?
# answer: Precedence of operators in python determines the order in which operators are evaluated in an expression.
# if multiple operators are present in an expression, the operator with higher precedence is evaluated first.
# perntheses () have the highest precedence, followed by exponentiation **, multiplication *, division /, modulus %, addition +, and subtraction -.
# operators with the same precedence are evaluated from left to right.

    