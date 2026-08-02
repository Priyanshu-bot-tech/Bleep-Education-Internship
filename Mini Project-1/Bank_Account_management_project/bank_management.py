class Account:

    def __init__(self, acc_no, name):
        self._acc_no = acc_no
        self._name = name


class BankAccount(Account):

    def __init__(self, acc_no, name, balance=0):
        super().__init__(acc_no, name)
        self.__balance = balance
        self.__history = []

    def get_balance(self):
        return self.__balance

    def set_balance(self, balance):
        self.__balance = balance

    def get_history(self):
        return self.__history

    def deposit(self, amount):
        self.__balance += amount
        self.__history.append(f"Deposited ₹{amount}")

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            self.__history.append(f"Withdrawn ₹{amount}")
        else:
            print("Insufficient Balance")

    def display(self):
        print(f"\nAccount No : {self._acc_no}")
        print(f"Name       : {self._name}")
        print(f"Balance    : ₹{self.__balance}")


class BankManager:

    def __init__(self):
        self.accounts = []
        self.load_data()

    def create_account(self):

        try:
            acc_no = input("Enter Account Number : ")
            name = input("Enter Name : ")
            balance = int(input("Enter Initial Balance : "))

            account = BankAccount(acc_no, name, balance)
            self.accounts.append(account)

            print("Account Created Successfully.")

        except ValueError:
            print("Invalid Input")

    def display_accounts(self):

        if not self.accounts:
            print("No Accounts Found.")
            return

        for account in self.accounts:
            account.display()

    def search_account(self, acc_no):

        for account in self.accounts:
            if account._acc_no == acc_no:
                return account

        return None
    
    def deposit_money(self):

        acc_no = input("Enter Account Number : ")

        account = self.search_account(acc_no)

        if account:

            try:
                amount = int(input("Enter Amount : "))
                account.deposit(amount)
                print("Amount Deposited Successfully.")

            except ValueError:
                print("Invalid Amount")

        else:
            print("Account Not Found")

    def withdraw_money(self):

        acc_no = input("Enter Account Number : ")

        account = self.search_account(acc_no)

        if account:

            try:
                amount = int(input("Enter Amount : "))
                account.withdraw(amount)

            except ValueError:
                print("Invalid Amount")

        else:
            print("Account Not Found")

    def check_balance(self):

        acc_no = input("Enter Account Number : ")

        account = self.search_account(acc_no)

        if account:
            print(f"Current Balance : ₹{account.get_balance()}")
        else:
            print("Account Not Found")

    def transaction_history(self):

        acc_no = input("Enter Account Number : ")

        account = self.search_account(acc_no)

        if account:

            history = account.get_history()

            if not history:
                print("No Transactions")
            else:
                for transaction in history:
                    print(transaction)

        else:
            print("Account Not Found")

    def save_data(self):

        try:

            file = open("accounts.txt", "w")

            for account in self.accounts:

                file.write(
                    f"{account._acc_no},{account._name},{account.get_balance()}\n"
                )

            file.close()

            print("Data Saved Successfully.")

        except:
            print("Error Saving File")

    def load_data(self):

        try:

            file = open("accounts.txt", "r")

            for line in file:

                line = line.replace("\n", "")
                data = line.split(",")

                account = BankAccount(
                    data[0],
                    data[1],
                    int(data[2])
                )

                self.accounts.append(account)

            file.close()

        except FileNotFoundError:
            pass


manager = BankManager()

while True:

    print("\n===== Bank Account Management System =====")
    print("1. Create Account")
    print("2. Display Accounts")
    print("3. Deposit Money")
    print("4. Withdraw Money")
    print("5. Check Balance")
    print("6. Transaction History")
    print("7. Save Data")
    print("8. Exit")

    choice = input("Enter Your Choice : ")

    if choice == "1":
        manager.create_account()

    elif choice == "2":
        manager.display_accounts()

    elif choice == "3":
        manager.deposit_money()

    elif choice == "4":
        manager.withdraw_money()

    elif choice == "5":
        manager.check_balance()

    elif choice == "6":
        manager.transaction_history()

    elif choice == "7":
        manager.save_data()

    elif choice == "8":
        manager.save_data()
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")