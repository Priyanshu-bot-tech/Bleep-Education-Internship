numbers = list(map(int, input("Enter numbers: ").split()))

print("Largest =", max(numbers))
print("Smallest =", min(numbers))
print("Average =", sum(numbers) / len(numbers))