
def is_prime(number):
    if number < 2:
        return False

    for i in range(2, int(number ** 0.5) + 1):
        if number % i == 0:
            return False

    return True


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def binary_search(numbers, target):
    left = 0
    right = len(numbers) - 1

    while left <= right:
        middle = (left + right) // 2

        if numbers[middle] == target:
            return middle
        elif numbers[middle] < target:
            left = middle + 1
        else:
            right = middle - 1

    return -1


def main():
    print("=== Computer Science Toolkit ===")
    print("1. Check prime number")
    print("2. Calculate GCD")
    print("3. Binary search")

    choice = input("Choose an option: ")

    if choice == "1":
        n = int(input("Enter a number: "))
        print("Prime:", is_prime(n))

    elif choice == "2":
        a = int(input("First number: "))
        b = int(input("Second number: "))
        print("GCD:", gcd(a, b))

    elif choice == "3":
        numbers = sorted(map(int, input("Enter numbers separated by spaces: ").split()))
        target = int(input("Number to find: "))
        print("Position:", binary_search(numbers, target))

    else:
        print("Invalid choice")


if __name__ == "__main__":
    main()
