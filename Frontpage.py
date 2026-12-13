import tkinter as tk
from tkinter import messagebox

# Simple Bank Management System using only Tkinter
# Note: Account details are kept while the program is open.
# They are cleared when the program is closed.

accounts = {}
next_account_number = 1001


def clear_screen():
    for widget in content_frame.winfo_children():
        widget.destroy()


def add_field(label_text):
    tk.Label(content_frame, text=label_text, font=("Arial", 11),
             bg="white").pack(anchor="w", padx=25, pady=(10, 3))
    entry = tk.Entry(content_frame, font=("Arial", 12), width=35)
    entry.pack(anchor="w", padx=25, ipady=5)
    return entry


def show_home():
    clear_screen()
    tk.Label(content_frame, text="Welcome to Bank Management System",
             font=("Arial", 19, "bold"), bg="white",
             fg="#17365d").pack(pady=35)
    tk.Label(content_frame,
             text="Choose an option from the menu on the left.",
             font=("Arial", 12), bg="white").pack()


def show_create_account():
    clear_screen()
    tk.Label(content_frame, text="Create Account",
             font=("Arial", 18, "bold"), bg="white",
             fg="#17365d").pack(pady=15)

    name_entry = add_field("Customer Name")
    contact_entry = add_field("Contact Number")
    address_entry = add_field("Address")
    balance_entry = add_field("Initial Balance")

    def create():
        global next_account_number

        name = name_entry.get().strip()
        contact = contact_entry.get().strip()
        address = address_entry.get().strip()

        if not name or not contact or not address or not balance_entry.get().strip():
            messagebox.showerror("Error", "Please fill in all fields.")
            return

        if not contact.isdigit() or len(contact) != 10:
            messagebox.showerror("Error", "Enter a valid 10-digit contact number.")
            return

        if contact in accounts:
            messagebox.showerror("Error", "This contact number is already registered.")
            return

        try:
            balance = float(balance_entry.get())
            if balance < 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "Enter a valid non-negative balance.")
            return

        account_number = next_account_number
        next_account_number += 1

        accounts[contact] = {
            "account_number": account_number,
            "name": name,
            "contact": contact,
            "address": address,
            "balance": balance
        }

        messagebox.showinfo(
            "Success",
            f"Account created successfully!\nAccount Number: {account_number}"
        )
        show_home()

    tk.Button(content_frame, text="Create Account", command=create,
              bg="#1769aa", fg="white", font=("Arial", 11, "bold"),
              padx=15, pady=8).pack(anchor="w", padx=25, pady=20)


def show_transaction(title):
    clear_screen()
    tk.Label(content_frame, text=title, font=("Arial", 18, "bold"),
             bg="white", fg="#17365d").pack(pady=15)

    contact_entry = add_field("Customer Contact Number")
    amount_entry = add_field("Amount")

    def process():
        contact = contact_entry.get().strip()

        if contact not in accounts:
            messagebox.showerror("Error", "Customer not found.")
            return

        try:
            amount = float(amount_entry.get())
            if amount <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "Enter an amount greater than zero.")
            return

        account = accounts[contact]

        if title == "Deposit":
            account["balance"] += amount
            messagebox.showinfo(
                "Success",
                f"Deposit successful!\nNew Balance: Rs. {account['balance']:.2f}"
            )
        else:
            if amount > account["balance"]:
                messagebox.showerror("Error", "Insufficient balance.")
                return

            account["balance"] -= amount
            messagebox.showinfo(
                "Success",
                f"Withdrawal successful!\nNew Balance: Rs. {account['balance']:.2f}"
            )

        show_home()

    button_text = "Deposit" if title == "Deposit" else "Withdraw"
    tk.Button(content_frame, text=button_text, command=process,
              bg="#1769aa", fg="white", font=("Arial", 11, "bold"),
              padx=15, pady=8).pack(anchor="w", padx=25, pady=20)


def show_balance():
    clear_screen()
    tk.Label(content_frame, text="View Balance", font=("Arial", 18, "bold"),
             bg="white", fg="#17365d").pack(pady=15)

    contact_entry = add_field("Customer Contact Number")

    def search():
        contact = contact_entry.get().strip()

        if contact not in accounts:
            messagebox.showerror("Error", "Customer not found.")
            return

        account = accounts[contact]
        result = (
            f"Customer Name: {account['name']}\n"
            f"Account Number: {account['account_number']}\n"
            f"Contact Number: {account['contact']}\n"
            f"Address: {account['address']}\n"
            f"Available Balance: Rs. {account['balance']:.2f}"
        )
        messagebox.showinfo("Account Details", result)

    tk.Button(content_frame, text="Search Account", command=search,
              bg="#1769aa", fg="white", font=("Arial", 11, "bold"),
              padx=15, pady=8).pack(anchor="w", padx=25, pady=20)


def exit_app():
    if messagebox.askyesno("Exit", "Thank you for using the Bank Management System. Exit?"):
        root.destroy()


# Main window
root = tk.Tk()
root.title("Bank Management System")
root.geometry("800x550")
root.configure(bg="#f0f2f5")
root.resizable(False, False)

header = tk.Frame(root, bg="#17365d", height=80)
header.pack(fill="x")
header.pack_propagate(False)

tk.Label(header, text="BANK MANAGEMENT SYSTEM",
         font=("Arial", 21, "bold"), bg="#17365d",
         fg="white").pack(pady=22)

main_frame = tk.Frame(root, bg="#f0f2f5")
main_frame.pack(fill="both", expand=True, padx=15, pady=15)

menu_frame = tk.Frame(main_frame, bg="white", width=180)
menu_frame.pack(side="left", fill="y", padx=(0, 15))
menu_frame.pack_propagate(False)

tk.Label(menu_frame, text="MENU", font=("Arial", 12, "bold"),
         bg="white", fg="#17365d").pack(pady=18)

menu_buttons = [
    ("Home", show_home),
    ("Create Account", show_create_account),
    ("Deposit", lambda: show_transaction("Deposit")),
    ("Withdraw", lambda: show_transaction("Withdraw")),
    ("View Balance", show_balance),
    ("Exit", exit_app)
]

for button_text, command in menu_buttons:
    tk.Button(menu_frame, text=button_text, command=command,
              font=("Arial", 11), bg="white", fg="#24364b",
              activebackground="#dce8f5", relief="flat",
              width=18, pady=10).pack(pady=3)

content_frame = tk.Frame(main_frame, bg="white")
content_frame.pack(side="left", fill="both", expand=True)

show_home()
root.mainloop()
