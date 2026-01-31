from tkinter import *

ventana = Tk()
ventana.title("Ssitema Grid")
ventana.geometry("400x300")

label1 = Label(ventana, text="Fila 0, columna 0")
label2 = Label(ventana, text="Fila 0, columna 1")
label3 = Label(ventana, text="Fila 1, columna 0")
label4 = Label(ventana, text="Fila 1, columna 1")

label1.grid(row=0, column=0, padx=5, pady=5)
label2.grid(row=0, column=1, padx=5, pady=5)
label3.grid(row=1, column=0, padx=5, pady=5)
label4.grid(row=1, column=1, padx=5, pady=5)

entrada = Entry(ventana, font=("Arial",20))
entrada.grid(row=2, column=0,columnspan=4, padx=5, pady=5)

boton1= Button(ventana, text= "Salir",command=ventana.quit)
boton1.grid(row=3, column=0, padx=5, pady=5)

ventana.mainloop()
