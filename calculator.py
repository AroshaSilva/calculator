def add(num1, num2):
    """Add two numbers and return the result."""
    return num1 + num2
def sub(num1, num2):
    """Subtract two numbers and return the result."""
    return num1 - num2
def mul(num1, num2):
    """Multiply two numbers and return the result."""
    return num1 * num2
def divide(num1, num2):
    """Divide two numbers and return the result."""
    if num2 == 0:
        raise ValueError("Cannot divide by zero.")
    return num1 / num2

num1 = float(input("Enter the first number: "))
symbol = str(input("Enter the operation (+ or -): "))
num2 = float(input("Enter the second number: "))

if symbol == "+":
    result = add(num1, num2)
elif symbol == "-":
    result = sub(num1, num2)
else:
    print("Invalid operation. Please enter + or -.")
    result = None

if result is not None:
    print(f"The result is: {result}")