# Name        : Dommat Abhijay
# Roll Number : RU-25-10435
# Section     : 3-J
# Unit        : 2 - Python Collections, Modules & Functions
# Question    : 2.3 - Fault-Tolerant Scientific Calculator & Logger

"""Scientific calculator using the math module with full exception handling,
a custom exception, an in-memory history and an audit line printed in finally."""

import math


class NegativeSqrtError(Exception):
    """Raised when the square root of a negative number is requested."""


class NonPositiveLogError(Exception):
    """Raised when the logarithm of zero or a negative number is requested."""


history = []          # list of dicts holding every VALID calculation
error_count = 0


def calculate(op, a, b=None):
    if op == "add":
        return a + b
    if op == "sub":
        return a - b
    if op == "mul":
        return a * b
    if op == "div":
        return a / b                       # may raise ZeroDivisionError
    if op == "pow":
        return math.pow(a, b)              # may raise OverflowError / ValueError
    if op == "sqrt":
        if a < 0:
            raise NegativeSqrtError(f"Cannot take square root of negative number {a}")
        return math.sqrt(a)
    if op == "log":
        if a <= 0:
            raise NonPositiveLogError(f"Logarithm undefined for {a}")
        return math.log10(a)
    if op == "ln":
        if a <= 0:
            raise NonPositiveLogError(f"Natural log undefined for {a}")
        return math.log(a)
    if op == "sin":
        return math.sin(math.radians(a))
    if op == "cos":
        return math.cos(math.radians(a))
    if op == "tan":
        if a % 180 == 90:
            raise ValueError("tan is undefined at this angle")
        return math.tan(math.radians(a))
    if op == "exp":
        return math.exp(a)                 # may raise OverflowError
    raise ValueError(f"Unknown operation '{op}'")


BINARY_OPS = {"add", "sub", "mul", "div", "pow"}
UNARY_OPS = {"sqrt", "log", "ln", "sin", "cos", "tan", "exp"}

MENU = """
Operations:
  add  sub  mul  div  pow        (two numbers)
  sqrt log  ln   exp             (one number)
  sin  cos  tan                  (angle in degrees)
  history   - show past calculations
  quit      - exit
"""


def main():
    global error_count
    print("=== FAULT-TOLERANT SCIENTIFIC CALCULATOR ===")
    print(MENU)
    while True:
        op = input("\nOperation: ").strip().lower()
        if op == "quit":
            break
        if op == "history":
            if not history:
                print("  No calculations yet.")
            for n, h in enumerate(history, 1):
                print(f"  {n}. {h['expr']} = {h['result']}")
            continue

        try:
            if op in BINARY_OPS:
                a = float(input("First number : "))
                b = float(input("Second number: "))
                result = calculate(op, a, b)
                expr = f"{op}({a}, {b})"
            elif op in UNARY_OPS:
                a = float(input("Number: "))
                result = calculate(op, a)
                expr = f"{op}({a})"
            else:
                raise ValueError(f"'{op}' is not a valid operation")
        except ValueError as e:
            error_count += 1
            print(f"  ValueError: {e}")
        except ZeroDivisionError:
            error_count += 1
            print("  ZeroDivisionError: cannot divide by zero")
        except OverflowError:
            error_count += 1
            print("  OverflowError: result is too large to represent")
        except (NegativeSqrtError, NonPositiveLogError) as e:
            error_count += 1
            print(f"  {type(e).__name__}: {e}")
        else:
            history.append({"expr": expr, "result": result})
            print(f"  Result: {result}")
        finally:
            print(f"  [AUDIT] valid calculations: {len(history)} | errors: {error_count}")

    print("\nFinal history:")
    for n, h in enumerate(history, 1):
        print(f"  {n}. {h['expr']} = {h['result']}")
    print("Goodbye!")


if __name__ == "__main__":
    main()
