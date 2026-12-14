import tkinter as tk

window= tk.Tk()
window.title("My first GUI")
window.geometry("400x300")
window.configure(bg="beige")
#top title 1
# l1 = tk.Label(root, text="Student Infromation", font=("Arial", 16, "bold"), bg="white")
# l1.pack()

# #talking about name
# l2 = tk.Label(root, text="Name:", font=("Arial", 14), bg="white")
# l2.pack()
# my_entry = tk.Entry(root, font=("Arial", 14))
# my_entry.pack()

# #talking about college name
# l3 = tk.Label(root, text="College Name:", font=("Arial", 14), bg="white")
# l3.pack()
# my_entry2 = tk.Entry(root, font=("Arial", 14))
# my_entry2.pack()

# #talking about class
# l4 = tk.Label(root, text="Class:", font=("Arial", 14), bg="white")
# l4.pack()
# my_entry3 = tk.Entry(root, font=("Arial", 14))
# my_entry3.pack()

# #talking about address
# l5 = tk.Label(root, text="Address:", font=("Arial", 14), bg="white")
# l5.pack()
# my_entry4 = tk.Entry(root, font=("Arial", 14))
# my_entry4.pack()

# def show_name():
#     name = my_entry.get()
#     college_name = my_entry2.get()
#     class_name = my_entry3.get()
#     address = my_entry4.get()
#     print("Name:", name)
#     print("College Name:", college_name)
#     print("Class:", class_name)
#     print("Address:", address)

# b1 = tk.Button(root, text="Submit", font=("Arial", 14), bg="lightblue", command=show_name)
# b1.pack()

tk.Label(window, text="Student Form",
         font=("Arial", 20)).grid(row=0, column=0, columnspan=2, pady=20)

tk.Label(window, text="Name").grid(row=1, column=0, padx=10, pady=10)
name = tk.Entry(window)
name.grid(row=1, column=1)

tk.Label(window, text="Email").grid(row=2, column=0, padx=10, pady=10)
email = tk.Entry(window)
email.grid(row=2, column=1)

tk.Label(window, text="Mobile").grid(row=3, column=0, padx=10, pady=10)
mobile = tk.Entry(window)
mobile.grid(row=3, column=1)

tk.Label(window, text="Password").grid(row=4, column=0, padx=10, pady=10)
password = tk.Entry(window, show="*")
password.grid(row=4, column=1)

tk.Button(window, text="Submit").grid(
    row=5, column=0, columnspan=2, pady=20
)



window.mainloop()
