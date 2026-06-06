from tkinter import *
from tkinter import messagebox

# ---------- Main Window ----------

root = Tk()
root.title("To-Do Reminder App")
root.geometry("550x650")
root.config(bg="#1e1e2f")

# ---------- Task List ----------
tasks = []

# ---------- Functions ----------

def add_task():
    task = task_entry.get()
    time = time_entry.get()
    if task != "" and time != "":
        full_task = f"📝 {task}   ⏰ {time}"
        # Add into Python list
        tasks.append(full_task)
        # Add into Listbox
        listbox.insert(END, full_task)
        task_entry.delete(0, END)
        time_entry.delete(0, END)

    else:
        messagebox.showwarning("Warning","Please enter task and reminder time")

def delete_task():
    selected = listbox.curselection()
    if selected:
        index = selected[0]
        # Remove from Python list
        tasks.pop(index)
        # Remove from Listbox
        listbox.delete(index)
    else:
        messagebox.showwarning("Warning","Please select a task")
# ---------- Title ----------

title = Label(
    root,
    text="✨ TO-DO REMINDER ✨",
    font=("Arial", 24, "bold"),
    bg="#1e1e2f",
    fg="white"
)
title.pack(pady=20)

# ---------- Task Label ----------

task_label = Label(
    root,
    text="Enter Task",
    font=("Arial", 14, "bold"),
    bg="#1e1e2f",
    fg="white"
)
task_label.pack(pady=(10, 5))

# ---------- Task Entry ----------

task_entry = Entry(root,font=("Arial", 15),width=30,bd=0)
task_entry.pack(ipady=8)

# ---------- Time Label ----------

time_label = Label(
    root,
    text="Enter Reminder Time",
    font=("Arial", 14, "bold"),
    bg="#1e1e2f",
    fg="white"
)
time_label.pack(pady=(15, 5))

# ---------- Time Entry ----------

time_entry = Entry(root,font=("Arial", 15),width=30,bd=0)
time_entry.pack(ipady=8)

# ---------- Buttons ----------

button_frame = Frame(root, bg="#1e1e2f")
button_frame.pack(pady=20)

add_btn = Button(
    button_frame,
    text="Add Reminder",
    font=("Arial", 12, "bold"),
    bg="#6c63ff",
    fg="white",
    padx=20,
    pady=10,
    command=add_task
)
add_btn.grid(row=0, column=0, padx=10)

delete_btn = Button(
    button_frame,
    text="Delete Task",
    font=("Arial", 12, "bold"),
    bg="#ff4d4d",
    fg="white",
    padx=20,
    pady=10,
    command=delete_task
)
delete_btn.grid(row=0, column=1, padx=10)

# ---------- Listbox ----------

listbox = Listbox(
    root,
    font=("Arial", 14),
    width=45,
    height=18,
    bg="white",
    fg="black",
    selectbackground="#6c63ff",
    bd=0
)
listbox.pack(pady=20)

root.mainloop()