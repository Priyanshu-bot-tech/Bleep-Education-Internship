def second_largest(lst):
    lst = sorted(set(lst))
    return lst[-2]

numbers = list(map(int, input("Enter numbers: ").split()))

print(second_largest(numbers))