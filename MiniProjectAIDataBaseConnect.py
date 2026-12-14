import os
import openpyxl  # <-- EXCEL: import openpyxl

FILE_NAME = "bank_data.xlsx"  # <-- EXCEL: Excel file name

# <-- EXCEL: Create Excel sheet automatically if it doesn't exist
if os.path.exists(FILE_NAME):
    wb = openpyxl.load_workbook(FILE_NAME)
    sheet = wb.active
else:
    wb = openpyxl.Workbook()
    sheet = wb.active
    sheet.append(
        ["Account Number", "Customer Name", "Contact Number", "Address", "Balance"]
    )
    wb.save(FILE_NAME)


# <-- EXCEL: Helper to find customer row in Excel by contact number
def find_contact(contact):
    for row in range(2, sheet.max_row + 1):
        if str(sheet.cell(row=row, column=3).value) == contact:
            return row
    return None


while True:
    print("Welcome to the bank account management system")
    print("1. Create a new account")
    print("2. Deposit money")
    print("3. Withdraw money")
    print("4. Check balance")
    print("5. Exit")
    choice = input("Enter your choice (1-5): ")

    # creating account and checking if the contact number already exist or not
    if choice == '1':
        contact = input("Enter contact number: ").strip()
        if find_contact(contact) is not None:  # <-- EXCEL: replaced `in account`
            print("Contact number already exists!")
        else:
            name = input("Enter customer name: ").strip()
            address = input("Enter address: ").strip()
            balance = float(input("Enter initial balance: "))
            if balance < 0:
                print("Balance cannot be negative!")
            else:
                # Auto-generate unique account number (1001, 1002...)
                acc_no = 1001 if sheet.max_row < 2 else int(sheet.cell(row=sheet.max_row, column=1).value) + 1
                sheet.append([acc_no, name, contact, address, balance])  # <-- EXCEL: replaced `account[account_number] = ...`
                wb.save(FILE_NAME)  # <-- EXCEL: save to disk
                print("Account created successfully! Account Number:", acc_no)

    # depositing money and checking if the contact number exist or not
    if choice == '2':
        contact = input("Enter contact number to deposit Money: ").strip()
        row = find_contact(contact)  # <-- EXCEL: replaced `in account`
        if row is not None:
            amount = float(input("Enter Amount to Deposit: "))
            if amount <= 0:
                print("Amount must be greater than 0!")
            else:
                current_bal = float(sheet.cell(row=row, column=5).value)
                new_bal = current_bal + amount  # <-- EXCEL: replaced `account[account_number] += amount`
                sheet.cell(row=row, column=5).value = new_bal
                wb.save(FILE_NAME)
                print("Deposit successful! ")
                see_balance = input("   Wanna see current Balance? |1.yes| |2.no| : ")
                if see_balance == '1':
                    print("     Current balance:", new_bal)
                if see_balance == '2':
                    print("     Deposite complete....")
        else:
            print("Contact number not found!")

    # withdrawing money and checking if the contact number exist or not
    if choice == '3':
        contact = input("Enter contact number to withdraw Money: ").strip()
        row = find_contact(contact)  # <-- EXCEL: replaced `in account`
        if row is not None:
            amount = float(input("Enter Amount to withdraw: "))
            current_bal = float(sheet.cell(row=row, column=5).value)
            if 0 < amount <= current_bal:
                new_bal = current_bal - amount  # <-- EXCEL: replaced `account[account_number] -= amount`
                sheet.cell(row=row, column=5).value = new_bal
                wb.save(FILE_NAME)
                print("Withdrawal successful!")
                see_balance = input("   Wanna see current Balance? |1.yes| |2.no| : ")
                if see_balance == '1':
                    print("     Current balance:", new_bal)
                if see_balance == '2':
                    print("     Withdrawal complete....")
            else:
                print("Insufficient balance or invalid amount!")
        else:
            print("Contact number not found!")

    # checking the balance and checking if the contact number exist or not
    if choice == '4':
        contact = input("Enter contact number to check balance: ").strip()
        row = find_contact(contact)  # <-- EXCEL: replaced `in account`
        if row is not None:
            print("Account Number:", sheet.cell(row=row, column=1).value)
            print("Customer Name:", sheet.cell(row=row, column=2).value)
            print("Current balance:", sheet.cell(row=row, column=5).value)
            print("Wanna deposit Money In account Choose |1.Yes| |2.No|")
            add_deposit = input("Deposit money Choose: ")
            if add_deposit == '1':
                amount = float(input("Enter the amount for deposit: "))
                if amount > 0:
                    new_bal = float(sheet.cell(row=row, column=5).value) + amount
                    sheet.cell(row=row, column=5).value = new_bal
                    wb.save(FILE_NAME)
                    print("Your Current Amount is deposited")
                    print("     wanna see your deposit Choose |1.Yes| or |2.No|")
                    choose = input("Choose: ")
                    if choose == '1':
                        print("     Your Current Money: ", new_bal)
                    if choose == '2':
                        print("     Thanks for invest")
            if add_deposit == '2':
                print("     Thanks for that, Okay!!")
        else:
            print("Contact number not found!")

    if choice == '5':
        print("Exiting the program. Goodbye!")
        break