# Name: Vinnet Kumar Vaishnav
# ERP ID: RU-25-11604
# Unit: 1
# Question: 1.1

def prime_factors(n):
    factors, divisor = [], 2
    while divisor * divisor <= n:
        while n % divisor == 0:
            factors.append(divisor)
            n //= divisor
        divisor += 1
    if n > 1:
        factors.append(n)
    return factors

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

def is_armstrong(n):
    digits = str(n)
    return n == sum(int(d) ** len(digits) for d in digits)

def is_palindrome(n):
    return str(n) == str(n)[::-1]

def gcd(a, b):
    while b:
        a, b = b, a % b
    return abs(a)

def pyramid(rows):
    for i in range(1, rows + 1):
        for _ in range(rows - i):
            print(" ", end="")
        for j in range(1, i + 1):
            print(j, end=" ")
        print()

def main():
    while True:
        print("\n--- NUMBER THEORY & PATTERN MENU ---")
        print("1. Prime check and prime factors")
        print("2. Armstrong and palindrome check")
        print("3. GCD and LCM")
        print("4. Numeric pyramid")
        print("5. Future option (placeholder)")
        print("0. Exit")
        try:
            choice = int(input("Enter choice: "))
        except ValueError:
            print("Please enter a valid integer.")
            continue

        if choice == 0:
            print("Program closed.")
            break
        elif choice == 1:
            try:
                n = int(input("Enter a positive integer: "))
                if n < 1:
                    print("Number must be positive.")
                    continue
                print("Prime:", is_prime(n))
                print("Prime factors:", prime_factors(n))
            except ValueError:
                print("Invalid number.")
                continue
        elif choice == 2:
            try:
                n = int(input("Enter a non-negative integer: "))
                if n < 0:
                    print("Enter a non-negative number.")
                    continue
                print("Armstrong:", is_armstrong(n))
                print("Palindrome:", is_palindrome(n))
            except ValueError:
                print("Invalid number.")
                continue
        elif choice == 3:
            try:
                a, b = int(input("First number: ")), int(input("Second number: "))
                g = gcd(a, b)
                l = 0 if g == 0 else abs(a * b) // g
                print("GCD:", g, "LCM:", l)
            except ValueError:
                print("Invalid number.")
                continue
        elif choice == 4:
            try:
                rows = int(input("Number of rows (1-20): "))
                if not 1 <= rows <= 20:
                    print("Rows must be between 1 and 20.")
                    continue
                pyramid(rows)
            except ValueError:
                print("Invalid row count.")
                continue
        elif choice == 5:
            pass  # Placeholder for a future menu feature.
            print("This option will be implemented later.")
        else:
            print("Unknown choice. Try again.")
            continue

if __name__ == "__main__":
    main()
