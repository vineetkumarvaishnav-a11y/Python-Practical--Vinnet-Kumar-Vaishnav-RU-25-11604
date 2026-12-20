# Name: Vinnet Kumar Vaishnav
# ERP ID: RU-25-11604
# Unit: 2
# Question: 2.2

operations = 0

def fibonacci(n):
    global operations
    operations += 1
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def factorial(n):
    global operations
    operations += 1
    if n <= 1:
        return 1
    return n * factorial(n - 1)

def recursive_sum(values):
    global operations
    operations += 1
    if not values:
        return 0
    return values[0] + recursive_sum(values[1:])

def binary_search(values, target, low=0, high=None):
    global operations
    operations += 1
    if high is None:
        high = len(values) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if values[mid] == target:
        return mid
    if target < values[mid]:
        return binary_search(values, target, low, mid - 1)
    return binary_search(values, target, mid + 1, high)

def greet(name="Student", message="Welcome"):
    return f"{message}, {name}!"

def pipeline(numbers):
    non_negative = list(filter(lambda x: x >= 0, numbers))
    evens = list(filter(lambda x: x % 2 == 0, non_negative))
    discounted = list(map(lambda x: round(x * 0.90, 2), evens))
    squared = list(map(lambda x: x ** 2, evens))
    return non_negative, evens, discounted, squared

def main():
    global operations
    while True:
        print("\n1 Fibonacci  2 Factorial  3 Recursive list sum  4 Binary search")
        print("5 Arguments/scope  6 Data pipeline  0 Exit")
        choice = input("Choice: ").strip()
        try:
            if choice == "0":
                break
            elif choice == "1":
                n = int(input("n (0-20): "))
                if not 0 <= n <= 20: raise ValueError
                print("Fibonacci:", [fibonacci(i) for i in range(n)])
            elif choice == "2":
                n = int(input("n (0-12): "))
                if not 0 <= n <= 12: raise ValueError
                print("Factorial:", factorial(n))
            elif choice == "3":
                values = list(map(int, input("Enter integers separated by spaces: ").split()))
                print("Recursive sum:", recursive_sum(values))
            elif choice == "4":
                values = sorted(map(int, input("Enter integers separated by spaces: ").split()))
                target = int(input("Target: "))
                print("Sorted list:", values, "| Index:", binary_search(values, target))
            elif choice == "5":
                print(greet())
                print(greet(name="Vinnet", message="Hello"))
                local_example = "This variable is local to main()."
                print(local_example, "| Global operation count:", operations)
            elif choice == "6":
                values = list(map(float, input("Enter numbers separated by spaces: ").split()))
                clean, evens, discounted, squared = pipeline(values)
                print("Non-negative:", clean, "\nEven values:", evens)
                print("10% discounted:", discounted, "\nSquared:", squared)
            else:
                print("Invalid choice.")
        except (ValueError, RecursionError):
            print("Invalid input or value outside the supported range.")
        print("Operations executed so far:", operations)

if __name__ == "__main__":
    main()
