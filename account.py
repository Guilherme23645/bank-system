withdraws = 0
balance = 0

def withdraw(amount):
    global withdraws
    global balance

    if amount > balance:
        return "\nNot enough balance\n"
    elif amount > 500:
        return "\nAmount over withdraw limit\n"
    elif withdraws == 3:
        return "\nYou've had enough withdraws for the day\n"

    withdraws += 1
    balance -= amount

    return f"\nYou've withdrawn $ {amount:.2f} from your account\nNow you have {3 - withdraws} withdraws left\n"

 
def deposit(amount):
    global balance

    if amount < 0:
        return "\nDeposits must be positive!\n"

    balance += amount

    return f"\nYou've deposited $ {amount:.2f} in your account\n"


def bank_statement():
    global balance

    return f"\nBalance: $ {balance:.2f}\n"


def next_day():
    global withdraws

    withdraws = 0

    return f"\nIt's a new day! You have {3 - withdraws} withdraws left\n"

print("Bank Account System\n")
print("1. Deposit money")
print("2. Withdraw money")
print("3. Check bank statement")
print("4. Move to next day")
print("5. Exit")
n = input("\nChoose between one of these options: ")

while n not in "12345":
    n = input("\nChoose between one of these options: ")

while n != "5":
    if n == "1":
        # TODO: Determine if depositing amount is a number
        print(deposit(float(input("\nHow much do you want to deposit in your account? "))))
    elif n == "2":
        # TODO: Do the same with this function
        print(withdraw(float(input("\nHow much do you want to withdraw from your account? "))))
    elif n == "3":
        print(bank_statement())
    elif n == "4":
        print(next_day())

    print("Bank Account System\n")
    print("1. Deposit money")
    print("2. Withdraw money")
    print("3. Check bank statement")
    print("4. Move to next day")
    print("5. Exit")
    n = input("\nChoose between one of these options: ")

    while n not in "12345":
        n = input("\nChoose between one of these options: ")










