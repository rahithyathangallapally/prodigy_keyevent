import tkinter as tk
from tkinter import messagebox
from datetime import datetime

# ----------------------------
# Variables
# ----------------------------
logging = False
log_data = []

# ----------------------------
# Functions
# ----------------------------

def start_logging():
    global logging
    logging = True
    status.config(text="Status: Logging", fg="green")
    input_box.focus_set()
    log_data.append(f"\n----- Session Started : {datetime.now()} -----\n")


def stop_logging():
    global logging
    logging = False
    status.config(text="Status: Stopped", fg="red")
    save_logs()
    messagebox.showinfo("Saved", "Logs have been saved to logs.txt")


def clear_logs():
    text_box.delete("1.0", tk.END)
    input_box.delete(0, tk.END)
    log_data.clear()


def save_logs():
    with open("logs.txt", "a", encoding="utf-8") as file:
        file.writelines(log_data)


def key_pressed(event):
    if not logging:
        return

    if event.keysym == "BackSpace":
        display = "[BackSpace]"
    elif event.keysym == "Return":
        display = "\n"
    elif event.keysym == "space":
        display = " "
    elif event.keysym == "Tab":
        display = "[Tab]"
    elif event.keysym.startswith("Shift"):
        display = "[Shift]"
    elif event.keysym.startswith("Control"):
        display = "[Ctrl]"
    elif event.keysym.startswith("Alt"):
        display = "[Alt]"
    elif len(event.char) == 1:
        display = event.char
    else:
        display = f"[{event.keysym}]"

    log_data.append(display)

    text_box.insert(tk.END, display)
    text_box.see(tk.END)


# ----------------------------
# GUI
# ----------------------------

root = tk.Tk()
root.title("Safe Keystroke Event Logger")
root.geometry("700x520")
root.resizable(False, False)

title = tk.Label(
    root,
    text="Safe Keystroke Event Logger",
    font=("Arial", 22, "bold")
)
title.pack(pady=10)

status = tk.Label(
    root,
    text="Status: Stopped",
    fg="red",
    font=("Arial", 13, "bold")
)
status.pack()

button_frame = tk.Frame(root)
button_frame.pack(pady=10)

start_btn = tk.Button(
    button_frame,
    text="Start",
    bg="green",
    fg="white",
    width=12,
    command=start_logging
)
start_btn.grid(row=0, column=0, padx=5)

stop_btn = tk.Button(
    button_frame,
    text="Stop",
    bg="red",
    fg="white",
    width=12,
    command=stop_logging
)
stop_btn.grid(row=0, column=1, padx=5)

clear_btn = tk.Button(
    button_frame,
    text="Clear",
    bg="blue",
    fg="white",
    width=12,
    command=clear_logs
)
clear_btn.grid(row=0, column=2, padx=5)

# ----------------------------
# Input Box
# ----------------------------

label = tk.Label(
    root,
    text="Type Here:",
    font=("Arial", 12)
)
label.pack()

input_box = tk.Entry(
    root,
    width=60,
    font=("Consolas", 13)
)
input_box.pack(pady=8)

input_box.bind("<Key>", key_pressed)

# ----------------------------
# Log Display
# ----------------------------

log_label = tk.Label(
    root,
    text="Logged Keys",
    font=("Arial", 12, "bold")
)
log_label.pack()

text_box = tk.Text(
    root,
    width=80,
    height=16,
    font=("Consolas", 11)
)
text_box.pack(pady=10)

messagebox.showinfo(
    "Notice",
    "This application records only the keys typed inside this application's input box after you press Start."
)

root.mainloop()