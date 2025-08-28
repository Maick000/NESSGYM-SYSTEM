from tkinter import CENTER, END, messagebox
from customtkinter import CTk, CTkLabel, CTkButton, CTkFrame, CTkScrollbar
from tkinter.ttk import Treeview, Style
from Modelo.operaciones import Consultar, Eliminar, Inactivos
from customtkinter import CTk, CTkFrame, CTkButton, CTkLabel, CTkToplevel, CTkScrollbar, CTkTabview
from Vista.Colores import colores
from PIL import ImageTk, Image
import os
ventana_abierta = False
registros = Consultar()
eliminar = Eliminar()
inactivos = Inactivos()

class EliminarAdministrador():
    def __init__(self, root: CTk) -> None:
        self.root=root
        pass

    def eliminarAdmin(self):
        global ventana_abierta 
        if not ventana_abierta:
            ventana_abierta = True
            emergente = CTkToplevel()
            emergente.geometry("900x600")
            emergente.title("Eliminar Datos Clientes")
            self.frameEliminar(emergente)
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

    def cargarImagenes(self):
        carpeta_p = os.path.dirname(__file__)
        carpeta_img = os.path.join(carpeta_p, "imgs")
        self.recarga = ImageTk.PhotoImage(Image.open(os.path.join(carpeta_img, "recarga.png")).resize((30, 30)))   

    def llenar_datos(self):
        datos= registros.consultar_estado()
        for row in datos:
            self.lista.insert("", END, text=row[0], values=(row[1], row[2], row[3], row[4], row[5], row[6]))  

    def quitar_registro(self):
        for item in self.lista.get_children():
                self.lista.delete(item)

    def delete(self):
        select = self.lista.focus()
        id = self.lista.item(select, "text")
        cliente = self.lista.item(select, "values")
        if id =="" and cliente=="":
            messagebox.showwarning("Eliminar", 'Debes seleccionar un elemento.') 
        else:
            ci = cliente[3]
            valores = str(id) + ", " + cliente[1] + ", " + cliente[2] + ", " + ci
            question = messagebox.askquestion("Eliminar", "¿Deseas eliminar el registro seleccionado?\n" + valores)
            if question == messagebox.YES:
                delete = eliminar.desactivar_registros(id, ci)
                if delete == 1:
                    messagebox.showinfo("Eliminar", '¡Elemento eliminado correctamente!')
                    self.quitar_registro()
                    self.llenar_datos()
                else: 
                    messagebox.showerror("Eliminar", 'No fue posible eliminar el elemento. Vuelva a intentarlo.')
    
    def frameEliminar(self, root2: CTkToplevel):
        self.frameE = CTkFrame(root2, width=900, height=600, bg_color=colores["c_amarilloP"], fg_color=colores["c_amarilloP"])
        self.frameE.place(x=0,y=0) 
    
        self.objetosEliminar()
        self.framePapelera()

    def recargar_datos(self):
        self.quitar_registro()
        self.llenar_datos()

    def objetosEliminar(self):
        self.cargarImagenes()
        self.menu = CTkTabview(self.frameE, fg_color=colores["c_amarilloP"], segmented_button_fg_color=colores["c_amarilloP"], segmented_button_selected_color=colores["c_azulC"],segmented_button_selected_hover_color=colores["c_azul_gris"], segmented_button_unselected_color=colores["c_azul_gris"], segmented_button_unselected_hover_color=colores["c_azulC"], text_color=colores["c_blanco"], width=900, height=600)
        self.menu.place(x= 0, y= 0)
        self.menu.add("Eliminar")
        self.menu.add("Papelera")

        self.frame_eliminar = CTkFrame(master=self.menu.tab("Eliminar"), width=880, height=540, fg_color=colores["c_amarilloP"])
        self.frame_eliminar.place(x=0, y=0)

        self.clientes = CTkLabel(self.frame_eliminar, fg_color=colores["c_amarilloP"], text="Clientes", font= ('Lovelo Black', 35), text_color=colores["c_vinotinto"])
        self.clientes.place(x=365, y=5)
 
        self.frameE2 = CTkFrame(self.frame_eliminar, width=720, height=370, bg_color=colores["c_amarilloP"], fg_color=colores["c_amarilloP"])
        self.frameE2.place(x=100, y=75)
        self.frameE2.grid_propagate(False)
        self.frameE2.grid_columnconfigure(0, weight=1)
        self.frameE2.grid_rowconfigure(0, weight=1)

        self.lista = Treeview(self.frameE2, selectmode="browse", columns=("estado", "nombre", "apellido", "cedula", "edad"))
        self.lista.column("#0", width=70, stretch=True)
        self.lista.column("estado", width=140, anchor=CENTER, stretch=True)
        self.lista.column("nombre", width=200, anchor=CENTER, stretch=True)
        self.lista.column("apellido", width=200, anchor=CENTER, stretch=True)
        self.lista.column("cedula", width=150, anchor=CENTER, stretch=True)
        self.lista.column("edad", width=117, anchor=CENTER, stretch=True)
        self.lista.heading("#0", text="N°", anchor=CENTER)
        self.lista.heading("estado", text="Estado", anchor=CENTER)
        self.lista.heading("nombre", text="Nombre", anchor=CENTER)
        self.lista.heading("apellido", text="Apellido", anchor=CENTER)
        self.lista.heading("cedula", text="C.I.", anchor=CENTER)
        self.lista.heading("edad", text="Edad", anchor=CENTER)
        self.lista.grid(row=0, column=0, sticky="nsew")

        self.barra = CTkScrollbar(self.frameE2, orientation="vertical", height=100, minimum_pixel_length=28, fg_color=colores["c_blanco"])
        self.barra.grid(row=0, column=1, sticky="ns")
        self.lista.config(yscrollcommand=self.barra.set)
        self.barra.configure(command=self.lista.yview)

        style = Style(self.frame_eliminar)
        font_header = ["verdana",18,"bold"]
        font_rows = ["verdana",14,"normal"]
        style.configure("Treeview", background=colores["c_amarillob"], fieldbackground=colores["c_amarillob"],font=font_rows)
        style.configure("Treeview.Heading",background=colores["c_amarilloL"],font=font_header)

        self.llenar_datos()

        bt_eliminar = CTkButton(self.frame_eliminar, height=40, width=100, text="Eliminar", font=('Advent Pro Bold',18), fg_color=colores["c_azulC"], bg_color=colores["c_blanco"], hover_color=colores["c_azulO"], text_color=colores["c_blanco"], corner_radius=12, command=self.delete)
        bt_eliminar.place(x=393, y=500)

        bt_recarga = CTkButton(self.frame_eliminar, image=self.recarga, text="", fg_color="transparent", hover_color=colores["c_gris"], corner_radius=5 ,width=20, height=45, command= self.recargar_datos)
        bt_recarga.place(x=110, y=5)
    
    def llenar_inactivos(self):
        datos= inactivos.consultar_inactivos()
        for row in datos:
            self.lista_i.insert("", END, text=row[0], values=(row[1], row[2], row[3], row[4], row[5], row[6]))

    def quitar_inactivos(self):
        for item in self.lista_i.get_children():
                self.lista_i.delete(item)

    def recargar(self):
        self.quitar_inactivos()
        self.llenar_inactivos()

    def delete_final(self):
        selected = self.lista_i.focus()
        id_i = self.lista_i.item(selected, "text")
        cliente_i = self.lista_i.item(selected, "values")
        if id_i =="" and cliente_i=="":
            messagebox.showwarning("Eliminar", 'Debes seleccionar un elemento.') 
        else:
            ci = cliente_i[3]
            valores = str(id_i) + ", " + cliente_i[1] + ", " + cliente_i[2] + ", " + ci
            question = messagebox.askquestion("Eliminar", "¿Deseas eliminar el registro seleccionado permanentemente?\n" + valores)
            if question == messagebox.YES:
                delete = eliminar.eliminar_registros(id_i, ci)
                if delete == 1:
                    messagebox.showinfo("Eliminar", '¡Elemento eliminado correctamente!')
                    self.quitar_inactivos()
                    self.llenar_inactivos()
                else: 
                    messagebox.showerror("Eliminar", 'No fue posible eliminar el elemento. Vuelva a intentarlo.')
    
    def activar_reg(self):
        select = self.lista_i.focus()
        id_i = self.lista_i.item(select, "text")
        cliente_i = self.lista_i.item(select, "values")
        if id_i =="" and cliente_i=="":
            messagebox.showwarning("Habilitar", 'Debes seleccionar un elemento.') 
        else:
            ci = cliente_i[3]
            valores = str(id_i) + ", " + cliente_i[1] + ", " + cliente_i[2] + ", " + ci
            question = messagebox.askquestion("Habilitar", "¿Deseas habilitar el registro seleccionado nuevamente?\n" + valores)
            if question == messagebox.YES:
                activar = inactivos.activar_registros(id_i, ci)
                if activar == 1:
                    messagebox.showinfo("Habilitar", '¡Elemento habilitado correctamente!')
                    self.quitar_inactivos()
                    self.llenar_inactivos()
                else: 
                    messagebox.showerror("Habilitar", 'No fue posible habilitar el elemento. Vuelva a intentarlo.')

    def framePapelera(self):
        self.frame_papelera = CTkFrame(master=self.menu.tab("Papelera"), width=880, height=540, fg_color=colores["c_amarilloP"])
        self.frame_papelera.place(x=0, y=0)
        self.frameP = CTkFrame(self.frame_papelera, width=720, height=370, bg_color=colores["c_amarilloP"], fg_color=colores["c_amarilloP"])
        self.frameP.place(x=100, y=75)
        self.frameP.grid_propagate(False)
        self.frameP.grid_columnconfigure(0, weight=1)
        self.frameP.grid_rowconfigure(0, weight=1)

        self.objetosPapelera()

    def objetosPapelera(self):
        self.cargarImagenes()
        clientes = CTkLabel(self.frame_papelera, fg_color=colores["c_amarilloP"], text="Clientes desactivos", font= ('Lovelo Black', 35), text_color=colores["c_vinotinto"])
        clientes.place(x=290, y=5)

        self.lista_i = Treeview(self.frameP, selectmode="browse", columns=("estado", "nombre", "apellido", "cedula", "edad"))
        self.lista_i.column("#0", width=70, stretch=True)
        self.lista_i.column("estado", width=140, anchor=CENTER, stretch=True)
        self.lista_i.column("nombre", width=200, anchor=CENTER, stretch=True)
        self.lista_i.column("apellido", width=200, anchor=CENTER, stretch=True)
        self.lista_i.column("cedula", width=150, anchor=CENTER, stretch=True)
        self.lista_i.column("edad", width=117, anchor=CENTER, stretch=True)
        self.lista_i.heading("#0", text="N°", anchor=CENTER)
        self.lista_i.heading("estado", text="Estado", anchor=CENTER)
        self.lista_i.heading("nombre", text="Nombre", anchor=CENTER)
        self.lista_i.heading("apellido", text="Apellido", anchor=CENTER)
        self.lista_i.heading("cedula", text="C.I.", anchor=CENTER)
        self.lista_i.heading("edad", text="Edad", anchor=CENTER)
        self.lista_i.grid(row=0, column=0, sticky="nsew")

        self.llenar_inactivos()

        self.barra_i = CTkScrollbar(self.frameP, orientation="vertical", height=100, minimum_pixel_length=28, fg_color=colores["c_blanco"])
        self.barra_i.grid(row=0, column=1, sticky="ns")
        self.lista_i.config(yscrollcommand=self.barra_i.set)
        self.barra_i.configure(command=self.lista_i.yview)

        style = Style(self.frame_papelera)
        font_header = ["verdana",18,"bold"]
        font_rows = ["verdana",14,"normal"]
        style.configure("Treeview", background=colores["c_amarillob"], fieldbackground=colores["c_amarillob"],font=font_rows)
        style.configure("Treeview.Heading",background=colores["c_amarilloL"],font=font_header)

        bt_recarga = CTkButton(self.frame_papelera, image=self.recarga, text="", fg_color="transparent", hover_color=colores["c_gris"], corner_radius=5 ,width=20, height=45, command= self.recargar)
        bt_recarga.place(x=110, y=5)

        bt_eliminar = CTkButton(self.frame_papelera, height=40, width=100, text="Eliminar", font=('Advent Pro Bold',18), fg_color=colores["c_azulC"], bg_color=colores["c_blanco"], hover_color=colores["c_azulO"], text_color=colores["c_blanco"], corner_radius=12, command=self.delete_final)
        bt_eliminar.place(x=333, y=500)
        bt_habilitar = CTkButton(self.frame_papelera, height=40, width=100, text="Activar", font=('Advent Pro Bold',18), fg_color=colores["c_amarilloL"], bg_color=colores["c_blanco"], hover_color=colores["c_amarillob"], text_color=colores["c_azulM"], corner_radius=12, command=self.activar_reg)
        bt_habilitar.place(x=443, y=500)
