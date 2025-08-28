from tkinter import CENTER, END, LEFT, RIGHT, Y, messagebox
from tkinter.ttk import Treeview, Style
from Modelo.operaciones import Consultar, Eliminar
from customtkinter import CTk, CTkFrame, CTkButton, CTkLabel, CTkToplevel, CTkScrollbar
from Vista.Colores import colores
ventana_abierta = False
registros = Consultar()
eliminar = Eliminar()

class EliminarC():
    def __init__(self, root: CTk) -> None:
        self.root=root
        pass

    def eliminarVent(self):
        global ventana_abierta 
        if not ventana_abierta:
            ventana_abierta = True
            emergente = CTkToplevel()
            emergente.geometry("900x600")
            emergente.title("Eliminar Datos Clientes")
            emergente.resizable(False,False)
            emergente.focus_force()
            emergente.focus_set()
            emergente.transient(self.root)
            emergente.grab_set()
            
            self.frameEliminar(emergente)
            emergente.protocol("WM_DELETE_WINDOW", lambda: self.cerrar_emergente(emergente))
    
    def cerrar_emergente(self, em: CTkToplevel):
        global ventana_abierta
        ventana_abierta = False 
        em.destroy()       
    
    def frameEliminar(self, root2: CTkToplevel):
        self.frame = CTkFrame(root2, width=900, height=600, bg_color=colores["c_amarilloP"], fg_color=colores["c_amarilloP"])
        self.frame.place(x=0,y=0)

        self.frame2 = CTkFrame(self.frame, width=720, height=370, bg_color=colores["c_amarilloP"], fg_color=colores["c_amarilloP"])
        self.frame2.place(x=100, y=100)
        self.frame2.grid_propagate(False)
        self.frame2.grid_columnconfigure(0, weight=1)
        self.frame2.grid_rowconfigure(0, weight=1)

        self.objetosEliminar()
        self.objetoLista()
    
    def llenar_datos(self):
        datos = registros.consultar_estado()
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
    
    def objetosEliminar(self):
        clientes = CTkLabel(self.frame, fg_color=colores["c_amarilloP"], text="Clientes", font= ('Lovelo Black', 35), text_color=colores["c_vinotinto"])
        clientes.place(x=380, y=10)

        bt_eliminar = CTkButton(self.frame, height=40, width=100, text="Eliminar", font=('Advent Pro Bold',18), fg_color=colores["c_azulC"], bg_color=colores["c_amarilloP"], hover_color=colores["c_azulO"], text_color=colores["c_blanco"], corner_radius=12, command=self.delete)
        bt_eliminar.place(x=380, y=540)

    def objetoLista(self):
        self.lista = Treeview(self.frame2, selectmode="browse", columns=("estado", "nombre", "apellido", "cedula", "edad")) #height=20, padding=3,
        self.lista.column("#0", width=70, stretch=False)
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

        barra = CTkScrollbar(self.frame2, orientation="vertical", height=100, minimum_pixel_length=28, fg_color=colores["c_amarilloP"])
        barra.grid(row=0, column=1, sticky="ns")
        self.lista.config(yscrollcommand=barra.set)
        barra.configure(command=self.lista.yview)

        style = Style(self.frame2)
        font_header = ["verdana",18,"bold"]
        font_rows = ["verdana",14,"normal"]
        style.configure("Treeview",background=colores["c_amarillob"], fieldbackground=colores["c_amarillob"], font=font_rows)
        style.configure("Treeview.Heading", font=font_header)

        self.llenar_datos()
