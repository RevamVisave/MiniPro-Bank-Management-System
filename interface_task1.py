import tkinter as tk

root = tk.Tk()
root.title("My first GUI")
root.geometry("400x300")
root.configure(bg="beige")
#top title 1
l1 = tk.Label(root, text="Student Infromation", font=("Arial", 16, "bold"), bg="white")
l1.pack()

#talking about name
l2 = tk.Label(root, text="Name:", font=("Arial", 14), bg="white")
l2.pack()
my_entry = tk.Entry(root, font=("Arial", 14))
my_entry.pack()

#talking about college name
l3 = tk.Label(root, text="College Name:", font=("Arial", 14), bg="white")
l3.pack()
my_entry2 = tk.Entry(root, font=("Arial", 14))
my_entry2.pack()

#talking about class
l4 = tk.Label(root, text="Class:", font=("Arial", 14), bg="white")
l4.pack()
my_entry3 = tk.Entry(root, font=("Arial", 14))
my_entry3.pack()

#talking about address
l5 = tk.Label(root, text="Address:", font=("Arial", 14), bg="white")
l5.pack()
my_entry4 = tk.Entry(root, font=("Arial", 14))
my_entry4.pack()



root.mainloop()
