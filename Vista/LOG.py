import os
from tkinter import Label, messagebox, END
from PIL import Image, ImageTk
from customtkinter import CTk, CTkFrame, CTkButton, CTkLabel, CTkEntry, CTkCheckBox, IntVar
from Vista.Colores import colores
from Modelo.conexion import access
from Modelo.validaciones import Username, Password
from Vista.eliminar_ventanas import destroy_root
from Controlador.contr_admin import inicio_admin
from Controlador.contr_user import inicio_user

carpeta_p = os.path.dirname(__file__)
carpeta_img = os.path.join(carpeta_p, "imgs")
estado = False

class Login(CTk):
    def __init__(self):
        global estado
        estado = True
        width =700
        height =600
        super().__init__()
        self.resizable(False, False)
        self.width_window = self.winfo_screenwidth()
        self.height_window = self.winfo_screenheight()
        self.c_x = int((self.width_window/2) - (width/2))+100
        self.c_y = int(self.height_window/2) - (height/2)
        self.geometry(f"{width}x{height}+{self.c_x}+{self.c_y}")
        self.title("Inicio de sesión")
        self.create_img()

    def create_img(self):
        self.bg = ImageTk.PhotoImage(Image.open(os.path.join(carpeta_img, "fondoo_o.jpg")).resize((1500, 900)))
        self.show_bg = Label(self, image=self.bg, border=0)
        self.show_bg.place(bordermode="inside")

class widgets():
    def __init__(self, log:Login):
        self.frame_login(log)

    def destruir(self):
        eliminar = destroy_root()
        eliminar.destroy_ventanas(log)

    def inicio(self):
        id = self.id[0][0]
        if id == 1:
            inicio_admin()
        elif id > 1:
            inicio_user()
    
    def ingresar(self):
        confirmacion = access()
        username = Username()
        password = Password()
        usuario = self.user_entry.get()
        contr = self.password_entry.get()
        if usuario =="" and contr =="":
            messagebox.showerror("Iniciar", 'Debe ingresar un usuario y contraseña.')
        if usuario !="" and contr !="":
            self.id = confirmacion.consult(usuario, contr)
            if self.id:
                self.destruir()
                self.inicio()
            elif not self.id:
                messagebox.showerror("Iniciar", 'Usuario o contraseña incorrectos, intentelo de nuevo.')
    
    def frame_login(self, log:Login):
        self.frame = CTkFrame(log, width=470, height=450, bg_color=colores["c_blanco"], fg_color=colores["c_blanco"])

        self.title_sub1 = CTkLabel(self.frame, text="INICIO DE SESIÓN", font=('Lovelo Black',32), width=80, height=20, text_color=colores["c_azult"])
        self.user_label = CTkLabel(self.frame, text="Usuario:",width=20,height=10,font=('Advent Pro Bold',23),text_color=colores["c_rojo"])
        self.user_entry = CTkEntry(self.frame, placeholder_text= "Ej: user0-...", font= ('Advent Pro Bold', 16), placeholder_text_color = colores["c_blanco"], border_color= colores["c_azule"], fg_color= colores["c_azule"], bg_color= colores["c_blanco"], width= 220, height= 40, corner_radius= 24)
        self.password_label = CTkLabel(self.frame, text="Contraseña:",width=20,height=10,font=('Advent Pro Bold',23),text_color=colores["c_rojo"])
        self.password_entry = CTkEntry(self.frame, placeholder_text= "Ej: User01@", font= ('Advent Pro Bold', 16), placeholder_text_color = colores["c_blanco"], border_color= colores["c_azule"], fg_color= colores["c_azule"], bg_color= colores["c_blanco"], width= 220, height= 40,corner_radius= 24)
        self.password_entry.bind("<Button-1>", command=lambda e: self.password_entry.delete(0, END))
        self.password_entry.configure(show="*")
        self.show = IntVar()
        self.show_password = CTkCheckBox(self.frame, text="Mostrar Contraseña", font=('Advent Pro Bold',16), fg_color=colores["c_blanco"], border_color = colores["c_amarillob"], hover_color= colores["c_amarilloL"], checkmark_color= colores["c_amarilloL"], variable=self.show, command=self.mostrar_password)
        self.bt_load = CTkButton(self.frame, text="Ingresar", font = ('LeagueSpartan-Bold',14), border_color=colores["c_amarillo"], bg_color= colores["c_blanco"], fg_color=colores["c_blanco"], hover_color=colores["c_amarillo"], corner_radius=24, border_width=2, height=40, text_color=colores["c_azult"], command = self.ingresar)

        self.title_sub1.place(x=105,y=40)
        self.user_label.place(x=190,y=110)
        self.user_entry.place(x=120, y=150)
        self.password_label.place(x=180, y=210)
        self.password_entry.place(x=120, y=250)
        self.show_password.place(x=150, y=310)
        self.bt_load.place(x=160, y=360)

        self.frame.place(x=110,y=80)

    def mostrar_password(self):
        get_show = self.show.get()
        if get_show == 1:
            self.password_entry.bind(command=lambda e: self.password_entry.delete(0, END))
            self.password_entry.configure(show="")
        if get_show ==0:
            self.password_entry.bind(command=lambda e: self.password_entry.delete(0, END))
            self.password_entry.configure(show="*")

log = Login()
log.iconbitmap("Vista/imgs/gym2.ico")