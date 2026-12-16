try:
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    op = input("Enter operation: (+, -, *, /)").strip()
    if op == "+":
        print(f"result: {a + b}")
    elif op == "-":
        print(f"result: {a - b}")
    elif op == "*":
        print(f"result: {a * b}")
    elif op == "/":
        print(f"result: {a / b}")
    else:
        print("Incorrect operation")
except ZeroDivisionError:
    print("Can't divide by zero")
except ValueError:
    print("Enter numbers only")

