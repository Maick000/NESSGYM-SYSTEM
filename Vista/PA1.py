from tkinter import END, ttk, CENTER, messagebox
from customtkinter import CTk, CTkFrame, CTkButton, CTkLabel, CTkToplevel, CTkScrollbar, CTkEntry, CTkOptionMenu, StringVar
from Vista.Colores import colores
from Modelo.operaciones import Consultar, Registro
from datetime import datetime
from Modelo.validaciones import NumericoDecimal, Tarjeta
ventana_abierta = False

class Pagos():
    def __init__(self, root: CTk) -> None:
        self.root=root
        pass

    def pagosVent(self):
        global ventana_abierta 
        if not ventana_abierta:
            ventana_abierta = True
            emergente = CTkToplevel()
            emergente.geometry("900x600")
            emergente.title("Registrar Pagos")
            self.framePagos(emergente)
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
    
    def framePagos(self, root2: CTkToplevel):
        self.frame = CTkFrame(root2, width=900, height=600, bg_color=colores["c_amarilloP"], fg_color=colores["c_amarilloP"])
        self.frame.place(x=0,y=0)

        self.frameP = CTkFrame(self.frame, width=720, height=310, bg_color=colores["c_amarilloP"], fg_color=colores["c_amarilloP"])##
        self.frameP.place(x=100, y=60)
        self.frameP.grid_propagate(False)
        self.frameP.grid_columnconfigure(0, weight=1)
        self.frameP.grid_rowconfigure(0, weight=1)

        self.objetosPagos()

    def objetosPagos(self):
        
        self.lista = ttk.Treeview(self.frameP, selectmode="browse", columns=("estado", "nombre", "apellido", "cedula", "telefono"))
        self.lista.column("#0", width=70, stretch=True)
        self.lista.column("estado", width=140, anchor=CENTER, stretch=True)
        self.lista.column("nombre", width=200, anchor=CENTER, stretch=True)
        self.lista.column("apellido", width=200, anchor=CENTER, stretch=True)
        self.lista.column("cedula", width=150, anchor=CENTER, stretch=True)
        self.lista.column("telefono", width=117, anchor=CENTER, stretch=True)
        self.lista.heading("#0", text="N°", anchor=CENTER)
        self.lista.heading("estado", text="Estado", anchor=CENTER)
        self.lista.heading("nombre", text="Nombre", anchor=CENTER)
        self.lista.heading("apellido", text="Apellido", anchor=CENTER)
        self.lista.heading("cedula", text="C.I.", anchor=CENTER)
        self.lista.heading("telefono", text="teléfono", anchor=CENTER)
        self.lista.grid(row=0, column=0, sticky="nsew")

        self.llenar_lista()

        barra = CTkScrollbar(self.frameP, orientation="vertical", height=100, minimum_pixel_length=28, fg_color=colores["c_amarilloP"])
        barra.grid(row=0, column=1, sticky="ns")
        self.lista.config(yscrollcommand=barra.set)
        barra.configure(command=self.lista.yview)

        style = ttk.Style(self.frameP)
        font_header = ["verdana",18,"bold"]
        font_rows = ["verdana",14,"normal"]
        style.configure("Treeview", background=colores["c_amarillob"], fieldbackground=colores["c_amarillob"],font=font_rows)
        style.configure("Treeview.Heading",font=font_header)
    
        self.registrarPago()

    def llenar_lista(self):
        consulta = Consultar()
        datos= consulta.consultar_estado()
        for row in datos:
            self.lista.insert("", END, text=row[0], values=(row[1], row[2], row[3], row[4], row[11]))

    def quitar_lista(self):
        for item in self.lista.get_children():
            self.lista.delete(item)

    def limpiar_cajas(self):
        self.tiempo_ent.set("Mes cancelado")
        self.monto_ent.delete(0,END)
        self.moneda_ent.set("Tipo de Moneda")
        self.fecha_ent.delete(0,END)
        self.pago_ent.set("Tipo de Pago")
        self.banco_ent.delete(0,END)
        self.num_ent.delete(0,END)
    
    def get_mes(self, choice):
        self.mes_pago = choice
    
    def get_moneda(self, choice):
        self.tipo_moneda = choice

    def get_pago(self, choice):
        self.tipo_pago = choice

    def registrarPago(self):
        titulo = CTkLabel(self.frame, text=" REGISTRO PAGOS ", font= ('Lovelo Black', 35), text_color=colores["c_vinotinto"])
        mes = StringVar()
        self.tiempo_ent = CTkOptionMenu(self.frame, values=["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"], fg_color=colores["c_amarillob"], bg_color=colores["c_amarilloP"], text_color=colores["c_rojo"], button_color=colores["c_amarillob"], button_hover_color=colores["c_amarillo"], dropdown_fg_color=colores["c_amarilloc"], dropdown_hover_color=colores["c_amarillob"], dropdown_font= ('Advent Pro Bold', 16), font= ('Advent Pro Bold', 16), width=453, height=35, variable = mes, command= self.get_mes)
        self.tiempo_ent.set("Mes cancelado")
        self.monto_ent = CTkEntry(self.frame, placeholder_text= " Monto/Cantidad ", font= ('Advent Pro Bold', 16), placeholder_text_color=colores["c_rojo"], bg_color=colores["c_blanco"], fg_color=colores["c_amarillob"], border_color=colores["c_amarilloL"], corner_radius=10, width=158, height=35)
        moneda = StringVar()
        self.moneda_ent = CTkOptionMenu(self.frame, values=["Dolares", "Bolivares", "Pesos"], fg_color=colores["c_amarillob"], bg_color=colores["c_amarilloP"], text_color=colores["c_rojo"], button_color=colores["c_amarillob"], button_hover_color=colores["c_amarillo"], dropdown_fg_color=colores["c_amarilloc"], dropdown_hover_color=colores["c_amarillob"], dropdown_font= ('Advent Pro Bold', 16), font= ('Advent Pro Bold', 16), width=245, height=35, variable = moneda, command= self.get_moneda)
        self.moneda_ent.set("Tipo de Moneda")
        self.fecha_ent = CTkEntry(self.frame, placeholder_text= " Fecha del Pago ", font= ('Advent Pro Bold', 16),placeholder_text_color=colores["c_rojo"], bg_color=colores["c_blanco"], fg_color=colores["c_amarillob"], border_color=colores["c_amarilloL"], corner_radius=10, width=195, height=35)
        pago = StringVar()
        self.pago_ent = CTkOptionMenu(self.frame, values=["Transferencia", "Pagomovil", "Efectivo"], fg_color=colores["c_amarillob"], bg_color=colores["c_amarilloP"], text_color=colores["c_rojo"], button_color=colores["c_amarillob"], button_hover_color=colores["c_amarillo"], dropdown_fg_color=colores["c_amarilloc"], dropdown_hover_color=colores["c_amarillob"], dropdown_font= ('Advent Pro Bold', 16), font= ('Advent Pro Bold', 16), width=245, height=35, variable = pago, command= self.get_pago)
        self.pago_ent.set("Tipo de Pago")
        self.banco_ent = CTkEntry(self.frame, placeholder_text= " Banco ", font= ('Advent Pro Bold', 16), placeholder_text_color=colores["c_rojo"], bg_color=colores["c_blanco"], fg_color=colores["c_amarillob"], border_color=colores["c_amarilloL"], corner_radius=10, width=405, height=35)
        tarjeta_label = CTkLabel(self.frame, text=" Tarjetas Bancarias: ", font= ('Lovelo Black', 20), text_color=colores["c_azulC"])
        self.num_ent = CTkEntry(self.frame, placeholder_text= " Numero de Tarjeta ", font= ('Advent Pro Bold', 16), placeholder_text_color=colores["c_rojo"], bg_color=colores["c_blanco"], fg_color=colores["c_amarillob"], border_color=colores["c_amarilloL"], corner_radius=10, width=640, height=35)
        self.bt_guardar = CTkButton(self.frame, text="Guardar", bg_color=colores["c_blanco"], fg_color= colores["c_azulO"], hover_color=colores["c_azulM"], font=('Advent Pro Bold',18), text_color=colores["c_blanco"], width=110, height=50, command=self.seleccionar_cliente)
        self.bt_borrar = CTkButton(self.frame, text="Borrar", bg_color=colores["c_blanco"], fg_color= colores["c_rojoc"], hover_color=colores["c_vinotinto"], font=('Advent Pro Bold',18), text_color=colores["c_blanco"], width=110, height=50, command=self.limpiar_cajas)

        titulo.place(x=280, y=5)
        self.tiempo_ent.place(x=15,y=395)
        self.monto_ent.place(x=473 , y=395)
        self.moneda_ent.place(x=638 ,y=395)
        self.fecha_ent.place(x=15,y=445) 
        self.pago_ent.place(x=220, y=445)
        self.banco_ent.place(x=475, y=445)
        tarjeta_label.place(x=15, y=498)
        self.num_ent.place(x=240, y=495)
        self.bt_guardar.place(x=325, y=539)
        self.bt_borrar.place(x=460, y=539)
    
    def reg_pagos(self):
        try:
            self.verifica = self.datos.inserta_pago(self.id, self.mes_pago, self.monto_float, self.tipo_moneda, self.fecha_valid, self.tipo_pago, self.tarjeta, self.banco)
        except Exception as exc:
            messagebox.showerror("Error", f"Error: {exc}")
        if self.verifica == 1:
            messagebox.showinfo("Registro", '¡Pago registrado correctamente!')
            self.quitar_lista()
            self.llenar_lista()
        else: 
            messagebox.showerror("Registro", 'No fue posible registrar el pago. Vuelva a intentarlo.')

    def seleccionar_cliente(self):
        select = self.lista.focus()
        self.id = self.lista.item(select, "text")
        cliente = self.lista.item(select,"values")
        if self.id =="":
            messagebox.showwarning("Registro", 'Debes seleccionar un cliente para registrar el pago correspondiente.')
        else:
            valores = str(self.id) + ", " + cliente[1] + ", " + cliente[2] + ", " + cliente[3]
            question = messagebox.askquestion("Registro", "¿Desea agregar el registro del pago en el cliente seleccionado?\n" + valores)
            if question == messagebox.YES:
                self.registrar_pago()
                if not self.monto_val.validate_numeroDecimal(self.monto):
                    messagebox.showerror("Error", "El monto sólo puede contener números decimales separados por punto (.)")
                if self.tarjeta != "":
                    if not self.tarjeta_val.validate_tarjeta(self.tarjeta):
                        messagebox.showerror("Error", "El Nro. de tarjeta sólo puede contener números.\nNo se puede ingresar un numero mayor a 20 caracteres")
                    if self.monto_val.validate_numeroDecimal(self.monto) and self.tarjeta_val.validate_tarjeta(self.tarjeta):
                        self.monto_float = float(self.monto)
                        self.reg_pagos()
                elif self.monto_val.validate_numeroDecimal(self.monto):
                    self.monto_float = float(self.monto)
                    self.reg_pagos()

    def registrar_pago(self):
        self.datos = Registro()
        self.monto_val = NumericoDecimal()
        self.tarjeta_val = Tarjeta()
        self.monto = self.monto_ent.get()
        self.fecha = self.fecha_ent.get()
        self.fecha_valid = datetime.strptime(self.fecha, "%d-%m-%y").date()
        self.tarjeta = self.num_ent.get()
        self.banco = self.banco_ent.get()
