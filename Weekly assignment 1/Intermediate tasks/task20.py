while True:
    print("1.Add")
    print("2.Subtract")
    print("3.Multiply")
    print("4.Divide")
    print("5.Exit")

    choice = input("Enter choice: ")

    if choice == "5":
        break

    try:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        if choice == "1":
            print("Answer =", a + b)

        elif choice == "2":
            print("Answer =", a - b)

        elif choice == "3":
            print("Answer =", a * b)

        elif choice == "4":
            print("Answer =", a / b)

        else:
            print("Invalid Choice")

    except ZeroDivisionError:
        print("Division by Zero is not Allowed")

    except ValueError:
        print("Invalid Input")