from tkinter import CENTER, END, messagebox
from tkinter.ttk import Treeview, Style
from customtkinter import CTk, CTkFrame, CTkButton, CTkLabel, CTkToplevel, CTkScrollbar, CTkScrollableFrame
from Vista.Colores import colores
from Vista.R1 import RegistroCliente
from Modelo.operaciones import Actualizar, Consultar
actualizar = Actualizar()
consultar = Consultar()
ventana_abierta = False

class ActualizarC():
    def __init__(self, root: CTk) -> None:
        self.root=root
        pass

    def actualizarVent(self):
        global ventana_abierta 
        if not ventana_abierta:
            ventana_abierta = True
            self.emergente = CTkToplevel()
            self.emergente.geometry("900x600")
            self.emergente.title("Actualizar Datos")
            self.emergente.resizable(False,False)
            self.emergente.focus_force()
            self.emergente.focus_set()
            self.emergente.transient(self.root)
            self.emergente.grab_set()

            self.frameActualizar(self.emergente)
            self.emergente.protocol("WM_DELETE_WINDOW", lambda: self.cerrar_emergente(self.emergente))
    
    def cerrar_emergente(self, em: CTkToplevel):
        global ventana_abierta
        ventana_abierta = False 
        em.destroy()       
    
    def frameActualizar(self, root2: CTkToplevel):
        self.frame = CTkFrame(master=root2, width=900, height=600, bg_color=colores["c_azulM"], fg_color=colores["c_azulM"])
        
        self.frameT = CTkFrame(self.frame, width=720, height=370, bg_color=colores["c_amarilloP"], fg_color=colores["c_amarilloP"])##
        self.frameT.place(x=100, y=100)
        self.frameT.grid_propagate(False)
        self.frameT.grid_columnconfigure(0, weight=1)
        self.frameT.grid_rowconfigure(0, weight=1)

        self.lista1Actualizar()
        self.frame.place(x=0,y=0)
        

    def llenar_datos(self):
        datos = consultar.consultar_estado()
        for row in datos:
            self.lista.insert("", END, text=row[0], values=(row[1], row[2], row[3], row[4], row[5], row[6], row[7], row[8], row[9], row[10], row[11], row[12]))
    
    def quitar_registro(self):
        for item in self.lista.get_children():
                self.lista.delete(item)

    def buscar_datos(self):
        self.historial = consultar.consultar_historial(self.id)
        for row in self.historial:
            self.historial_l=(row[0], row[1], row[2], row[3], row[4], row[5], row[6], row[7], row[8], row[9], row[10], row[11], row[12], row[13])

        self.embarazo = consultar.consultar_embarazo(self.id)
        for row in self.embarazo:
            self.embarazo_l=(row[0], row[1], row[2])

    def actualizar(self):
        select = self.lista.focus()
        self.id = self.lista.item(select, "text")
        self.cliente = self.lista.item(select, "values")
        if self.id =="" and self.cliente=="":
            messagebox.showwarning("Actualizar", 'Debes seleccionar un elemento.') 
        else:
            valores = str(self.id) + ", " + self.cliente[1] + ", " + self.cliente[2] + ", " + self.cliente[3]
            question = messagebox.askquestion("Actualizar", "¿Deseas actualizar el registro seleccionado?\n" + valores)
            if question == messagebox.YES:
                self.ventanaR() 
                self.buscar_datos()
            
                if self.id == self.historial_l[0]:
                    self.acr.setRegistro(self.cliente[1], self.cliente[2], self.cliente[3], self.cliente[4], self.cliente[5], self.cliente[6], self.cliente[7], self.cliente[8], self.cliente[9], self.cliente[10], self.cliente[11], self.historial_l[2], self.historial_l[3], self.historial_l[4], self.historial_l[5], self.historial_l[6], self.historial_l[7], self.historial_l[8], self.historial_l[9], self.historial_l[10], self.historial_l[11], self.historial_l[12], self.historial_l[13])
                if self.historial_l[13] == "si" and self.id == self.embarazo_l[0]:
                        self.acr.setEmbarazo(self.embarazo_l[2])
                        self.acr.boton_modificar_embarazo(self.id)
                self.acr.botones_modifica(self.id)
               

    def lista1Actualizar(self):
        clientes = CTkLabel(self.frame, fg_color=colores["c_azulM"], text="Clientes", font= ('Lovelo Black', 35), text_color=colores["c_amarillob"])
        clientes.place(x=380, y=10)

        self.lista = Treeview(self.frameT, selectmode="browse", columns=("estado", "nombre", "apellido", "cedula", "edad"))
        self.lista.column("#0", width=150, stretch=True)
        self.lista.column("estado", width=150, anchor=CENTER, stretch=True)
        self.lista.column("nombre", width=150, anchor=CENTER, stretch=True)
        self.lista.column("apellido", width=150, anchor=CENTER, stretch=True)
        self.lista.column("cedula", width=150, anchor=CENTER, stretch=True)
        self.lista.column("edad", width=150, anchor=CENTER, stretch=True)
        self.lista.heading("#0", text="N°", anchor=CENTER)
        self.lista.heading("estado", text="Estado", anchor=CENTER)
        self.lista.heading("nombre", text="Nombre", anchor=CENTER)
        self.lista.heading("apellido", text="Apellido", anchor=CENTER)
        self.lista.heading("cedula", text="C.I.", anchor=CENTER)
        self.lista.heading("edad", text="Edad", anchor=CENTER)
        self.lista.grid(row=0, column=0, sticky="nsew")

        barra = CTkScrollbar(self.frameT, orientation="vertical", height=100, minimum_pixel_length=28, bg_color=colores["c_azulM"], fg_color=colores["c_azulM"])
        barra.grid(row=0, column=1, sticky="ns")
        self.lista.config(yscrollcommand=barra.set)
        barra.configure(command=self.lista.yview)

        self.llenar_datos()

        style = Style(self.frame)
        font_header = ["verdana",18,"bold"]
        font_rows = ["verdana",14,"normal"]
        style.configure("Treeview",background=colores["c_amarillob"], fieldbackground=colores["c_amarillob"], font=font_rows)
        style.configure("Treeview.Heading", font=font_header)

        bt_actualizar = CTkButton(self.frame, height=40, width=100, text="Actualizar", font=('Advent Pro Bold',18), fg_color=colores["c_azulC"], bg_color=colores["c_azulM"], hover_color=colores["c_azulO"], text_color=colores["c_blanco"], corner_radius=12, command=self.actualizar)
        bt_actualizar.place(x=380, y=540)

    def ventanaR(self):
        self.ventanaRegistro(self.emergente)
    
    def ventanaRegistro(self, root3: CTkToplevel):
        self.acr = RegistroCliente(root3)
        self.acr.registroCliente()
