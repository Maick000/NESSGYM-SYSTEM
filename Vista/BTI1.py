import os
from PIL import Image, ImageTk
from tkinter import Label
from customtkinter import CTkFrame, CTkButton
from Vista.Colores import colores
from Vista.E1 import EliminarC
from Vista.A1 import ActualizarC
from Vista.R1 import RegistroCliente
from Vista.PA1 import Pagos
from Vista.VENT import Ventana
from Vista.EADM1 import EliminarAdministrador

carpeta_p = os.path.dirname(__file__)
carpeta_img = os.path.join(carpeta_p, "imgs")

class BotonesInicioMenu():
    def __init__(self):
        pass
    
    def imagen_fondo_bot(self):
        self.inicio = ImageTk.PhotoImage(Image.open(os.path.join(carpeta_img, "inicio.jpg")).resize(size=(1400, 900)))
        self.show_inicio = Label(self.frame, image=self.inicio, border=0)
        self.show_inicio.place(bordermode="inside")

    def botones_inicio(self, root:Ventana):
        rc = RegistroCliente(root)
        ac = ActualizarC(root)
        elm = EliminarC(root)
        pg = Pagos(root)

        self.frame = CTkFrame(root, width=900,height=700, bg_color=colores["c_azulM"], fg_color=colores["c_azulM"])
        self.imagen_fondo_bot()
        bt_registrar = CTkButton(self.frame, text="Registrar", font=('Lovelo Black',45), fg_color=colores["c_blanco"], hover_color=colores["c_gris"], bg_color=colores["c_blanco"], text_color=colores["c_amarilloL"], width= 370, height=210, command= rc.registroCliente) 

        bt_actualizar = CTkButton(self.frame, text= "Actualizar", font=('Lovelo Black',45), fg_color=colores["c_blanco"], hover_color=colores["c_gris"], bg_color=colores["c_blanco"], text_color=colores["c_amarilloL"], width= 370, height=210, command= ac.actualizarVent) 

        self.bt_eliminar = CTkButton(self.frame, text= "Eliminar", font=('Lovelo Black',45), fg_color=colores["c_vinotinto"], hover_color=colores["c_vinotintoO"], bg_color=colores["c_vinotinto"], text_color=colores["c_blanco"], width= 370, height=210, command= elm.eliminarVent)

        bt_pago = CTkButton(self.frame, text= "Pago", font=('Lovelo Black',45), fg_color=colores["c_blanco"], hover_color=colores["c_gris"], bg_color=colores["c_blanco"], text_color=colores["c_vinotinto"], width= 370, height=210, command= pg.pagosVent)
        
        bt_registrar.place(x=30, y=25)
        bt_actualizar.place(x=500, y=25)
        self.bt_eliminar.place(x= 30, y=295)
        bt_pago.place(x=500, y=295)
        self.frame.place(x=0,y=70)

    def botones_inicio_admin(self, root:Ventana):
        rc = RegistroCliente(root)
        ac = ActualizarC(root)
        e = EliminarAdministrador(root)
        pg = Pagos(root)

        self.frame = CTkFrame(root, width=900,height=700, bg_color=colores["c_azulM"], fg_color=colores["c_azulM"])
        self.imagen_fondo_bot()
        bt_registrar = CTkButton(self.frame, text="Registrar", font=('Lovelo Black',45), fg_color=colores["c_blanco"], hover_color=colores["c_gris"], bg_color=colores["c_blanco"], text_color=colores["c_amarilloL"], width= 370, height=210, command= rc.registroCliente) 

        bt_actualizar = CTkButton(self.frame, text= "Actualizar", font=('Lovelo Black',45), fg_color=colores["c_blanco"], hover_color=colores["c_gris"], bg_color=colores["c_blanco"], text_color=colores["c_amarilloL"], width= 370, height=210, command= ac.actualizarVent) 

        self.bt_eliminar = CTkButton(self.frame, text= "Eliminar", font=('Lovelo Black',45), fg_color=colores["c_vinotinto"], hover_color=colores["c_vinotintoO"], bg_color=colores["c_vinotinto"], text_color=colores["c_blanco"], width= 370, height=210, command= e.eliminarAdmin)

        bt_pago = CTkButton(self.frame, text= "Pago", font=('Lovelo Black',45), fg_color=colores["c_blanco"], hover_color=colores["c_gris"], bg_color=colores["c_blanco"], text_color=colores["c_vinotinto"], width= 370, height=210, command= pg.pagosVent)
        
        bt_registrar.place(x=30, y=25)
        bt_actualizar.place(x=500, y=25)
        self.bt_eliminar.place(x= 30, y=295)
        bt_pago.place(x=500, y=295)
        self.frame.place(x=0,y=70)
