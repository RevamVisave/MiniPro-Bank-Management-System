import tkinter as tk

root = tk.Tk()
root.title("My first GUI")
root.geometry("400x300")
root.configure(bg="beige")

l1 = tk.Label(root, text="Hello World!")
l1.pack()

root.mainloop()