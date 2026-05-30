
import csv


class Account:

    def __init__(self, username, password, balance):
        self.username = username
        self.password = password
        self.balance = int(balance)

    def show_balance(self):
        print("Available Balance:", self.balance)

    def withdraw_amount(self):
        try:
            amount = int(input("Enter withdrawal amount: "))

            if amount <= self.balance:
                self.balance -= amount
                print("Withdrawal Successful")
                print("Current Balance:", self.balance)
            else:
                print("Insufficient Balance")

        except ValueError:
            print("Please enter a valid amount")

    def deposit_amount(self):
        try:
            amount = int(input("Enter deposit amount: "))

            self.balance += amount

            print("Amount Deposited Successfully")
            print("Current Balance:", self.balance)

        except ValueError:
            print("Please enter a valid amount")


class BankSystem:

    def __init__(self):
        self.customers = []
        self.load_data()

    def load_data(self):

        try:
            with open("customers.csv", "r") as file:

                reader = csv.DictReader(file)

                for row in reader:
                    account = Account(
                        row["username"],
                        row["userPassword"],
                        row["balance"]
                    )

                    self.customers.append(account)

        except FileNotFoundError:
            print("Customer file not found")

    def save_data(self):

        with open("customers.csv", "w", newline="") as file:

            fields = ["username", "userPassword", "balance"]

            writer = csv.DictWriter(file, fieldnames=fields)

            writer.writeheader()

            for customer in self.customers:

                writer.writerow({
                    "username": customer.username,
                    "userPassword": customer.password,
                    "balance": customer.balance
                })

    def sign_in(self):

        username = input("Enter Username: ")
        password = input("Enter Password: ")

        for customer in self.customers:

            if customer.username == username and customer.password == password:

                print(f"\nWelcome {username}")

                while True:

                    print("""
1. Balance Enquiry
2. Withdraw Amount
3. Deposit Amount
4. Logout
""")

                    try:
                        option = int(input("Enter Choice: "))

                        if option == 1:
                            customer.show_balance()

                        elif option == 2:
                            customer.withdraw_amount()
                            self.save_data()

                        elif option == 3:
                            customer.deposit_amount()
                            self.save_data()

                        elif option == 4:
                            print("Logged Out Successfully")
                            break

                        else:
                            print("Invalid Choice")

                    except ValueError:
                        print("Enter numbers only")

                return

        print("Invalid Username or Password")

    def sign_up(self):

        username = input("Create Username: ")
        password = input("Create Password: ")

        for customer in self.customers:

            if customer.username == username:
                print("Username already exists")
                return

        try:
            balance = int(input("Enter Initial Balance: "))

            new_customer = Account(
                username,
                password,
                balance
            )

            self.customers.append(new_customer)

            self.save_data()

            print("Account Created Successfully")

        except ValueError:
            print("Balance must be numeric")


bank = BankSystem()

while True:

    print("""
======== BANK MENU ========

1. Sign In
2. Sign Up
3. Exit

===========================
""")

    try:
        choice = int(input("Enter Choice: "))

        if choice == 1:
            bank.sign_in()

        elif choice == 2:
            bank.sign_up()

        elif choice == 3:
            print("Thank You")
            break

        else:
            print("Invalid Choice")

    except ValueError:
        print("Please enter a valid number")