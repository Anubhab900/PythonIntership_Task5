def add(a,b):
    return a + b

def subtract(a,b):
    return a - b

def multiply(a,b):
    return a * b

def divide(a,b=1):
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b

def calculate(operation, a, b):
    try:
      if operation == 'add':
         return add(a, b)
      elif operation == 'subtract':
         return subtract(a, b)
      elif operation == 'multiply':
         return multiply(a, b)
      elif operation == 'divide':
        return divide(a, b)
      else:
        raise ValueError("Invalid operation. Supported operations: add, subtract, multiply, divide.")
    except Exception as e:
      return str(e)  
    
### Usage:

input_operation = input("Enter operation (add, subtract, multiply, divide): ").strip().lower()
input_a = float(input("Enter first number: "))
input_b = float(input("Enter second number:"))
print(f'{calculate(input_operation, input_a, input_b):.2f}')      

