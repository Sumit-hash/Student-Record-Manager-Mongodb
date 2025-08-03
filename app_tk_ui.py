import tkinter as tk
from tkinter import messagebox
from pymongo import MongoClient

# MongoDB connection
client = MongoClient("mongodb://admin:secret@localhost:27017/?authSource=admin")  # Use Atlas URI if cloud-based
db = client["college"]
collection = db["students"]

# Functions
def add_student():
    name = entry_name.get()
    roll_no = entry_roll.get()
    branch = entry_branch.get()
    year = entry_year.get()

    if name and roll_no:
        collection.insert_one({
            "name": name,
            "roll_no": roll_no,
            "branch": branch,
            "year": year
        })
        messagebox.showinfo("Success", "Student added successfully.")
        clear_entries()
        view_students()
    else:
        messagebox.showwarning("Missing Info", "Name and Roll No are required.")

def view_students():
    text_output.delete(1.0, tk.END)
    for student in collection.find():
        student_info = f"{student.get('roll_no', '')} | {student.get('name', '')} | {student.get('branch', '')} | {student.get('year', '')}\n"
        text_output.insert(tk.END, student_info)

def search_student():
    roll_no = entry_roll.get()
    student = collection.find_one({"roll_no": roll_no})
    text_output.delete(1.0, tk.END)
    if student:
        student_info = f"{student.get('roll_no')} | {student.get('name')} | {student.get('branch')} | {student.get('year')}\n"
        text_output.insert(tk.END, student_info)
    else:
        text_output.insert(tk.END, "Student not found.")

def update_student():
    roll_no = entry_roll.get()
    updated_data = {
        "name": entry_name.get(),
        "branch": entry_branch.get(),
        "year": entry_year.get()
    }
    result = collection.update_one({"roll_no": roll_no}, {"$set": updated_data})
    if result.modified_count:
        messagebox.showinfo("Updated", "Student updated.")
    else:
        messagebox.showinfo("Not Found", "Student not found.")
    view_students()

def delete_student():
    roll_no = entry_roll.get()
    result = collection.delete_one({"roll_no": roll_no})
    if result.deleted_count:
        messagebox.showinfo("Deleted", "Student deleted.")
    else:
        messagebox.showinfo("Not Found", "Student not found.")
    view_students()

def clear_entries():
    entry_name.delete(0, tk.END)
    entry_roll.delete(0, tk.END)
    entry_branch.delete(0, tk.END)
    entry_year.delete(0, tk.END)

# GUI setup
root = tk.Tk()
root.title("Student Record Manager")
root.geometry("600x500")

# Labels and Entry widgets
tk.Label(root, text="Name").grid(row=0, column=0)
entry_name = tk.Entry(root)
entry_name.grid(row=0, column=1)

tk.Label(root, text="Roll No").grid(row=1, column=0)
entry_roll = tk.Entry(root)
entry_roll.grid(row=1, column=1)

tk.Label(root, text="Branch").grid(row=2, column=0)
entry_branch = tk.Entry(root)
entry_branch.grid(row=2, column=1)

tk.Label(root, text="Year").grid(row=3, column=0)
entry_year = tk.Entry(root)
entry_year.grid(row=3, column=1)

# Buttons
tk.Button(root, text="Add", command=add_student).grid(row=4, column=0, pady=5)
tk.Button(root, text="View All", command=view_students).grid(row=4, column=1)
tk.Button(root, text="Search", command=search_student).grid(row=5, column=0)
tk.Button(root, text="Update", command=update_student).grid(row=5, column=1)
tk.Button(root, text="Delete", command=delete_student).grid(row=6, column=0)
tk.Button(root, text="Clear", command=clear_entries).grid(row=6, column=1)

# Output box
text_output = tk.Text(root, height=15, width=70)
text_output.grid(row=7, column=0, columnspan=2, pady=10)

root.mainloop()
