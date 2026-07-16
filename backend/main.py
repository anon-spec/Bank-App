from account import checking, savings
from bank import bank
from customer import customer

def start_menu():
    print(f"Welcome To Bank Application")
    print("1. Log in")
    print("2. Create Bank Account")
    return input("Select an option(1-2):").strip()

def menu():
    print(f"\nBank Application\nWhat Would You Like To Do?")
    print("1. Create Checking/Savings Account")
    print("2. View Account")
    print("3. Make a Deposit")
    print("4. Make a Withdrawal")
    print("5. View Transaction Log")
    print("6. Transfer Money")
    print("7. Exit")
    return input("Select an option(1-7):").strip()



def main():

    '''while True:
        # Menu for users to log in/ create account
        option = start_menu()

        # Log in
        if option == '1':
            # Legal name
            name = input("Enter your full legal name: ")
            
            email = input("Enter your email: ")
            password = input("Enter your password: ")
            #if password == bank.v
            
        # Create Account
        if option == '2':
            name = input("Enter your full legal name: ")
            email = input("Enter your email: ")

            while True:
                password = input("Enter your password: ")
                confirm_password = input("Confirm your password: ")

                if password == confirm_password:
                    new_customer = customer(email, password, name)
                    bank_app.add_customer(new_customer)
                    break
                else:
                    print("Passwords do not match, please try again")
            print("Account created")


        else:
            print("Invalid Input, please input either 1 or 2")
        break'''


    bank_app = bank([], {})
    while True:
        option = menu()

        # Create Account
        if option == "1":
            # owner name
            name = input("Enter your full name: ")

            email = input("Enter your email: ")
            password = input("Enter your password: ")

            new_customer = customer(email, password, name)
            bank_app.add_customer(new_customer)

            # account type
            while True:
                type = input("Please select account type, C for checkings, S for savings: ").strip()
                
                if type.lower() in ["c", "s"]:
                    break
                print("Invalid account type, please choose between 'c' or 's'")

            # initial deposit
            try:
                initial_deposit = float(input("Enter initial deposit: $"))
            except ValueError:
                initial_deposit = 0.0

            # Account creation
            try:
                new_acct = bank_app.create_account(new_customer.customer_id, type.lower(), initial_deposit)
                print(f"Account created successfully for {name}")
                print(f"Account number is {new_acct.account_number}")
            except ValueError as e:
                print(f"Account creation failed: {e}")
            
        # View Account (Change to view all accounts for customer)
        elif option == "2":
            account_num = input("Enter your account number: ").strip() # dont input
            if not bank_app.accounts:
                print("No accounts exist yet. Please create an account first.")
            elif account_num in bank_app.accounts:
                print(bank_app.accounts[account_num].view_account())
            else:
                print("Account number not found. Please enter the exact account number shown at account creation.")

        # Make a Deposit
        elif option == "3":
            account_num = input("Enter your account number: ")
            if account_num in bank_app.accounts:
                try:
                    deposit = float(input("How much would you like to deposit? $"))
                    transaction = bank_app.accounts[account_num].deposit(deposit)
                    print(f"{transaction}")
                except ValueError as e:
                    print(f"Transaction Failed: {e}")
            else:
                print("Account number not found")

        # Make a withdrawal
        elif option == "4":
            account_num = input("Enter your account number: ")
            if account_num in bank_app.accounts:
                try:
                    withdrawal = float(input("Enter withdrawal amount: $"))
                    transaction = bank_app.accounts[account_num].withdraw(withdrawal)
                    print(f"{transaction}")
                except ValueError as e:
                    print(f"Transaction Failed: {e}")
            else:
                print("Account number not found")

        # View Transaction Log
        elif option == "5":
            account_num = input("Enter your account number: ")
            if account_num in bank_app.accounts:
                print(bank_app.accounts[account_num].view_transactions(account_num, "all"))
        elif option == "6":
            print("Transfer is not implemented yet.")
        elif option == "7":
            print("Thank you for banking with us.")
            break
        else:
            print("Invalid Input, please select a number between 1 and 7")


if (__name__) == "__main__":
    main()
    
    