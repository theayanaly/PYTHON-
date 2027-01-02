# Lambda Functions

add = lambda a, b: a + b
subtract = lambda a, b: a - b
multiply = lambda a, b: a * b
divide = lambda a, b: a / b

print("===== MY CALCULATOR =====")

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

print("Addition:", add(num1, num2))
print("Subtraction:", subtract(num1, num2))
print("Multiplication:", multiply(num1, num2))

if num2 != 0:
    print("Division:", divide(num1, num2))
else:
    print("Cannot divide by zero!")