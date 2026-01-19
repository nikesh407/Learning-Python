# Input functions in Python 
# Different types of input functions to take input from user
# 1. input() function
# 2. int() function
# 3. float() function
# 4. str() function
# input() function to take input from user as string

# 📌 User Input Function in Python (input())
# input() is used to take input from the user.
# It always returns the input as a string.
# The user types the value using the keyboard.
# The program waits until the user presses Enter.

# 📌 Basic Syntax
variable = input("Message to user: ")
# 📌 Example
name = input("Enter your name: ")
print(name)

# 📌 Taking Numbers as Input
# input() gives a string, not a number.
# Use int() for whole numbers.
# Use float() for decimal numbers.

age = int(input("Enter your age: "))


# 📌 Important Points

# input() must be used when you want user interaction.
# Always convert input when doing calculations.
# Without conversion, Python will treat numbers as text.

# 📌 Common Mistake
a = input("Enter number: ")
b = input("Enter number: ")
print(a + b)  # Joins text, does not add


# ✔ Correct way:

print(int(a) + int(b))



name = input("Enter your name:")
print("Hellow" +" "+ name)

age = int(input("Enter your age: "))
print("You are " + str(age)+" " + "years old.")


height = float(input("Enter your height in meters:"))
print(str(height))
print("Your height is " + str(height) + " meters.")

age = int(input("Enter your age:"))
print(f"oh you are just {age} years old!")

age = int(input("Enter your age:"))
print(f"So next year you will be {age +1} years old!")


x = int(int(input("Enter first number:")))
y = int(int(input("Enter second number:")))
print(f" the sum of {x} and {y} is {int(x)+int(y)}")