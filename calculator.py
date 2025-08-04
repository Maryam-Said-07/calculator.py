def calculator(a, b, operation):
    """
    Perform basic arithmetic operations on two numbers.

    Parameters:
    a (float): The first number.
    b (float): The second number.
    operation (str): The operation to perform ('add', 'subtract', 'multiply', 'divide').

    Returns:
    float: The result of the operation.
    """
    if operation == 'add':
        return a + b
    elif operation == 'subtract':
        return a - b
    elif operation == 'multiply':
        return a * b
    elif operation == 'divide':
        if b == 0:
            raise ValueError("Cannot divide by zero.")
        return a / b
    else:
        raise ValueError("Invalid operation. Choose from 'add', 'subtract', 'multiply', or 'divide'.")
# ...existing code...
# addition
result = calculator(5, 3, 'add')
print("The sum is:", result)
# Subtraction
result = calculator(5, 3, 'subtract')
print("The difference is:", result)
# Multiplication
result = calculator(5, 3, 'multiply')   
print("The product is:", result)
# Division  
result = calculator(5, 3, 'divide')
print("The quotient is:", result)


    