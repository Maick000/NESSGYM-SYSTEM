import os
from customtkinter import CTkToplevel, CTkFrame, CTkButton, CTkScrollbar
from tkinter import messagebox, ttk, END, CENTER
from PIL import Image, ImageTk
from Modelo.operaciones import Registro, Consultar, Eliminar
from Vista.Colores import colores
from Vista.UserB import CrearUser
ventana_abierta = False
carpeta_p = os.path.dirname(__file__)
carpeta_img = os.path.join(carpeta_p, "imgs")
reg = Registro()
con = Consultar()
elim = Eliminar()

class EliminarUser():
    def __init__(self, root: CTkToplevel):
        self.root=root
        pass

    def eliminarUser(self):
        global ventana_abierta 
        if not ventana_abierta:
            ventana_abierta = True
            self.emergente_elm = CTkToplevel()
            self.emergente_elm.geometry("400x400")
            self.emergente_elm.title("Eliminar usuarios")
            self.frameEliminarUser(self.emergente_elm)
            self.emergente_elm.resizable(False,False)
            self.emergente_elm.focus_force()
            self.emergente_elm.focus_set()
            self.emergente_elm.transient(self.root)
            self.emergente_elm.grab_set()

            self.emergente_elm.protocol("WM_DELETE_WINDOW", lambda: self.cerrar_emergente(self.emergente_elm))
    
    def cerrar_emergente(self, em: CTkToplevel):
        global ventana_abierta
        ventana_abierta = False 
        em.destroy()

    def frameEliminarUser(self, root2: CTkToplevel):
        self.frame_elm = CTkFrame(root2, fg_color=colores["c_vinotinto"],bg_color=colores["c_vinotinto"],width=400, height=400)

        self.frameE = CTkFrame(self.frame_elm, width=325, height=260, bg_color=colores["c_amarilloP"], fg_color=colores["c_amarilloP"])
        self.frameE.place(x=40, y=15)
        self.frameE.grid_propagate(False)
        self.frameE.grid_columnconfigure(0, weight=1)
        self.frameE.grid_rowconfigure(0, weight=1)

        self.objetosEliminar()
        self.frame_elm.place(x=0, y=0)

    def quitar_usuarios(self):
        for item in self.show_user.get_children():
                self.show_user.delete(item)

    def llenar_tablas(self):
        datos= con.consultar_usuario()
        for row in datos:
            self.show_user.insert("", END, text=row[0], values=(row[1], row[2]))
    
    def recargar(self):
        self.quitar_usuarios()
        self.llenar_tablas()

    def eliminar(self):
        select = self.show_user.focus()
        id = self.show_user.item(select, "text")
        user_delete = self.show_user.item(select, "values")
        username_delete = user_delete[0]
        password = user_delete[1]
        if id =="" and user_delete=="":
            messagebox.showwarning("Usuario", "¡Debe seleccionar un usuario para eliminarlo!")
        else:
            valores = str(id) + ", " + username_delete + ", " + password 
            question = messagebox.askquestion("Usuario", f"¿Desea eliminar el usuario seleccionado?\n"+ valores)
            if question == messagebox.YES:
                print(id)
                delete = elim.eliminar_usuarios(id,username_delete)
                if delete == 1:
                    messagebox.showinfo("Usuario", "¡Se ha eliminado correctamente!")
                    self.quitar_usuarios()
                    self.llenar_tablas()
                else: 
                    messagebox.showerror("Usuario", "¡No se ha podido eliminar el usuario! Vuelva a intentarlo")

    def imgRecargabot(self):
        self.recarga = ImageTk.PhotoImage(Image.open(os.path.join(carpeta_img, "recarga.png")).resize((20, 20)))
        self.bt_recarga = CTkButton(self.frame_elm, image=self.recarga, text="", fg_color="white", bg_color="white", hover_color=colores["c_gris"], corner_radius=5 ,width=20, height=40, command= self.recargar)
        self.bt_recarga.place(x=315, y=234)

    def objetosEliminar(self):
        crear_user = CrearUser(self.emergente_elm)

        self.show_user = ttk.Treeview(self.frameE, selectmode="browse", columns =("usuario", "contraseña"))
        self.show_user.column("#0", width= 30, minwidth=100)
        self.show_user.column("usuario", width= 90, anchor=CENTER)
        self.show_user.column("contraseña", width= 130, anchor=CENTER)
        self.show_user.heading("#0", text="Id", anchor=CENTER)
        self.show_user.heading("usuario", text="Usuario", anchor=CENTER)
        self.show_user.heading("contraseña", text="Contraseña", anchor=CENTER)

        self.show_user.grid(row=0, column=0, sticky="nsew")
        self.recargar()

        barra = CTkScrollbar(self.frameE, orientation="vertical", height=100, minimum_pixel_length=28, bg_color=colores["c_vinotinto"], fg_color=colores["c_vinotinto"], button_color=colores["c_blanco"], button_hover_color=colores["c_gris"])
        barra.grid(row=0, column=1, sticky="ns")
        self.show_user.config(yscrollcommand=barra.set)
        barra.configure(command=self.show_user.yview)

        style = ttk.Style(self.frame_elm)
        font_header = ["verdana",16,"bold"]
        font_rows = ["verdana",14,"normal"]
        style.configure("Treeview", font=font_rows, rowheight=30)
        style.configure("Treeview.Heading", font=font_header)
        
        delete_bt = CTkButton(self.frame_elm, text="Borrar usuario", font=('Advent Pro Bold', 16), text_color=colores["c_amarilloL"], fg_color=colores["c_blanco"], hover_color=colores["c_gris"], bg_color=colores["c_vinotinto"], corner_radius=15, width=75, height=35, command=self.eliminar)
        delete_bt.place(x=135, y=300)

        create_bt = CTkButton(self.frame_elm, text="Crear usuario", font=('Advent Pro Bold', 16), text_color=colores["c_blanco"], fg_color=colores["c_amarillob"], hover_color=colores["c_amarilloL"], bg_color=colores["c_vinotinto"], corner_radius=15, width=75, height=35, command=crear_user.crearUser)
        create_bt.place(x=140, y=345)

        self.imgRecargabot()