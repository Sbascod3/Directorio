import tkinter as tk
from tkinter import messagebox

ventana = None
entrada_nombre = None
entrada_numero = None
etiqueta_estado = None

def construir_interfaz():
    global ventana, entrada_nombre, entrada_numero, etiqueta_estado
    ventana = tk.Tk()
    ventana.title("directorio")

    etiqueta_estado = tk.Label(ventana, text="")
    etiqueta_estado.pack()

    etiqueta_nombre = tk.Label(ventana, text="Nombre:")
    etiqueta_nombre.pack()
    entrada_nombre = tk.Entry(ventana)
    entrada_nombre.pack()

    etiqueta_numero =tk.Label(ventana, text="Numero:")
    etiqueta_numero.pack()
    entrada_numero = tk.Entry(ventana)
    entrada_numero.pack()

    boton_agregar = tk.Button(ventana, text = "Agregar persona")
    boton_agregar.pack()
    
    boton_limpiar = tk.Button(ventana, text = "Limpiar campos")
    boton_limpiar.pack()


def main():
    construir_interfaz()
    ventana.mainloop()

if __name__ == "__main__":
    main()