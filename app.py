import tkinter as tk
from tkinter import ttk
from email_generator import generate_email

# Create the main window
window = tk.Tk()
window.title("Email Generator")
window.geometry("700x650")

# Title
title = tk.Label(
    window,
    text="Email Generator",
    font=("Arial", 18, "bold")
)
title.pack(pady=10)

# Recipient Name
tk.Label(window, text="Recipient Name").pack()

name_entry = tk.Entry(window, width=50)
name_entry.pack()

# Email Type
tk.Label(window, text="Email Type").pack()

email_type = ttk.Combobox(window)

email_type["values"] = (
    "Leave Application",
    "Meeting Request",
    "Job Application",
    "Thank You"
)

email_type.current(0)
email_type.pack()

# Subject
tk.Label(window, text="Subject").pack()

subject_entry = tk.Entry(window, width=50)
subject_entry.pack()

# Details
tk.Label(window, text="Details").pack()

details = tk.Text(
    window,
    height=7,
    width=70
)
details.pack()

# Output
tk.Label(window, text="Generated Email").pack()

output = tk.Text(
    window,
    height=15,
    width=80
)
output.pack()

# Generate Email Function
def create_email():

    name = name_entry.get()

    etype = email_type.get()

    info = details.get("1.0", tk.END)

    email = generate_email(
        etype,
        name,
        info
    )

    output.delete("1.0", tk.END)

    output.insert(
        tk.END,
        "Subject: " + subject_entry.get() + "\n\n"
    )

    output.insert(
        tk.END,
        email
    )

# Button
button = tk.Button(
    window,
    text="Generate Email",
    command=create_email,
    bg="green",
    fg="white",
    width=20
)

button.pack(pady=20)

window.mainloop()