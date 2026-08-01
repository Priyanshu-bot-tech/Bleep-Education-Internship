def merge(list1, list2):
    result = []

    for i in list1 + list2:
        if i not in result:
            result.append(i)

    return result

list1 = list(map(int, input("Enter first list: ").split()))
list2 = list(map(int, input("Enter second list: ").split()))

print(merge(list1, list2))