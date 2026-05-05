from tkinter import *
from tkinter import messagebox
from functions import *

def run_gui():

    def add():
        name = entry_name.get()
        marks = entry_marks.get()

        if name == "" or marks == "":
            messagebox.showerror("Error", "All fields required!")
            return

        add_student(name, marks)
        messagebox.showinfo("Success", "Student Added!")
        show()

    def show():
        listbox.delete(0, END)
        for row in get_students():
            listbox.insert(END, row)

    def delete():
        try:
            selected = listbox.get(ACTIVE)

            confirm = messagebox.askyesno("Confirm", "Delete this student?")
            if confirm:
                delete_student(selected[0])
                messagebox.showinfo("Deleted", "Student Removed!")
                show()
        except:
            messagebox.showerror("Error", "Select a student!")

    def update():
        try:
            selected = listbox.get(ACTIVE)
            name = selected[0]
            marks = entry_marks.get()

            update_student(name, marks)
            messagebox.showinfo("Updated", "Marks Updated!")
            show()
        except:
            messagebox.showerror("Error", "Select a student!")

    def search():
        name = entry_name.get()
        listbox.delete(0, END)

        for row in search_student(name):
            listbox.insert(END, row)

    def clear():
        entry_name.delete(0, END)
        entry_marks.delete(0, END)

    # 🔥 NEW: Auto-fill on click
    def fill_data(event):
        try:
            selected = listbox.get(listbox.curselection())
            entry_name.delete(0, END)
            entry_marks.delete(0, END)

            entry_name.insert(END, selected[0])
            entry_marks.insert(END, selected[1])
        except:
            pass

    # -------- UI --------
    root = Tk()
    root.title("Student Manager Pro")
    root.geometry("450x520")
    root.configure(bg="#1e1e2f")

    Label(root, text="Student Manager", font=("Arial", 18, "bold"),
          bg="#1e1e2f", fg="white").pack(pady=10)

    Label(root, text="Name", bg="#1e1e2f", fg="white").pack()
    entry_name = Entry(root, font=("Arial", 12))
    entry_name.pack(pady=5)

    Label(root, text="Marks", bg="#1e1e2f", fg="white").pack()
    entry_marks = Entry(root, font=("Arial", 12))
    entry_marks.pack(pady=5)

    Button(root, text="Add", width=15, bg="#4CAF50", fg="white", command=add).pack(pady=5)
    Button(root, text="Show All", width=15, bg="#2196F3", fg="white", command=show).pack(pady=5)
    Button(root, text="Update", width=15, bg="#FFC107", command=update).pack(pady=5)
    Button(root, text="Delete", width=15, bg="#f44336", fg="white", command=delete).pack(pady=5)
    Button(root, text="Search", width=15, bg="#9C27B0", fg="white", command=search).pack(pady=5)
    Button(root, text="Clear", width=15, command=clear).pack(pady=5)

    # 🔥 Listbox + Scrollbar
    frame = Frame(root)
    frame.pack(pady=10)

    scrollbar = Scrollbar(frame)
    scrollbar.pack(side=RIGHT, fill=Y)

    listbox = Listbox(frame, width=40, height=12,
                      yscrollcommand=scrollbar.set,
                      font=("Arial", 11))
    listbox.pack()

    scrollbar.config(command=listbox.yview)

    # 🔥 Bind click
    listbox.bind("<<ListboxSelect>>", fill_data)

    root.mainloop()