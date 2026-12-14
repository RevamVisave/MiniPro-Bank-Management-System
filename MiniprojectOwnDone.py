account = {}

while True:
    print("Welcome to the bank account management system")
    print("1. Create a new account")
    print("2. Deposit money")
    print("3. Withdraw money")
    print("4. Check balance")
    print("5. Exit")
    choice = input("Enter your choice (1-5): ") 

    #creating account and checking if the account number already exist of not
    if choice == '1':
        account_number = input("Enter account number: ").strip()
        if account_number in account:
            print("Account number already exists!")
        else:
            account[account_number] = float(input("Enter initial balance: "))
            print("Account created successfully!")
           
                

    #depositing money and checking if the account number exist or not 
    if choice == '2':
        account_number = input("Enter account number to deposit Money: ")
        if account_number in account:
            amount = float(input("Enter Amount to Deposit:"))
            account[account_number] += amount
            print("Deposit successful! ")
            see_balance = input("   Wanna see current Balance? |1.yes| |2.no| : ")
            if see_balance == '1':
                print("     Current balance:", account[account_number])
            if see_balance =='2':
                print("     Deposite complete....")
                break
        else:
            print("Account number not found!")
                

    #withdrawing money and checking if the account number exist or not and also checking if the amount is less than or equal to the balance or not
    if choice == '3':
        account_number = input("Enter account number to withdraw Money: ")
        if account_number in account:
            amount = float(input("Enter Amount to withdraw: "))
            if amount <= account[account_number]:
                account[account_number] -= amount
                print("Withdrawal successful!")
                see_balance = input("   Wanna see current Balance? |1.yes| |2.no| : ")
                if see_balance == '1':
                    print("     Current balance:", account[account_number])
                if see_balance =='2':
                    print("     Deposite complete....")
                    break
            else:
                print("Insufficient balance!")
        else:
            print("Account number not found!")
            
    #checking the balance and checking if the account number exist or not
    if choice == '4':
        account_number = input("Enter account number to check balance: ")
        if account_number in account:
            print("Current balance:", account[account_number])
            print("Wanna deposit Money In account Choose |1.Yes| |2.No|")
            add_deposit = input("Deposit money Choose: ")
            if add_deposit == '1':
                amount = float(input("Enter the amount for deposit: "))
                account[account_number] += amount
                print("Your Current Amount is deposited")
                print("     wanna see your deposit Choose |1.Yes| or |2.No|")
                choose = (input("Choose: "))
                if choose == '1':
                    print("     Your Current Money: ", account[account_number])
                if choose == '2':
                    print("     Thanks for invest")
            if add_deposit =='2':
                print("     Thanks for that, Okay!!")
        else:
            print("Account number not found!")


    if choice == '5':
        print("Exiting the program. Goodbye!")
        break
            
