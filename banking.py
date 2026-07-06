def check_balance():
    print(f"Your current balance is {balance}")
    print("======================")


def deposit(amount):
    global balance
    if amount > 0:
        balance += amount
        print(f"Successfully deposited {amount}")
    else:
        print("cannot deposit a negative or zero amount")
        print("======================")


def withdraw(amount):
    global balance
    if amount <= 0:
        print("cannot withdraw a negative or zero amount")
    elif amount > balance:
        print("Cannot withdraw. Insufficient balance.")
        print("======================")
    else:
        balance -= amount
        print(f"Successfully withdrew {amount}")


def update_kyc(docs):
    global kyc_documents
    kyc_documents.update(docs)


def check_kyc():
    if len(kyc_documents) == 0:
        print("No kyc documents available")
        print("======================")
    else:
        for doc in kyc_documents:
            print(f"{doc}: {kyc_documents[doc]}")

            print("==========================")


# --- Preserved your variables setup ---
balance = 0.0
kyc_documents = {}

if __name__ == "__main__":
    print("=====================")

print("Welcome to Banking Problem.")
print("======================")
print()

while True:
    print("\n1. Check balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Check KYC")
    print("5. Update KYC")
    print("6. Exit")
    print("======================")

    # Kept your string choice evaluation
    choice = input("Enter your choice(1-6) ")

    if choice == "1":
        check_balance()
    elif choice == "2":
        amt = float(input("Enter the amount to deposit: "))
        deposit(amt)
        print(f"Successfully deposited {amt}")
        print("==========================")
    elif choice == "3":
        amt = float(input("Enter the amount to withdraw: "))
        withdraw(amt)
        # Keeps your post-withdraw print format
        print(f"Amount withdrawn {amt}")
        print("==========================")
    elif choice == "4":
        check_kyc()
    elif choice == "5":
        kyc_docs = {}
        n_documents = int(
            input("Enter the number of documents you want to add")
        )
        # Aligned the loop to fit neatly inside choice 5
        for i in range(n_documents):
            key = input("Enter the document type:")
            value = input("Enter the document number:")
            kyc_docs[key] = value  # Maps directly to your kyc_docs dictionary
        update_kyc(kyc_docs)
        print(f"KYC updated!")
        print("======================")
    elif choice == "6":
        print("Quiting, have a nice day!")
        break
    else:
        print("Invalid choice !!! Re-try")
        print("==========================")

    print("Thank you for banking with us!")