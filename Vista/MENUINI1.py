import os
from PIL import Image, ImageTk
from tkinter import messagebox
from customtkinter import CTkFrame, CTkButton
from Vista.Colores import colores
from Vista.VENT import Ventana
from Vista.BTI1 import BotonesInicioMenu
from Vista.CM1 import ConsultasMenu
from Vista.Administrador import VentanaAdmin
from Vista.INS1 import Instrucciones

carpeta_p = os.path.dirname(__file__)
carpeta_img = os.path.join(carpeta_p, "imgs")

class MenuInicio_Admin():
    def systemOut(self, root:Ventana):
        out = messagebox.askquestion("Salir", "¿Desea salir del sistema?")
        if out == messagebox.YES:
            root.destroy_ventanas()

    def __init__(self, root:Ventana):
        self.frame = CTkFrame(root, width=900,height=70,bg_color=colores["c_azulM"], fg_color=colores["c_azulM"])

        inicio = BotonesInicioMenu()
        consulta = ConsultasMenu()
        admin = VentanaAdmin(root)
        ins = Instrucciones()

        self.usuario = ImageTk.PhotoImage(Image.open(os.path.join(carpeta_img, "usuario.png")).resize((55, 60)))
        self.bt_usuario = CTkButton(root, image=self.usuario, text="", fg_color="transparent", bg_color=colores["c_azulM"],hover_color=colores["c_azulC"], corner_radius=5 ,width=20, height=45, command= admin.ventanaAdmin)####
        self.bt_usuario.place(x=820, y=13)

        bt_inicio = CTkButton(self.frame, text="inicio", font=('Advent Pro Bold',17), fg_color=colores["c_amarillob"], bg_color=colores["c_azulM"], hover_color=colores["c_amarilloL"],border_color=colores["c_amarillob"],text_color=colores["c_vinotinto"], corner_radius=24, border_width=2, width=30, height=45, command= lambda: inicio.botones_inicio_admin(root))

        bt_consul = CTkButton(self.frame, text="consultas", font=('Advent Pro Bold',17), fg_color=colores["c_amarillob"], bg_color=colores["c_azulM"], hover_color=colores["c_amarilloL"], border_color=colores["c_amarillob"], text_color=colores["c_vinotinto"], corner_radius=24, border_width=2, width=30, height=45, command= lambda: consulta.consultas_menu(root))

        bt_ayuda = CTkButton(self.frame, text="ayuda", font=('Advent Pro Bold',17), fg_color=colores["c_amarillob"], bg_color=colores["c_azulM"], hover_color=colores["c_amarilloL"], border_color=colores["c_amarillob"], text_color=colores["c_vinotinto"], corner_radius=24, border_width=2, width=30, height=45, command= lambda: ins.ventInstrucciones(root))

        bt_salir = CTkButton(self.frame, text="salir", font=('Advent Pro Bold',17), fg_color=colores["c_amarillob"], bg_color=colores["c_azulM"], hover_color=colores["c_amarilloL"], border_color=colores["c_amarillob"], text_color=colores["c_vinotinto"], corner_radius=24, border_width=2, width=30, height=45, command= lambda: self.systemOut(root))

        bt_inicio.place(x=15,y=13)
        bt_consul.place(x=110, y=13)
        bt_ayuda.place(x=240, y=13)
        bt_salir.place(x=350, y=13)
        self.frame.place(x=0,y=0)

class MenuInicio():
    def systemOut(self, root:Ventana):
        out = messagebox.askquestion("Salir", "¿Desea salir del sistema?")
        if out == messagebox.YES:
            root.destroy_ventanas()

    def __init__(self, root:Ventana):
        self.frame = CTkFrame(root, width=900,height=70,bg_color=colores["c_azulM"], fg_color=colores["c_azulM"])

        inicio = BotonesInicioMenu()
        consulta = ConsultasMenu()
        ins = Instrucciones()
       
        self.usuario = ImageTk.PhotoImage(Image.open(os.path.join(carpeta_img, "usuario.png")).resize((55, 60)))
        self.bt_usuario = CTkButton(root, image=self.usuario, text="", fg_color="transparent", bg_color=colores["c_azulM"],hover_color=colores["c_azulC"], corner_radius=5 ,width=20, height=45, state="disabled")
        self.bt_usuario.place(x=820, y=13)

        bt_inicio = CTkButton(self.frame, text="inicio", font=('Advent Pro Bold',17), fg_color=colores["c_amarillob"], bg_color=colores["c_azulM"], hover_color=colores["c_amarilloL"],border_color=colores["c_amarillob"],text_color=colores["c_vinotinto"], corner_radius=24, border_width=2, width=30, height=45, command= lambda: inicio.botones_inicio(root))

        bt_consul = CTkButton(self.frame, text="consultas", font=('Advent Pro Bold',17), fg_color=colores["c_amarillob"], bg_color=colores["c_azulM"], hover_color=colores["c_amarilloL"], border_color=colores["c_amarillob"], text_color=colores["c_vinotinto"], corner_radius=24, border_width=2, width=30, height=45, command= lambda: consulta.consultas_menu(root))

        bt_ayuda = CTkButton(self.frame, text="ayuda", font=('Advent Pro Bold',17), fg_color=colores["c_amarillob"], bg_color=colores["c_azulM"], hover_color=colores["c_amarilloL"], border_color=colores["c_amarillob"], text_color=colores["c_vinotinto"], corner_radius=24, border_width=2, width=30, height=45, command= lambda: ins.ventInstrucciones(root))

        bt_salir = CTkButton(self.frame, text="salir", font=('Advent Pro Bold',17), fg_color=colores["c_amarillob"], bg_color=colores["c_azulM"], hover_color=colores["c_amarilloL"], border_color=colores["c_amarillob"], text_color=colores["c_vinotinto"], corner_radius=24, border_width=2, width=30, height=45, command= lambda: self.systemOut(root))
        
        bt_inicio.place(x=15,y=13)
        bt_consul.place(x=110, y=13)
        bt_ayuda.place(x=240, y=13)
        bt_salir.place(x=350, y=13)
        self.frame.place(x=0,y=0)