balance = 0

def main():
    print("Balance:", balance)
    deposit(100)
    withdraw(50)
    print("Balance after transactions:", balance)

def deposit(amount):
    balance += amount

def withdraw(amount):
    balance -= amount

if __name__ == "__main__":
    main()