
from datetime import datetime
import tkinter as tk

filename = "keylog.txt"

def log_key(event):
    key = event.keysym

    with open(filename, "a") as file:
        file.write(f"{key}\n")

    status.config(text=f"Recorded: {key}")

root = tk.Tk()
root.title("Educational Key Logger")
root.geometry("400x250")

tk.Label(
    root,
    text="Key Logger - Testing Mode",
    font=("Arial", 16)
).pack(pady=20)

tk.Label(
    root,
    text="Type inside this window to record keys."
).pack()

status = tk.Label(root, text="Waiting for input...")
status.pack(pady=20)

root.bind("<KeyPress>", log_key)

root.mainloop()
