from tkinter import CENTER, END, messagebox
from tkinter.ttk import Treeview, Style
from customtkinter import CTk, CTkFrame, CTkButton, CTkLabel, CTkToplevel, CTkScrollbar, CTkScrollableFrame
from Vista.Colores import colores
from Modelo.operaciones import Pagos

ventana_abierta = False
consultar = Pagos()

class ConsultaMensualidades():
    def __init__(self, root: CTkToplevel) -> None:
        self.root=root
        pass

    def consultarPagos(self):
        global ventana_abierta 
        if not ventana_abierta:
            ventana_abierta = True
            self.emergente = CTkToplevel()
            self.emergente.geometry("900x650")
            self.emergente.title("Consultas Estado Clientes")
            self.emergente.resizable(False,False)
            self.emergente.focus_force()
            self.emergente.focus_set()
            self.emergente.transient(self.root)
            self.emergente.grab_set()

            self.frameMens(self.emergente)
            self.emergente.protocol("WM_DELETE_WINDOW", lambda: self.cerrar_emergente(self.emergente))
    
    def cerrar_emergente(self, em: CTkToplevel):
        global ventana_abierta
        ventana_abierta = False 
        em.destroy()
    
    def frameMens(self, root2 : CTkToplevel):
        self.frame = CTkFrame(root2, width=900, height=650, bg_color=colores["c_azulO"], fg_color=colores["c_azulO"])   
        self.frame.place(x=0,y=0)

        self.listaF1 = CTkFrame(self.frame, width=740, height=240, bg_color=colores["c_azulO"], fg_color=colores["c_azulO"])
        self.listaF1.place(x=80, y=69)
        self.listaF1.grid_propagate(False)
        self.listaF1.grid_columnconfigure(0, weight=1)
        self.listaF1.grid_rowconfigure(0, weight=1)

        self.listaF2 = CTkFrame(self.frame, width=790, height=240, bg_color=colores["c_azulO"], fg_color=colores["c_azulO"])
        self.listaF2.place(x=55, y=375)
        self.listaF2.grid_propagate(False)
        self.listaF2.grid_columnconfigure(0, weight=1)
        self.listaF2.grid_rowconfigure(0, weight=1)

        self.objetosMens()
    
    def llenar_aldia(self):
        datos_aldia = consultar.verifica_repetidos_aldia()
        for row in datos_aldia:
            self.lista.insert("", END, text=row[0], values=(row[1], row[2], row[3], row[4], row[5]))

    def quitar_aldia(self):
        for item in self.lista.get_children():
                self.lista.delete(item)

    def consult_aldia(self):
        self.quitar_aldia()
        self.llenar_aldia()

    def llenar_atrasados(self):
        datos_atrasados = consultar.verifica_repetidos_atrasados()
        for row in datos_atrasados:
            self.lista_2.insert("", END, text=row[0], values=(row[1], row[2], row[3], row[4], row[5]))

    def quitar_atrasados(self):
        for item in self.lista_2.get_children():
                self.lista_2.delete(item)
    
    def consult_atrasados(self):
         self.quitar_atrasados()
         self.llenar_atrasados()

    def objetosMens(self):
        aldia_l = CTkLabel(self.frame, fg_color=colores["c_azulO"], text="Pagos al Dia", font= ('Lovelo Black', 40), text_color=colores["c_amarilloL"])
        aldia_l.place(x=350, y=10)

        self.lista = Treeview(self.listaF1, selectmode="browse", columns=("apellido", "cedula", "telefono", "monto", "fecha"))
        self.lista.column("#0", width=170, stretch=True)
        self.lista.column("apellido", width=170, anchor=CENTER, stretch=True)
        self.lista.column("cedula", width=140, anchor=CENTER, stretch=True)
        self.lista.column("telefono", width=150, anchor=CENTER, stretch=True)
        self.lista.column("monto", width=120, anchor=CENTER, stretch=True)
        self.lista.column("fecha", width=120, anchor=CENTER, stretch=True)
        self.lista.heading("#0", text="Nombre", anchor=CENTER)
        self.lista.heading("apellido", text="Apellido", anchor=CENTER)
        self.lista.heading("cedula", text="C.I", anchor=CENTER)
        self.lista.heading("telefono", text="Telefono", anchor=CENTER)
        self.lista.heading("monto", text="Monto", anchor=CENTER)
        self.lista.heading("fecha", text="Fecha", anchor=CENTER)
        self.lista.grid(row=0, column=0, sticky="nsew")

        barra = CTkScrollbar(self.listaF1, orientation="vertical", height=100, minimum_pixel_length=28, bg_color=colores["c_azulO"], fg_color=colores["c_azulO"])
        barra.grid(row=0, column=1, sticky="ns")
        self.lista.config(yscrollcommand=barra.set)
        barra.configure(command=self.lista.yview)

        bt_consult_aldia = CTkButton(self.frame, height=35, width=100, text="Consultar", font=('Advent Pro Bold',15), fg_color=colores["c_blanco"], bg_color=colores["c_azulO"], hover_color=colores["c_gris"], text_color=colores["c_rojoc"], corner_radius=12, command= self.consult_aldia)
        bt_consult_aldia.place(x=200, y=17)

        atrasado_l = CTkLabel(self.frame, fg_color=colores["c_azulO"], text="Pagos Atrasados", font= ('Lovelo Black', 40), text_color=colores["c_amarilloL"])
        atrasado_l.place(x=320, y=315)

        self.lista_2 = Treeview(self.listaF2, selectmode="browse", columns=("apellido", "cedula", "telefono", "meses", "fecha"))
        self.lista_2.column("#0", width=170, stretch=True)
        self.lista_2.column("apellido", width=170, anchor=CENTER, stretch=True)
        self.lista_2.column("cedula", width=140, anchor=CENTER, stretch=True)
        self.lista_2.column("telefono", width=150, anchor=CENTER, stretch=True)
        self.lista_2.column("meses", width=180, anchor=CENTER, stretch=True)
        self.lista_2.column("fecha", width=115, anchor=CENTER, stretch=True)
        self.lista_2.heading("#0", text="Nombre", anchor=CENTER)
        self.lista_2.heading("apellido", text="Apellido", anchor=CENTER)
        self.lista_2.heading("cedula", text="C.I", anchor=CENTER)
        self.lista_2.heading("telefono", text="Telefono", anchor=CENTER)
        self.lista_2.heading("meses", text="Mes Cancelado", anchor=CENTER)
        self.lista_2.heading("fecha", text="Fecha", anchor=CENTER)
        self.lista_2.grid(row=0, column=0, sticky="nsew")

        barra_2 = CTkScrollbar(self.listaF2, orientation="vertical", height=100, minimum_pixel_length=28, bg_color=colores["c_azulO"], fg_color=colores["c_azulO"])
        barra_2.grid(row=0, column=1, sticky="ns")
        self.lista_2.config(yscrollcommand=barra_2.set)
        barra_2.configure(command=self.lista_2.yview)

        bt_consult_atr = CTkButton(self.frame, height=35, width=100, text="Consultar", font=('Advent Pro Bold',15), fg_color=colores["c_blanco"], bg_color=colores["c_azulO"], hover_color=colores["c_gris"], text_color=colores["c_rojoc"], corner_radius=12, command= self.consult_atrasados)
        bt_consult_atr.place(x=180, y=323)

        style = Style(self.frame)
        font_header = ["verdana",15,"bold"]
        font_rows = ["verdana",14,"normal"]
        style.configure("Treeview",background=colores["c_amarilloc"], fieldbackground=colores["c_amarilloc"], font=font_rows)
        style.configure("Treeview.Heading", font=font_header)