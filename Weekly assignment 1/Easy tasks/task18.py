numbers = list(map(int, input("Enter numbers: ").split()))

numbers = sorted(set(numbers))

print("Second Smallest =", numbers[1])
print("Second Largest =", numbers[-2])