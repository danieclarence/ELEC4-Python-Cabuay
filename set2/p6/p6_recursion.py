# Name: Danica A. Cabuay
# Section: IV-BSIT B
# Activity: P6
# Date: December 4, 2026

# Base case: n is 1 or less, so return 1
# Recursive call: n * factorial(n - 1)
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)


# Base case: the 1st term is 0 and the 2nd term is 1
# Recursive call: fibonacci(n - 1) + fibonacci(n - 2)
def fibonacci(n):
    if n == 1:
        return 0
    if n == 2:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)


# Base case: n is 0 or less, so the sum is 0
# Recursive call: n + sum_numbers(n - 1)
def sum_numbers(n):
    if n <= 0:
        return 0
    return n + sum_numbers(n - 1)


# Base case: the list is empty (False) or the first item matches (True)
# Recursive call: search(items[1:], target) checks the rest of the list
def search(items, target):
    if not items:
        return False
    if items[0] == target:
        return True
    return search(items[1:], target)


# Keep asking until the user enters a whole number in the allowed range
def get_number(prompt, minimum, maximum):
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("Please enter a whole number.")
            continue
        if minimum <= value <= maximum:
            return value
        print(f"Enter a number from {minimum} to {maximum}.")


def main():
    while True:
        print("\n=== Recursion Toolkit by Danica A. Cabuay ===")
        print("1. Factorial  2. Fibonacci  3. Sum 1 to n  4. Search a list  5. Exit")
        choice = input("Choose: ").strip()

        if choice == "1":
            n = get_number("Enter n (0 to 500): ", 0, 500)
            print(f"{n}! = {factorial(n)}")
        elif choice == "2":
            n = get_number("How many terms (1 to 30)? ", 1, 30)
            terms = [fibonacci(i) for i in range(1, n + 1)]
            print("Sequence:", ", ".join(str(t) for t in terms))
            print(f"Term number {n} is {fibonacci(n)}")
        elif choice == "3":
            n = get_number("Enter n (1 to 500): ", 1, 500)
            print(f"Sum of 1 to {n} = {sum_numbers(n)}")
        elif choice == "4":
            items = [x.strip().casefold() for x in input("Enter items separated by commas: ").split(",") if x.strip()]
            target = input("Value to find: ").strip().casefold()
            print(f"Found: {search(items, target)}")
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1 to 5.")


if __name__ == "__main__":
    main()
