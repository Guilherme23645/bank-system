
class BankAccount:
    def __init__(self, account_number, withdraw_limit=500, daily_limit=3):
        self.account_number = account_number
        self.balance = 0.0
        self.statement = []
        self.withdraw_limit = withdraw_limit
        self.daily_limit = daily_limit

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be positive.")
            return
        self.balance += amount
        self.statement.append(f"Deposit: +${amount:.2f}")
        print(f"Deposited ${amount:.2f}. New balance: ${self.balance:.2f}")

    def withdraw(self, amount):
        withdrawals_today = sum(1 for entry in self.statement if entry.startswith("Withdrawal"))
        if amount > self.balance:
            print("Insufficient funds.")
        elif amount > self.withdraw_limit:
            print("Withdrawal amount exceeds the per-transaction limit.")
        elif withdrawals_today >= self.daily_limit:
            print("Daily withdrawal limit reached.")
        else:
            self.balance -= amount
            self.statement.append(f"Withdrawal: -${amount:.2f}")
            print(f"Withdrew ${amount:.2f}. New balance: ${self.balance:.2f}")

    def view_statement(self):
        print("\n--- Statement ---")
        if not self.statement:
            print("No transactions made.")
        else:
            for entry in self.statement:
                print(entry)
        print(f"Current balance: ${self.balance:.2f}")
        print("-----------------\n")

class User:
    def __init__(self, username, password):
        self.username = username
        self.password = password
        self.accounts = []

    def create_account(self):
        account_number = len(self.accounts) + 1
        account = BankAccount(account_number)
        self.accounts.append(account)
        print(f"Account {account_number} created for user {self.username}.")
        return account

class BankSystem:
    def __init__(self):
        self.users = {}

    def create_user(self):
        username = input("Enter a username: ")
        if username in self.users:
            print("Username already exists.")
            return None
        password = input("Enter a password: ")
        user = User(username, password)
        self.users[username] = user
        print("User created successfully.")
        return user

    def get_user(self, username):
        return self.users.get(username)