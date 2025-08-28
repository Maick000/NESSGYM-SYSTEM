import os
from PIL import Image
from tkinter import Label
from customtkinter import CTk, CTkImage, CTkLabel

carpeta_p = os.path.dirname(__file__)
carpeta_img = os.path.join(carpeta_p, "imgs")

class Ventana(CTk):
    def __init__(self):
        width =900
        height =600
        super().__init__()
        self.iconos()    
        self.resizable(False, False)
        self.protocol("WM_DELETE_WINDOW", lambda:None)
        self.title("NessGym")
        self.width_window = self.winfo_screenwidth()
        self.height_window = self.winfo_screenheight()
        self.c_x = int((self.width_window/2) - (width/2))+100
        self.c_y = int(self.height_window/2) - (height/2)
        self.geometry(f"{width}x{height}+{self.c_x}+{self.c_y}")

    def destroy_ventanas(self):
        self.destroy()    

    def iconos(self):
        self.iconbitmap("Vista/imgs/gym2.ico")

    def create_img(self):
        self.bg = CTkImage(light_image = Image.open(os.path.join(carpeta_img, "fondoo_o.jpg")), size= (1500, 900))
        self.show_bg = CTkLabel(self, image=self.bg)
        self.show_bg.place(bordermode="inside")