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

def show_name():
    name = my_entry.get()
    college_name = my_entry2.get()
    class_name = my_entry3.get()
    address = my_entry4.get()
    print("Name:", name)
    print("College Name:", college_name)
    print("Class:", class_name)
    print("Address:", address)

b1 = tk.Button(root, text="Submit", font=("Arial", 14), bg="lightblue", command=show_name)
b1.pack()

#name
#age 
#con info
#address
#college name




root.mainloop()
