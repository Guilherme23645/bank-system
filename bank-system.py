users = {}

def withdraw(balance, amount, statement, limit, withdraw_limit):
    if amount > balance:
        print("Insufficient funds.")
    elif amount > withdraw_limit:
        print("Withdrawal amount exceeds the per-transaction limit.")
    elif statement.count("Withdrawal") >= limit:
        print("Daily withdrawal limit reached.")
    else:
        balance -= amount
        statement.append(f"Withdrawal: -${amount:.2f}")
        print(f"Withdrew ${amount:.2f}. New balance: ${balance:.2f}")
    return balance, statement

def deposit(balance, amount, statement):
    if amount <= 0:
        print("Deposit amount must be positive.")
    else:
        balance += amount
        statement.append(f"Deposit: +${amount:.2f}")
        print(f"Deposited ${amount:.2f}. New balance: ${balance:.2f}")
    return balance, statement

def view_statement(statement, balance=0):
    print("\n--- Statement ---")
    if not statement:
        print("No transactions made.")
    else:
        for entry in statement:
            print(entry)
    print(f"Current balance: ${balance:.2f}")
    print("-----------------\n")

def create_user():
    username = input("Enter a username: ")
    if username in users:
        print("Username already exists.")
        return None
    password = input("Enter a password: ")
    users[username] = {'password': password, 'balance': 0, 'statement': [], 'accounts': []}
    print("User created successfully.")
    return username

def create_account(username):
    account_number = len(users[username]['accounts']) + 1
    users[username]['accounts'].append(account_number)
    print(f"Account {account_number} created for user {username}.")