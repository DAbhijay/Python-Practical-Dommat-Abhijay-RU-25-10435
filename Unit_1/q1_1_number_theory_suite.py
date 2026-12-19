# Name        : Dommat Abhijay
# Roll Number : RU-25-10435
# Section     : 3-J
# Unit        : 1 - Python Fundamentals, Strings & Tuples
# Question    : 1.1 - Menu-Driven Number Theory & Pattern Suite

"""Menu-driven console program: prime factors, Armstrong/Palindrome,
GCD/LCM and a numeric pyramid. Uses while, for, if-elif-else, explicit type
casting with validation, continue, pass and break."""


def read_int(prompt, minimum=None):
    """Keep asking until the user enters a valid whole number (type casting + validation)."""
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)          # explicit type casting str -> int
        except ValueError:
            print("  Invalid input! Please enter a whole number.")
            continue
        if minimum is not None and value < minimum:
            print(f"  Number must be at least {minimum}.")
            continue
        return value


def prime_factors_and_check():
    n = read_int("Enter an integer (>= 2): ", 2)
    factors = []
    temp = n
    divisor = 2
    while temp > 1:
        while temp % divisor == 0:
            factors.append(divisor)
            temp //= divisor
        divisor += 1
    print(f"  Prime factors of {n}: {factors}")
    if len(factors) == 1:
        print(f"  {n} is a PRIME number.")
    else:
        print(f"  {n} is NOT a prime number (composite).")


def armstrong_and_palindrome():
    n = read_int("Enter a non-negative integer: ", 0)
    digits = str(n)
    power = len(digits)
    total = 0
    for d in digits:
        total += int(d) ** power
    if total == n:
        print(f"  {n} is an ARMSTRONG number ({' + '.join(d + '^' + str(power) for d in digits)} = {total}).")
    else:
        print(f"  {n} is NOT an Armstrong number (digit-power sum = {total}).")

    reverse = 0
    temp = n
    while temp > 0:
        reverse = reverse * 10 + temp % 10
        temp //= 10
    if reverse == n:
        print(f"  {n} is a PALINDROME.")
    else:
        print(f"  {n} is NOT a palindrome (reverse = {reverse}).")


def gcd_lcm():
    a = read_int("Enter first positive integer : ", 1)
    b = read_int("Enter second positive integer: ", 1)
    x, y = a, b
    while y != 0:                      # Euclid's algorithm using % operator
        x, y = y, x % y
    gcd = x
    lcm = (a * b) // gcd               # floor-division operator
    print(f"  GCD({a}, {b}) = {gcd}")
    print(f"  LCM({a}, {b}) = {lcm}")


def pyramid():
    rows = read_int("Enter number of rows (1-9): ", 1)
    if rows > 9:
        print("  Please use at most 9 rows so digits stay single character.")
        return
    for i in range(1, rows + 1):
        line = " " * (rows - i)
        for j in range(1, i + 1):
            line += str(j)
        for j in range(i - 1, 0, -1):
            line += str(j)
        print("  " + line)


def main():
    print("=" * 46)
    print("   NUMBER THEORY & PATTERN SUITE")
    print("=" * 46)
    while True:
        print("\n1. Prime factors & prime check")
        print("2. Armstrong & Palindrome check")
        print("3. GCD & LCM")
        print("4. Numeric pyramid pattern")
        print("5. (Reserved for future option)")
        print("0. Exit")
        choice = input("Enter your choice: ").strip()

        if not choice.isdigit() or int(choice) > 5:
            print("  Invalid choice! Try again.")
            continue                     # re-prompt on invalid choice

        choice = int(choice)             # explicit type casting
        if choice == 1:
            prime_factors_and_check()
        elif choice == 2:
            armstrong_and_palindrome()
        elif choice == 3:
            gcd_lcm()
        elif choice == 4:
            pyramid()
        elif choice == 5:
            pass                         # placeholder for a future feature
            print("  This option is not available yet.")
        else:
            print("Goodbye!")
            break                        # exit the menu loop


if __name__ == "__main__":
    main()
