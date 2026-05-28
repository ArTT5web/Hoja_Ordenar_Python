# Calculadora con interfaz gráfica usando Tkinter

import tkinter as tk
from tkinter import messagebox

# Funciones de operaciones
def sumar(a, b):
    return a + b

def restar(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b == 0:
        return "Error: no se puede dividir entre cero"
    return a / b

# Función principal
def calcular(operacion):
    try:
        num1 = float(entrada1.get())
        num2 = float(entrada2.get())

        if operacion == "sumar":
            resultado = sumar(num1, num2)

        elif operacion == "restar":
            resultado = restar(num1, num2)

        elif operacion == "multiplicar":
            resultado = multiplicar(num1, num2)

        elif operacion == "dividir":
            resultado = dividir(num1, num2)

        etiqueta_resultado.config(text="Resultado: " + str(resultado))

    except ValueError:
        messagebox.showerror("Error", "Ingresa números válidos")

# Crear ventana
ventana = tk.Tk()
ventana.title("Calculadora")
ventana.geometry("300x300")

# Título
titulo = tk.Label(ventana, text="CALCULADORA", font=("Arial", 16))
titulo.pack(pady=10)

# Entrada 1
entrada1 = tk.Entry(ventana)
entrada1.pack(pady=5)

# Entrada 2
entrada2 = tk.Entry(ventana)
entrada2.pack(pady=5)

# Botones
boton_sumar = tk.Button(
    ventana,
    text="Sumar",
    command=lambda: calcular("sumar")
)
boton_sumar.pack(pady=5)

boton_restar = tk.Button(
    ventana,
    text="Restar",
    command=lambda: calcular("restar")
)
boton_restar.pack(pady=5)

boton_multiplicar = tk.Button(
    ventana,
    text="Multiplicar",
    command=lambda: calcular("multiplicar")
)
boton_multiplicar.pack(pady=5)

boton_dividir = tk.Button(
    ventana,
    text="Dividir",
    command=lambda: calcular("dividir")
)
boton_dividir.pack(pady=5)

# Resultado
etiqueta_resultado = tk.Label(ventana, text="Resultado: ")
etiqueta_resultado.pack(pady=10)

# Ejecutar ventana
ventana.mainloop()
