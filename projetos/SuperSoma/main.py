import tkinter as tk
from tkinter import ttk


def somar():
    try:
        valor1 = float(entrada_numero1.get().replace(',', '.'))
        valor2 = float(entrada_numero2.get().replace(',', '.'))
        resultado = valor1 + valor2
        entrada_resultado.config(state='normal')
        entrada_resultado.delete(0, tk.END)
        entrada_resultado.insert(0, str(resultado))
        entrada_resultado.config(state='readonly')
    except ValueError:
        entrada_resultado.config(state='normal')
        entrada_resultado.delete(0, tk.END)
        entrada_resultado.insert(0, 'Entrada inválida')
        entrada_resultado.config(state='readonly')


root = tk.Tk()
root.title('Super Soma')
root.resizable(False, False)
root.geometry('320x180')

frame = ttk.Frame(root, padding=16)
frame.grid(row=0, column=0, sticky='NSEW')

label_numero1 = ttk.Label(frame, text='Número 1:')
label_numero1.grid(row=0, column=0, sticky='W', pady=(0, 8))
entrada_numero1 = ttk.Entry(frame, width=24)
entrada_numero1.grid(row=0, column=1, pady=(0, 8))

label_numero2 = ttk.Label(frame, text='Número 2:')
label_numero2.grid(row=1, column=0, sticky='W', pady=(0, 8))
entrada_numero2 = ttk.Entry(frame, width=24)
entrada_numero2.grid(row=1, column=1, pady=(0, 8))

botao_somar = ttk.Button(frame, text='Somar', command=somar)
botao_somar.grid(row=2, column=0, columnspan=2, sticky='EW', pady=(8, 12))

label_resultado = ttk.Label(frame, text='Resultado:')
label_resultado.grid(row=3, column=0, sticky='W')
entrada_resultado = ttk.Entry(frame, width=24, state='readonly')
entrada_resultado.grid(row=3, column=1)

root.mainloop()
