import os
from PIL import Image, ImageTk
from tkinter import Label
from customtkinter import CTkFrame, CTkButton
from Vista.Colores import colores
from Vista.VENT import Ventana
from Vista.CONPA import ConsultaPagos
from Vista.CONCLI import ConsultaClientes

carpeta_p = os.path.dirname(__file__)
carpeta_img = os.path.join(carpeta_p, "imgs")

class ConsultasMenu():
    def __init__(self):
        pass
    
    def imagen_fondo_bot(self):
        self.inicio = ImageTk.PhotoImage(Image.open(os.path.join(carpeta_img, "inicio.jpg")).resize(size=(1400, 900)))
        self.show_inicio = Label(self.frame, image=self.inicio, border=0)
        self.show_inicio.place(bordermode="inside")

    def consultas_menu(self, root:Ventana):
        self.frame = CTkFrame(root, width=900,height=700, bg_color=colores["c_azulM"], fg_color=colores["c_azulM"])
        self.imagen_fondo_bot()

        cp = ConsultaPagos(root)
        c = ConsultaClientes(root)

        bt_registrar = CTkButton(self.frame, text="PAGOS", font=('Lovelo Black',45), fg_color=colores["c_blanco"], hover_color=colores["c_gris"], bg_color= colores["c_blanco"], text_color=colores["c_amarilloL"], width= 370, height=210, command = cp.consultarPagos)

        bt_actualizar = CTkButton(self.frame, text= "CLIENTES", font=('Lovelo Black',45), fg_color=colores["c_blanco"], hover_color=colores["c_gris"], bg_color= colores["c_blanco"], text_color=colores["c_amarilloL"], width= 370, height=210, command = c.consultarClientes)

        bt_registrar.place(x=30, y=150)
        bt_actualizar.place(x=500, y=150)

        self.frame.place(x=0,y=70)