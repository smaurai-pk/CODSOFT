import tkinter as tk
from tkinter import messagebox
import json
import os

FILE_NAME = "tasks.json"

class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("To-Do List App")
        self.root.geometry("500x500")
        
        self.tasks = []
        
        # --- UI Components ---
        self.task_entry = tk.Entry(root, font=("Arial", 14))
        self.task_entry.pack(pady=10, padx=10, fill=tk.X)

        self.add_button = tk.Button(root, text="Add Task", command=self.add_task, bg="#CE7EF1", fg="#fff")
        self.add_button.pack(pady=5)

        self.update_button = tk.Button(root, text="Update Selected Task", command=self.update_task, bg="#2196F3", fg="#fff")
        self.update_button.pack(pady=5)

        self.complete_button = tk.Button(root, text="Mark as Completed", command=self.complete_task, bg="#4CAF50", fg="#fff")
        self.complete_button.pack(pady=5)

        self.delete_button = tk.Button(root, text="Delete Selected Task", command=self.delete_task, bg="#ff4d4d", fg="#fff")
        self.delete_button.pack(pady=5)

        self.task_listbox = tk.Listbox(root, font=("Arial", 12), height=15, bg="#a2dbf5", fg="#fff", selectbackground="#b7f468", selectforeground="#fff")
        self.task_listbox.pack(pady=10, padx=10, fill=tk.BOTH, expand=True,)

        self.load_tasks()

    # --- Task Functions ---
    def add_task(self):
        task_text = self.task_entry.get()
        if task_text.strip() == "":
            messagebox.showwarning("Warning", "Task cannot be empty!")
            return
        
        task = {"text": task_text, "completed": False}
        self.tasks.append(task)
        self.task_entry.delete(0, tk.END)
        self.refresh_list()
        self.save_tasks()

    def update_task(self):
        selected = self.task_listbox.curselection()
        if not selected:
            messagebox.showwarning("Warning", "Select a task to update.")
            return
        
        new_text = self.task_entry.get()
        if new_text.strip() == "":
            messagebox.showwarning("Warning", "Task cannot be empty!")
            return
        
        index = selected[0]
        self.tasks[index]["text"] = new_text
        self.task_entry.delete(0, tk.END)
        self.refresh_list()
        self.save_tasks()

    def complete_task(self):
        selected = self.task_listbox.curselection()
        if not selected:
            messagebox.showwarning("Warning", "Select a task to mark completed.")
            return
        
        index = selected[0]
        self.tasks[index]["completed"] = True
        self.refresh_list()
        self.save_tasks()

    def delete_task(self):
        selected = self.task_listbox.curselection()
        if not selected:
            messagebox.showwarning("Warning", "Select a task to delete.")
            return
        
        index = selected[0]
        del self.tasks[index]
        self.refresh_list()
        self.save_tasks()

    # --- Utility Functions ---
    def refresh_list(self):
        self.task_listbox.delete(0, tk.END)
        for task in self.tasks:
            status = "✔" if task["completed"] else "✗"
            self.task_listbox.insert(tk.END, f"{status} {task['text']}")

    def save_tasks(self):
        with open(FILE_NAME, "w") as f:
            json.dump(self.tasks, f)

    def load_tasks(self):
        if os.path.exists(FILE_NAME):
            with open(FILE_NAME, "r") as f:
                self.tasks = json.load(f)
            self.refresh_list()

# --- Run Application ---
if __name__ == "__main__":
    root = tk.Tk()
    app = TodoApp(root)
    root.mainloop()