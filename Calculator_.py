import tkinter as tk
import math

def press(key):
    global expression
    if key == "π":
        expression += str(math.pi)
    elif key == "e":
        expression += str(math.e)
    elif key == "√":
        expression += "math.sqrt("
    elif key == "sin":
        expression += "math.sin("
    elif key == "cos":
        expression += "math.cos("
    elif key == "tan":
        expression += "math.tan("
    elif key == "log":
        expression += "math.log10("
    elif key == "ln":
        expression += "math.log("
    elif key == "x!":
        expression += "math.factorial("
    elif key == "xʸ":
        expression += "**"
    elif key == "EXP":
        expression += "math.exp("
    else:
        expression += str(key)
    equation.set(expression)

def equalpress():
    try:
        global expression
        result = str(eval(expression))
        equation.set(result)
        expression = result
    except:
        equation.set("error")
        expression = ""

def clear():
    global expression
    expression = ""
    equation.set("")

root = tk.Tk()
root.title("Scientific Calculator")
root.configure(bg="white")

expression = ""
equation = tk.StringVar()

entry = tk.Entry(root, textvariable=equation, font=("Medici", 20), bd=10, relief="flat", justify="right", bg="white")
entry.grid(row=0, column=0, columnspan=6, ipadx=8, ipady=15, sticky="nsew")

buttons = [
    ["Rad", "Deg", "x!", "(", ")", "%", "AC"],
    ["Inv", "sin", "ln", "7", "8", "9", "÷"],
    ["π", "cos", "log", "4", "5", "6", "×"],
    ["e", "tan", "√", "1", "2", "3", "−"],
    ["Ans", "EXP", "xʸ", "0", ".", "=", "+"]
]

def create_button(text, r, c):
    if text == "=":
        return tk.Button(root, text=text, font=("Medici", 18, "bold"),
                         bg="blue", fg="black",   # 🔹 black "=" symbol
                         activebackground="darkblue", activeforeground="black",
                         relief="flat", command=equalpress)
    elif text == "AC":
        return tk.Button(root, text=text, font=("Medici", 18),
                         bg="lightblue", fg="black",
                         activebackground="skyblue", relief="flat",
                         command=clear)
    else:
        return tk.Button(root, text=text, font=("Medici", 18),
                         bg="lightblue" if not text.isdigit() else "black",
                         fg="black",
                         activebackground="skyblue" if not text.isdigit() else "lightgrey",
                         relief="flat", command=lambda: press(text))


for r, row in enumerate(buttons, start=1):
    for c, char in enumerate(row):
        b = create_button(char, r, c)
        b.grid(row=r, column=c, ipadx=15, ipady=15, sticky="nsew", padx=2, pady=2)

for i in range(6):
    root.columnconfigure(i, weight=1)
for i in range(len(buttons) + 1):
    root.rowconfigure(i, weight=1)

root.mainloop()
