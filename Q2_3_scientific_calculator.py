# Name: Vinnet Kumar Vaishnav
# ERP ID: RU-25-11604
# Unit: 2
# Question: 2.3

import math

class NegativeSqrtError(Exception):
    """Raised when a real square root of a negative number is requested."""

history = []

def calculate(operation, a, b=None):
    if operation == "add": return a + b
    if operation == "subtract": return a - b
    if operation == "multiply": return a * b
    if operation == "divide": return a / b
    if operation == "power": return a ** b
    if operation == "sqrt":
        if a < 0: raise NegativeSqrtError("Square root of a negative number is not real.")
        return math.sqrt(a)
    if operation == "log":
        if a <= 0: raise ValueError("Logarithm input must be positive.")
        return math.log(a)
    if operation == "sin": return math.sin(math.radians(a))
    if operation == "cos": return math.cos(math.radians(a))
    if operation == "tan": return math.tan(math.radians(a))
    raise ValueError("Unknown operation.")

def main():
    menu = "add, subtract, multiply, divide, power, sqrt, log, sin, cos, tan"
    while True:
        print("\nOperations:", menu, "| history | quit")
        op = input("Operation: ").strip().lower()
        if op == "quit": break
        if op == "history":
            for item in history: print(item)
            continue
        status = "FAILED"
        try:
            a = float(input("Enter first value: "))
            b = None
            if op in {"add", "subtract", "multiply", "divide", "power"}:
                b = float(input("Enter second value: "))
            result = calculate(op, a, b)
        except NegativeSqrtError as error:
            print("Custom error:", error)
        except ZeroDivisionError:
            print("Error: division by zero.")
        except OverflowError:
            print("Error: result is too large.")
        except ValueError as error:
            print("Input/calculation error:", error)
        else:
            status = "SUCCESS"
            print("Result:", result)
            history.append(f"{op}({a}{', ' + str(b) if b is not None else ''}) = {result}")
        finally:
            print("Audit status:", status)

if __name__ == "__main__":
    main()
