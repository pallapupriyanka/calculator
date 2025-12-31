import tkinter as tk
def press(x):
    entry.insert(tk.END, x)

def clear():
    entry.delete(0, tk.END)

def calc():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

def backspace():
    current = entry.get()
    if current:
        entry.delete(len(current)-1, tk.END)

root = tk.Tk()
root.title("Calculator")
root.geometry("300x400")
root.configure(bg="red")

entry = tk.Entry(root, font=("Segoe UI", 20),
                 bg="green", fg="white",
                 bd=0, justify="right")
entry.grid(row=0, column=0, columnspan=4, padx=12, pady=12, ipady=10)

buttons = [
    "7","8","9","/",
    "4","5","6","*",
    "1","2","3","-",
    "0",".","=","+",
]

r = 1
c = 0
for b in buttons:
    cmd = calc if b == "=" else lambda x=b: press(x)
    tk.Button(root, text=b, command=cmd,
              font=("Segoe UI", 14),
              width=5, height=2,
              bg="blue" if b in "+-*/=" else "gray",
              fg="white", bd=0).grid(row=r, column=c, padx=6, pady=6)
    c += 1
    if c == 4:
        c = 0
        r += 1

tk.Button(root, text="C", command=clear,
          font=("Segoe UI", 12),
          bg="black", fg="white",
          bd=0).grid(row=r, column=0, columnspan=2, sticky="we", padx=6, pady=6)

tk.Button(root, text="⌫", command=backspace,
          font=("Segoe UI", 12),
          bg="black", fg="white",
          bd=0).grid(row=r, column=2, columnspan=2, sticky="we", padx=6, pady=6)

root.mainloop()
