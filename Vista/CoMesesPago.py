from tkinter import CENTER, END, messagebox
from tkinter.ttk import Treeview, Style
from customtkinter import CTk, CTkFrame, CTkButton, CTkLabel, CTkToplevel, CTkScrollbar, CTkScrollableFrame
from Vista.Colores import colores
from Modelo.operaciones import Consultar, Pagos
ventana_abierta = False

registros = Consultar()
consultar = Pagos()

class ConsultaMesesPagos():
    def __init__(self, root: CTkToplevel) -> None:
        self.root=root
        pass

    def consultarMesesPagos(self):
        global ventana_abierta 
        if not ventana_abierta:
            ventana_abierta = True
            self.emergente = CTkToplevel()
            self.emergente.geometry("900x700")
            self.emergente.title("Consultas Meses Pagados")
            self.emergente.resizable(False,False)
            self.emergente.focus_force()
            self.emergente.focus_set()
            self.emergente.transient(self.root)
            self.emergente.grab_set()
           
            self.frameMesesPagos(self.emergente)
            self.emergente.protocol("WM_DELETE_WINDOW", lambda: self.cerrar_emergente(self.emergente))
    
    def cerrar_emergente(self, em: CTkToplevel):
        global ventana_abierta
        ventana_abierta = False 
        em.destroy()
    
    def frameTreeView(self):

        self.frameL1 = CTkFrame(self.frame, width=720, height=230, bg_color=colores["c_azulM"], fg_color=colores["c_azulM"])
        self.frameL1.place(x=70, y=100)
        self.frameL1.grid_propagate(False)
        self.frameL1.grid_columnconfigure(0, weight=1)
        self.frameL1.grid_rowconfigure(0, weight=1)

        self.frameL2 = CTkFrame(self.frame, width=720, height=230, bg_color=colores["c_azulM"], fg_color=colores["c_azulM"])#275
        self.frameL2.place(x=70, y=400)#510 90
        self.frameL2.grid_propagate(False)
        self.frameL2.grid_columnconfigure(0, weight=1)
        self.frameL2.grid_rowconfigure(0, weight=1)

    def frameMesesPagos(self, root2:CTkToplevel):
        self.frame = CTkFrame(root2, width=900, height=700, bg_color=colores["c_azulM"], fg_color=colores["c_azulM"])   
        self.frame.place(x=0,y=0)

        self.frameTreeView()

        self.objetosMesesP()

    def llenar_datos(self):
        datos = registros.consultar_estado()
        for row in datos:
            self.lista.insert("", END, text=row[0], values=(row[1], row[2], row[3], row[4], row[5]))
    
    def quitar_registro(self):
        for item in self.lista.get_children():
                self.lista.delete(item)

    def buscar_pago(self):
        select = self.lista.focus()
        self.id = self.lista.item(select, "text")
        cliente = self.lista.item(select, "values")
        if self.id =="" and cliente=="":
            messagebox.showwarning("Consultar", 'Debes seleccionar un elemento.') 
        else:
            valores = str(self.id) + ", " + cliente[1] + ", " + cliente[2] + ", " + cliente[3]
            question = messagebox.askquestion("Consultar", "¿Deseas consultar los pagos del cliente seleccionado?\n" + valores)
            if question == messagebox.YES:
                self.consult_busqueda()
    
    def llenar_busqueda(self):
        datos = consultar.consulta_meses(self.id)
        for row in datos:
            self.lista_2.insert("", END, text=row[0], values=(row[1], row[2], row[3], row[4], row[5], row[6], row[7], row[8], row[9]))
                
    def quitar_busqueda(self):
        for item in self.lista_2.get_children():
                self.lista_2.delete(item)

    def consult_busqueda(self):
        self.quitar_busqueda()
        self.llenar_busqueda()

    def objetosMesesP(self):
        aldia_l = CTkLabel(self.frame, fg_color=colores["c_azulM"], text="Cliente", font= ('Lovelo Black', 40), text_color=colores["c_amarilloL"])
        aldia_l.place(x=374, y=10)

        self.lista = Treeview(self.frameL1, selectmode="browse", columns=("estado", "nombre", "apellido", "cedula", "edad"))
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

        self.llenar_datos()

        barra = CTkScrollbar(self.frameL1, orientation="vertical", height=100, minimum_pixel_length=28, fg_color=colores["c_azulM"])
        barra.grid(row=0,column=1, sticky="ns")

        self.lista.config(yscrollcommand=barra.set)
        barra.configure(command=self.lista.yview)

        bt_buscar = CTkButton(self.frame, height=40, width=100, text="Buscar", font=('Advent Pro Bold',18), fg_color=colores["c_rojoc"], bg_color=colores["c_azulM"], hover_color=colores["c_vinotintoO"], text_color=colores["c_blanco"], corner_radius=12, command=self.buscar_pago)
        bt_buscar.place(x=390, y=337)

        self.lista_2 = Treeview(self.frameL2, selectmode="browse", columns=("cliente", "estado", "meses", "monto", "moneda", "fecha", "pago", "tarjeta", "banco"))
        self.lista_2.column("#0", width=130, stretch=True)
        self.lista_2.column("cliente", width=150, anchor=CENTER, stretch=True)
        self.lista_2.column("estado", width=120, anchor=CENTER, stretch=True)
        self.lista_2.column("meses", width=200, anchor=CENTER, stretch=True)
        self.lista_2.column("monto", width=150, anchor=CENTER, stretch=True)
        self.lista_2.column("moneda", width=170, anchor=CENTER, stretch=True)
        self.lista_2.column("fecha", width=150, anchor=CENTER, stretch=True)
        self.lista_2.column("pago", width=200, anchor=CENTER, stretch=True)
        self.lista_2.column("tarjeta", width=250, anchor=CENTER, stretch=True)
        self.lista_2.column("banco", width=150, anchor=CENTER, stretch=True)
        self.lista_2.heading("#0", text="N° Pago", anchor=CENTER)
        self.lista_2.heading("cliente", text="N° Cliente", anchor=CENTER)
        self.lista_2.heading("estado", text="Estado", anchor=CENTER)
        self.lista_2.heading("meses", text="Mes Cancelado", anchor=CENTER)
        self.lista_2.heading("monto", text="Monto", anchor=CENTER)
        self.lista_2.heading("moneda", text="Moneda", anchor=CENTER)
        self.lista_2.heading("fecha", text="Fecha", anchor=CENTER)
        self.lista_2.heading("pago", text="Tipo de Pago", anchor=CENTER)
        self.lista_2.heading("tarjeta", text="N° Tarjeta", anchor=CENTER)
        self.lista_2.heading("banco", text="Banco", anchor=CENTER)
        self.lista_2.grid(row=0, column=0, sticky="nsew")

        barra_2 = CTkScrollbar(self.frameL2, orientation="vertical", height=100, minimum_pixel_length=28, fg_color=colores["c_azulM"])
        barra_2.grid(row=0, column=1, sticky="ns")
        barra_2.configure(command=self.lista_2.yview)

        barra_3 = CTkScrollbar(self.frameL2, orientation="horizontal", height=18, width=100, minimum_pixel_length=28, fg_color=colores["c_azulM"])
        barra_3.grid(row=1, column=0, sticky="ew")
        barra_3.configure(command=self.lista_2.xview)

        self.lista_2.config(yscrollcommand=barra_2.set, xscrollcommand=barra_3.set)

        style = Style(self.frame)
        font_header = ["verdana",17,"bold"]
        font_rows = ["verdana",14,"normal"]
        style.configure("Treeview",background=colores["c_amarilloc"], fieldbackground=colores["c_amarilloc"], font=font_rows)
        style.configure("Treeview.Heading", font=font_header)