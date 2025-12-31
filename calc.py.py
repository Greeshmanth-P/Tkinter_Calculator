import tkinter as tk

# Function to update expression
def press(key):
    entry_var.set(entry_var.get() + str(key))

# Function to evaluate expression
def calculate():
    try:
        result = eval(entry_var.get())
        entry_var.set(result)
    except:
        entry_var.set("Error")

# Function to clear entry
def clear():
    entry_var.set("")

# Create main window
root = tk.Tk()
root.title("Calculator")
root.geometry("300x400")
root.resizable(False, False)

entry_var = tk.StringVar()

# Entry widget
entry = tk.Entry(root, textvariable=entry_var, font=("Arial", 18), bd=10, relief="sunken", justify="right")
entry.pack(fill="x", padx=10, pady=10)

# Buttons frame
frame = tk.Frame(root)
frame.pack()

buttons = [
    '7','8','9','/',
    '4','5','6','*',
    '1','2','3','-',
    '0','.','=','+'
]

row = 0
col = 0

for btn in buttons:
    action = lambda x=btn: calculate() if x == '=' else press(x)
    tk.Button(frame, text=btn, width=5, height=2, font=("Arial", 14),
              command=action).grid(row=row, column=col, padx=5, pady=5)
    col += 1
    if col == 4:
        col = 0
        row += 1

# Clear button
tk.Button(root, text="Clear", font=("Arial", 14), width=20, command=clear).pack(pady=10)

root.mainloop()