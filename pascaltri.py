import math

n = int(input("Enter the number of rows: "))

for i in range(n):
    print(" " * (n - i), end="")

    for j in range(i + 1):
        value = math.factorial(i) // (math.factorial(j) * math.factorial(i - j))
        print(value, end=" ")

    print()
    