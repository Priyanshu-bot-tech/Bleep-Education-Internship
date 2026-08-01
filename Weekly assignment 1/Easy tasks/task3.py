numList = list(map(int, input("Enter 3 numbers separated by spaces:").split()))
numList.sort()
print(f"The largest number is {numList[2]} and the second largest is {numList[1]}")