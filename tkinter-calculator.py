from tkinter import *

root = Tk()
root.title("Calculator")
root.geometry("270x200")
root.configure(bg="light green")

expr = ""
display = StringVar()

def press(key):
    global expr
    expr += str(key)
    display.set(expr)

def calculate():
    global expr
    try:
        display.set(str(eval(expr)))
        expr = str(eval(expr))
    except:
        display.set("error")
        expr = ""

def clear():
    global expr
    expr = ""
    display.set("")

entry = Entry(root, textvariable=display)
entry.grid(row=0, column=0, columnspan=4, ipadx=70)

for i in range(10):
    row_val = (i - 1) // 3 + 1 if i != 0 else 4
    col_val = (i - 1) % 3 if i != 0 else 0
    Button(root, text=str(i), command=lambda i=i: press(i), height=1, width=7).grid(row=row_val, column=col_val)

operators = ["+", "-", "*", "/"]
for i, op in enumerate(operators):
    Button(root, text=op, command=lambda op=op: press(op), height=1, width=7).grid(row=i + 1, column=3)

Button(root, text=".", command=lambda: press("."), height=1, width=7).grid(row=4, column=1)
Button(root, text="=", command=calculate, height=1, width=7).grid(row=4, column=2)
Button(root, text="Clear", command=clear, height=1, width=7).grid(row=4, column=0)

root.mainloop()