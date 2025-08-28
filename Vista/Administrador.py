import os
from customtkinter import CTkToplevel, CTkLabel, CTkFrame, CTkButton, CTkEntry, CTk
from tkinter import CENTER, END, Label, ttk, messagebox
from PIL import Image, ImageTk
from Modelo.operaciones import Registro, Consultar, Eliminar
from Vista.UserB import CrearUser
from Vista.UserC import EliminarUser
from Vista.Colores import colores
from pathlib import Path
ventana_abierta = False
carpeta_p = os.path.dirname(__file__)
carpeta_img = os.path.join(carpeta_p, "imgs")
reg = Registro()
con = Consultar()
elim = Eliminar()

class VentanaAdmin():
    def __init__(self, rot:CTk):
        self.root = rot
        pass

    def iconos(self, vent: CTkToplevel):
        dir = Path(__file__).parent
        icono = dir/"imgs"/"gym2.png"
        vent.iconbitmap(icono)

    def ventanaAdmin(self):
        global ventana_abierta 
        if not ventana_abierta:
            ventana_abierta = True
            self.emergente = CTkToplevel()
            self.emergente.geometry("400x500")
            self.emergente.title("Administrador")
            self.frameAdmin(self.emergente)
            self.emergente.resizable(False,False)
            self.emergente.focus_force()
            self.emergente.focus_set()
            self.emergente.transient(self.root)
            self.emergente.grab_set()

            self.emergente.protocol("WM_DELETE_WINDOW", lambda: self.cerrar_emergente(self.emergente))
    
    def cerrar_emergente(self, em: CTkToplevel):
        global ventana_abierta
        ventana_abierta = False 
        em.destroy()
    
    def salir(self):
        global ventana_abierta 
        ventana_abierta = False 
        self.emergente.destroy()

    def imagenAdmin(self):
        self.admin = ImageTk.PhotoImage(Image.open(os.path.join(carpeta_img, "userBlack.png")).resize((100, 100)))
        self.user = Label(self.frame2, image=self.admin, fg=colores["c_blanco"], bg=colores["c_blanco"],width= 100, height= 100)
        self.user.grid(column=0,row=0)


    def frameAdmin(self, root2: CTkToplevel):
        self.frame = CTkFrame(root2, fg_color=colores["c_blanco"], bg_color=colores["c_blanco"], height=500, width=600)

        self.frame2 = CTkFrame(self.frame, fg_color=colores["c_blanco"], bg_color=colores["c_blanco"], height=100, width=100)
        self.frame2.place(x=160,y=5)

        self.imagenAdmin()
        
        crear = CrearUser(self.emergente)
        eliminarUser = EliminarUser(self.emergente)

        self.admin_label = CTkLabel(self.frame, text="Administrador",font=('Lovelo Black',35))
        self.admin_label.place(x=55,y=85)

        self.create_user_bt = CTkButton(self.frame, text="Crear Usuario", font=('Advent Pro Bold',16), fg_color=colores["c_amarillob"], bg_color=colores["c_blanco"], hover_color=colores["c_amarilloL"],text_color= colores["c_rojo"],corner_radius=20,width= 150, height=80, command=crear.crearUser)
        self.create_user_bt.place(x=120, y= 150)

        self.delete_user_bt = CTkButton(self.frame, text="Eliminar Usuario", font=('Advent Pro Bold',16), fg_color=colores["c_amarillob"], bg_color=colores["c_blanco"], hover_color=colores["c_amarilloL"],text_color= colores["c_rojo"], corner_radius=20, width= 150, height=80, command=eliminarUser.eliminarUser)
        self.delete_user_bt.place(x=120,y=250)

        self.salir_bt = CTkButton(self.frame, text="Salir", font=('Advent Pro Bold',16), fg_color=colores["c_rojoc"], bg_color=colores["c_blanco"], hover_color=colores["c_rojo"],text_color= colores["c_blanco"], corner_radius=20, width= 150, height=80, command=self.salir)
        self.salir_bt.place(x=120, y=350)

        self.frame.place(x=0,y=0) 
