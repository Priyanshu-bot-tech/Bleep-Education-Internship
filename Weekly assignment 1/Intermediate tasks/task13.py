numbers = list(map(int, input("Enter numbers: ").split()))

for i in set(numbers):
    print(i, ":", numbers.count(i))