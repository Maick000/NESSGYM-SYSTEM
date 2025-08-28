import os
from customtkinter import CTkToplevel, CTkLabel, CTkFrame, CTkButton, CTkEntry, CTk
from tkinter import CENTER, END, Label, ttk, messagebox
from PIL import Image, ImageTk
from Modelo.operaciones import Registro, Consultar, Eliminar
from Vista.Colores import colores
from Modelo.validaciones import Username, Password
ventana_abierta = False
carpeta_p = os.path.dirname(__file__)
carpeta_img = os.path.join(carpeta_p, "imgs")
reg = Registro()
con = Consultar()
elim = Eliminar()

val_user = Username()
val_password = Password()

class CrearUser():
    def __init__(self, root: CTkToplevel):
        self.root=root
        pass

    def crearUser(self):
        global ventana_abierta 
        if not ventana_abierta:
            ventana_abierta = True
            emergente = CTkToplevel()
            emergente.geometry("300x400")
            emergente.title("Registrar Usuarios")
            self.frameCrearUser(emergente)
            emergente.resizable(False,False)
            emergente.focus_force()
            emergente.focus_set()
            emergente.transient(self.root)
            emergente.grab_set()

            emergente.protocol("WM_DELETE_WINDOW", lambda: self.cerrar_emergente(emergente))
    
    def cerrar_emergente(self, em: CTkToplevel):
        global ventana_abierta
        ventana_abierta = False 
        em.destroy()
    
    def frameCrearUser(self, root2: CTkToplevel):
        self.frame = CTkFrame(root2, fg_color= colores["c_azulCl"],bg_color=colores["c_azulCl"], width=300, height=400)
        
        self.frame2 = CTkFrame(self.frame, fg_color= colores["c_azulCl"],bg_color=colores["c_azulCl"], width=90, height=90)
        self.frame2.place(x=115, y=5)

        self.objCrearUser()

        self.frame.place(x=0, y=0)

    def imgUser(self):
        self.user_create = ImageTk.PhotoImage(Image.open(os.path.join(carpeta_img, "usuario.png")).resize((90, 90)))
        self.user_icon = Label(self.frame2, image=self.user_create, fg=colores["c_azulCl"], bg=colores["c_azulCl"],width=90, height=90)
        self.user_icon.grid(row=0,column=0)
    
    def llenar_usuario(self):
        usuario = self.user_entry.get()
        password = self.password_entry.get()

        if not val_user.validate_user(usuario):
            messagebox.showerror('Registro', "Usuario debe contener minimo de 3 caracteres, sólo minúsculas, puede contener números y un guión bajo al final ( _ )")
        
        if not val_password.validate_pas(password):
            messagebox.showerror('Registro', "Contraseña debe tener un mínimo de 8 caracteres, una mayúscula, seguida de minúsculas, números y un caracter especial al final (*$#@!%)")
        
        if val_user.validate_user(usuario) and val_password.validate_pas(password):
            verifica = reg.inserta_usuario(self.user_entry.get(), self.password_entry.get())
            if verifica == 1:
                messagebox.showinfo("Usuario", "¡Usuario guardado correctamente!")
            else:
                messagebox.showerror("Usuario", "No se pudo registrar el usuario.")

    def objCrearUser(self):
        self.imgUser()
        user_name = CTkLabel(self.frame, text="Usuario", font=('Lovelo Black', 25), fg_color=colores["c_azulCl"], bg_color=colores["c_azulCl"], text_color=colores["c_azulM"])
        user_name.place(x=95, y=70)

        self.user_entry = CTkEntry(self.frame, corner_radius=20, fg_color=colores["c_blanco"], bg_color=colores["c_azulCl"], border_color=colores["c_azulCl"], width=180, height=40)
        self.user_entry.place(x=60, y=120)

        user_password = CTkLabel(self.frame, text="Contraseña", font=('Lovelo Black', 25), fg_color=colores["c_azulCl"], bg_color=colores["c_azulCl"], text_color=colores["c_azulM"])
        user_password.place(x=70, y=180)

        self.password_entry = CTkEntry(self.frame, corner_radius=20, fg_color=colores["c_blanco"], bg_color=colores["c_azulCl"], border_color=colores["c_azulCl"], width=180, height=40)
        self.password_entry.place(x=60, y=220)

        save_bt = CTkButton(self.frame, text= "Guardar", font=('Advent Pro Bold', 15), text_color=colores["c_azulM"], fg_color=colores["c_amarilloL"], hover_color=colores["c_amarillob"], bg_color=colores["c_azulCl"], corner_radius=15, width=80, height=40, command=self.llenar_usuario)#
        save_bt.place(x=105, y= 280)

        return self.user_entry, self.password_entry