import tkinter as tk
from tkinter import messagebox
import random
import string

# ---------------- PASSWORD GENERATION ---------------- #
def generate_password():
    length = length_var.get()

    chars = ""
    if upper_var.get():
        chars += string.ascii_uppercase
    if lower_var.get():
        chars += string.ascii_lowercase
    if number_var.get():
        chars += string.digits
    if symbol_var.get():
        chars += string.punctuation

    if not chars:
        messagebox.showwarning("Error", "Select at least one option!")
        return

    password = ''.join(random.choice(chars) for _ in range(length))
    password_entry.delete(0, tk.END)
    password_entry.insert(0, password)

    update_strength(password)

# ---------------- PASSWORD STRENGTH ---------------- #
def update_strength(pwd):
    strength = 0

    if len(pwd) >= 8:
        strength += 1
    if any(c.isupper() for c in pwd):
        strength += 1
    if any(c.isdigit() for c in pwd):
        strength += 1
    if any(c in string.punctuation for c in pwd):
        strength += 1

    if strength <= 1:
        strength_label.config(text="Weak 🔴", fg="#ff4d4d")
    elif strength == 2:
        strength_label.config(text="Medium 🟡", fg="#ffd633")
    else:
        strength_label.config(text="Strong 🟢", fg="#00e676")

# ---------------- COPY ---------------- #
def copy_password():
    pwd = password_entry.get()
    if not pwd:
        return
    root.clipboard_clear()
    root.clipboard_append(pwd)
    messagebox.showinfo("Copied", "Password copied!")

# ---------------- UI ---------------- #
root = tk.Tk()
root.title("Modern Password Generator")
root.geometry("420x520")
root.config(bg="#0f172a")  # dark navy

# Card Frame
card = tk.Frame(root, bg="#1e293b", bd=0)
card.place(relx=0.5, rely=0.5, anchor="center", width=350, height=450)

# Title
tk.Label(card, text="🔐 Password Generator",
         font=("Segoe UI", 16, "bold"),
         bg="#1e293b", fg="white").pack(pady=15)

# Entry
password_entry = tk.Entry(card, font=("Segoe UI", 14),
                          bd=0, justify="center",
                          bg="#334155", fg="white",
                          insertbackground="white")
password_entry.pack(pady=10, ipadx=10, ipady=8)

# Length Slider
length_var = tk.IntVar(value=12)
tk.Label(card, text="Password Length",
         bg="#1e293b", fg="#cbd5f5").pack()

tk.Scale(card, from_=4, to=30, orient="horizontal",
         variable=length_var, bg="#1e293b",
         fg="white", troughcolor="#334155",
         highlightthickness=0).pack()

# Options
upper_var = tk.BooleanVar(value=True)
lower_var = tk.BooleanVar(value=True)
number_var = tk.BooleanVar(value=True)
symbol_var = tk.BooleanVar()

def checkbox(text, var):
    return tk.Checkbutton(card, text=text,
                          variable=var,
                          bg="#1e293b",
                          fg="white",
                          activebackground="#1e293b",
                          selectcolor="#334155")

checkbox("Uppercase (A-Z)", upper_var).pack(anchor="w", padx=40)
checkbox("Lowercase (a-z)", lower_var).pack(anchor="w", padx=40)
checkbox("Numbers (0-9)", number_var).pack(anchor="w", padx=40)
checkbox("Symbols (!@#)", symbol_var).pack(anchor="w", padx=40)

# Buttons
tk.Button(card, text="Generate",
          font=("Segoe UI", 12, "bold"),
          bg="#6366f1", fg="white",
          activebackground="#4f46e5",
          command=generate_password).pack(pady=15, ipadx=10, ipady=5)

tk.Button(card, text="Copy",
          font=("Segoe UI", 11),
          bg="#22c55e", fg="white",
          command=copy_password).pack(ipadx=10, ipady=5)

# Strength Label
strength_label = tk.Label(card, text="Strength: -",
                          bg="#1e293b", fg="white",
                          font=("Segoe UI", 11))
strength_label.pack(pady=10)

root.mainloop()