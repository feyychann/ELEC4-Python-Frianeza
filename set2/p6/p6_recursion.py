# Name: Maribel Frianeza
# Section: IV-BSIT B
# Activity: P6 - Recursion Toolkit
# Date: December 6, 2026


# This is the factorial function
# The base case which is n is 0 or 1, return 1
# The recursive call: which is the n * factorial(n - 1)
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)


# The Fibonacci sequence which is 0, 1, 1, 2, 3, 5, 8, ...
# The base case which is n is 1 return 0, n is 2 return 1
# and the recursive call: fibonacci(n - 1) + fibonacci(n - 2)
def fibonacci(n):
    if n <= 1:
        return 0
    if n == 2:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)


# The base case which is n is 0, return 0
# The recursive call: which is the n + sum_numbers(n - 1)
def sum_numbers(n):
    if n <= 0:
        return 0
    return n + sum_numbers(n - 1)


# The base case which is the list is empty return False, the first item is the target return True
# The recursive call: search(items[1:], target)
def search(items, target):
    if len(items) == 0:
        return False
    if items[0] == target:
        return True
    return search(items[1:], target)


# this is the main program
while True:
    print("\n1. Factorial")
    print("2. Fibonacci")
    print("3. Sum of 1 to n")
    print("4. Search a list")
    print("5. Exit")
    choice = input("Choose (1-5): ")

    try:
        if choice == "1":
            n = int(input("Enter n: "))
            print("Factorial =", factorial(n))

        elif choice == "2":
            n = int(input("Enter n: "))
            print("Fibonacci number", n, "=", fibonacci(n))
            print("First", n, "terms:")
            for i in range(1, n + 1):
                print(fibonacci(i), end=" ")
            print()

        elif choice == "3":
            n = int(input("Enter n: "))
            print("Sum =", sum_numbers(n))

        elif choice == "4":
            items = input("Enter numbers separated by spaces: ").split()
            target = input("Enter number to search: ")
            print(search(items, target))

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice.")

    except ValueError:
        print("Invalid input. Please type a whole number.")

