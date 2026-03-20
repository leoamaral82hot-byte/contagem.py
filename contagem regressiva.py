#contagem regressiva
from math import e
import tkinter as tk

root = tk.Tk()
root.title("Contagem regressiva")
root.geometry("200x150")

tempo = 59
rodando = False

label = tk.Label(root, text="59", font=("Arial", 30))
label.pack(pady=10)

def contar():
    global tempo,rodando
    if rodando:
        if tempo >= 0:
            label.config(text=str(tempo))
            tempo -= 1
            root.after(1000, contar)
def start():
    global rodando
    if not rodando:
        rodando = True
        contar()
def reset():
    global tempo,rodando
    tempo = 59
    rodando = False
    label.config(text="59")

tk.Button(root, text="Start", command=start).pack(side="left", expand=True, fill="x")
tk.Button(root, text="Reset", command=reset).pack(side="right", expand=True, fill="x")

root.mainloop()
