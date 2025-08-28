from customtkinter import CTkFrame, CTkLabel, CTkImage, CTkButton, CTk
import subprocess
from PIL import Image
import os
from Vista.Colores import colores
from Vista.VENT import Ventana

carpeta_p = os.path.dirname(__file__)
carpeta_img = os.path.join(carpeta_p, "imgs")

class Instrucciones():
    def __init__(self) -> None:
        pass

    def ventInstrucciones(self, root:Ventana):
        self.frame = CTkFrame(root, width=900,height=700, bg_color=colores["c_azulM"], fg_color=colores["c_azulM"])
        
        titulo = CTkLabel(self.frame, text="BIENVENIDO AL SISTEMA", font=('Lovelo Black',45), text_color=colores["c_amarillob"])
        
        logo = CTkImage(light_image = Image.open(os.path.join(carpeta_img, "gym2.png")), size=(300, 300)) 
        logo_label = CTkLabel(self.frame, image = logo, bg_color="transparent", text="")
        
        manual = "manualUsuario.pdf"
        bt_manual = CTkButton(self.frame, text="Manual de Usuario", font=('Advent Pro Bold',20), width=140, height=60, bg_color=colores["c_azulM"], fg_color=colores["c_blanco"],hover_color=colores["c_gris"], text_color=colores["c_amarillo"],command= lambda: subprocess.Popen([manual], shell=True))
        
        titulo.place(x=180,y=25)
        logo_label.place(x=300,y=100)
        bt_manual.place(x=367,y=440)
        self.frame.place(x=0,y=70)
