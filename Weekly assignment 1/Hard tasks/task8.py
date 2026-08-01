numbers = []

while True:
    value = input("Enter number (or stop): ")

    if value.lower() == "stop":
        break

    try:
        numbers.append(float(value))
    except ValueError:
        print("Invalid Input")

numbers.sort()

if len(numbers) > 0:
    print("Minimum =", min(numbers))
    print("Maximum =", max(numbers))
    print("Average =", sum(numbers) / len(numbers))

    if len(numbers) % 2 == 0:
        median = (numbers[len(numbers)//2 - 1] + numbers[len(numbers)//2]) / 2
    else:
        median = numbers[len(numbers)//2]

    print("Median =", median)
else:
    print("No numbers entered")