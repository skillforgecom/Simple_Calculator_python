num1 = float(input("Enter 1st number: "))
operand = input("Enter operator: ")
num2 = float(input("Enter 2nd number: "))
result = 0


if operand == "+" :
    result = num1 + num2
elif operand == "-":
    result = num1 - num2
elif operand == "x" or operand == "*":
    result = num1 * num2
elif operand == "/":
    result = num1/num2
elif operand == "^":
    result = num1 ** num2
else:
    print("Invalid operation")

print(f"Result: {result}")
