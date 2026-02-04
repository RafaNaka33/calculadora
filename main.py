import tkinter as tk

def adicionar(valor):
    display.insert(tk.END, valor)

def limpar():
    display.delete(0, tk.END)

def calcular():
    try:
        resultado = eval(display.get())
        display.delete(0, tk.END)
        display.insert(tk.END, resultado)
    except:
        display.delete(0, tk.END)
        display.insert(tk.END, "Erro")

janela = tk.Tk()
janela.title("Calculadora")
janela.geometry("300x400")

display = tk.Entry(janela, font=("Arial", 20), justify="right")
display.pack(fill="x", padx=10, pady=10)

botoes = [
    "7","8","9","/",
    "4","5","6","*",
    "1","2","3","-",
    "0",".","=","+"
]

frame = tk.Frame(janela)
frame.pack()

linha = 0
coluna = 0

for botao in botoes:
    if botao == "=":
        cmd = calcular
    else:
        cmd = lambda x=botao: adicionar(x)

    b = tk.Button(frame, text=botao, width=5, height=2,
                  font=("Arial", 14), command=cmd)
    b.grid(row=linha, column=coluna, padx=5, pady=5)

    coluna += 1
    if coluna == 4:
        coluna = 0
        linha += 1

btn_limpar = tk.Button(janela, text="C", font=("Arial", 14),
                       command=limpar)
btn_limpar.pack(fill="x", padx=10, pady=10)

janela.mainloop()
