print("Welcome to Joud's Python Projects!") 

num1 = float(input("Enter first number: "))
op =input("Enter operation (+ - * /): ")
num2 = float(input("Enter second number: "))

if op == "+":
    result = num1 + num2 
elif op == "-":
    result = num1 - num2
elif op == "*":
    result = num1 * num2 
elif op == "/":
    if num2 == 0:
        result = "Cannot divide by zero"
    else:
        result = num1 / num2
else:
    result = "Invalid operation"
print("The result is:", result)
  
