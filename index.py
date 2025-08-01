# Collect input from user
num1 = float(input("10.0"))    
num2 = float(input("5.0"))    
operator = input("+") 

# Perform calculation based on the operator
if operator == '+':
    result = num1 + num2
elif operator == '-':
    result = num1 - num2
elif operator == '*':
    result = num1 * num2
elif operator == '/':
    if num2 != 0:
        result = num1 / num2
    else:
        result = "Undefined (division by zero)"
else:
    result = "Invalid operator"

# Print the output
print(f"{num1} {operator} {num2} = {result}")
