import tkinter as tk
from tkinter import ttk, messagebox

# Tuple-based storage: each student = (roll_no, name, marks)
students = []

def add_student():
    try:
        roll = int(roll_entry.get())
        name = name_entry.get().strip()
        marks = float(marks_entry.get())

        if not name:
            messagebox.showerror("Error", "Name cannot be empty")
            return

        # Check if roll already exists
        for student in students:
            if student[0] == roll:
                messagebox.showerror("Error", f"Roll number {roll} already exists")
                return

        student = (roll, name, marks)
        students.append(student)
        refresh_table()
        clear_entries()
        messagebox.showinfo("Success", "Student added successfully!")

    except ValueError:
        messagebox.showerror("Error", "Enter valid Roll No and Marks")

def delete_student():
    selected = tree.selection()
    if not selected:
        messagebox.showerror("Error", "Select a student to delete")
        return

    item = tree.item(selected[0])
    roll = int(item['values'][0])

    for i, student in enumerate(students):
        if student[0] == roll:
            students.pop(i)
            break

    refresh_table()
    messagebox.showinfo("Success", "Student deleted")

def search_student():
    roll_text = search_entry.get().strip()
    if not roll_text:
        refresh_table()
        return

    try:
        roll = int(roll_text)
        tree.delete(*tree.get_children())
        for student in students:
            if student[0] == roll:
                tree.insert("", "end", values=student)
                return
        messagebox.showinfo("Not Found", f"Student with Roll {roll} not found")
    except ValueError:
        messagebox.showerror("Error", "Enter a valid Roll No")

def refresh_table():
    tree.delete(*tree.get_children())
    for roll, name, marks in students: # Tuple unpacking
        tree.insert("", "end", values=(roll, name, marks))

def clear_entries():
    roll_entry.delete(0, tk.END)
    name_entry.delete(0, tk.END)
    marks_entry.delete(0, tk.END)

# GUI Setup
root = tk.Tk()
root.title("Tuple Based Student Database")
root.geometry("600x400")

# Input Frame
input_frame = tk.Frame(root, padx=10, pady=10)
input_frame.pack(fill="x")

tk.Label(input_frame, text="Roll No:").grid(row=0, column=0, padx=5, pady=5)
roll_entry = tk.Entry(input_frame)
roll_entry.grid(row=0, column=1, padx=5, pady=5)

tk.Label(input_frame, text="Name:").grid(row=0, column=2, padx=5, pady=5)
name_entry = tk.Entry(input_frame)
name_entry.grid(row=0, column=3, padx=5, pady=5)

tk.Label(input_frame, text="Marks:").grid(row=1, column=0, padx=5, pady=5)
marks_entry = tk.Entry(input_frame)
marks_entry.grid(row=1, column=1, padx=5, pady=5)

tk.Button(input_frame, text="Add Student", command=add_student).grid(row=1, column=2, padx=5, pady=5)
tk.Button(input_frame, text="Delete Selected", command=delete_student).grid(row=1, column=3, padx=5, pady=5)

# Search Frame
search_frame = tk.Frame(root, padx=10)
search_frame.pack(fill="x")

tk.Label(search_frame, text="Search by Roll:").pack(side="left", padx=5)
search_entry = tk.Entry(search_frame)
search_entry.pack(side="left", padx=5)
tk.Button(search_frame, text="Search", command=search_student).pack(side="left", padx=5)
tk.Button(search_frame, text="Show All", command=refresh_table).pack(side="left", padx=5)

# Table
tree = ttk.Treeview(root, columns=("Roll", "Name", "Marks"), show="headings")
tree.heading("Roll", text="Roll No")
tree.heading("Name", text="Name")
tree.heading("Marks", text="Marks")
tree.pack(fill="both", expand=True, padx=10, pady=10)

root.mainloop()