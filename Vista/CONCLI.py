from tkinter import CENTER, END, messagebox
from tkinter.ttk import Treeview, Style
from customtkinter import CTk, CTkLabel, CTkButton, CTkFrame, CTkScrollbar, CTkTextbox, CTkToplevel
from Vista.Colores import colores
from Modelo.operaciones import Consultar
ventana_abierta = False
consultar = Consultar()
id_cliente = 0

class ConsultaClientes():
    def __init__(self, root: CTk) -> None:
        self.root=root
        pass

    def consultarClientes(self):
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

            self.frameConsulClientes(self.emergente)
            self.emergente.protocol("WM_DELETE_WINDOW", lambda: self.cerrar_emergente(self.emergente))
    
    def cerrar_emergente(self, em: CTkToplevel):
        global ventana_abierta
        ventana_abierta = False 
        em.destroy() 
    
    def buscar_registro(self,id):
        global id_cliente
        self.id_cliente = id
        self.historial = consultar.consultar_historial(self.id_cliente)
        for row in self.historial:
            global historial_l
            historial_l=(row[0], row[1], row[2], row[3], row[4], row[5], row[6], row[7], row[8], row[9], row[10], row[11], row[12], row[13])

        embarazo = consultar.consultar_embarazo(self.id_cliente)
        for row in embarazo:
            global embarazo_l
            embarazo_l=(row[0], row[1], row[2])

    def llenar_datos(self):
        datos= consultar.consultar_estado()
        for row in datos:
            self.lista.insert("", END, text=row[0], values=(row[1], row[2], row[3], row[4], row[5], row[6], row[7], row[8], row[9], row[10], row[11], row[12]))
    
    def quitar_registro(self):
        for item in self.lista.get_children():
                self.lista.delete(item)

    def consult(self):
        select = self.lista.focus()
        global id
        id = self.lista.item(select, "text")
        global cliente
        cliente = self.lista.item(select, "values")
        if id =="" and cliente=="":
            messagebox.showwarning("Consultar", 'Debes seleccionar un elemento.') 
        else:
            ci = cliente[3]
            valores = str(id) + ", " + cliente[1] + ", " + cliente[2] + ", " + ci
            question = messagebox.askquestion("Consultar", "¿Deseas consultar el registro seleccionado?\n" + valores)
            if question == messagebox.YES:
                self.buscar_registro(id)
                if id == historial_l[0]:
                    self.mostrar_cliente()#check object 

    def mostrar_cliente(self):
        root_2 = CTkToplevel()
        root_2.geometry("1200x700")
        root_2.title("Consulta")
        root_2.resizable(False,False)
        root_2.focus_force()
        root_2.focus_set()
        root_2.transient(self.root)
        root_2.grab_set()

        consult_frame = CTkFrame(root_2, fg_color=colores["c_blanco"],bg_color=colores["c_blanco"], width=1200, height=700)
        consult_frame.place(x=0, y=0)

        tit_lab = CTkLabel(root_2, text=" Cliente ", font= ('Lovelo Black', 35), fg_color=colores["c_blanco"], text_color=colores["c_vinotintoO"])
        tit_lab.place(x=530, y=5)

        data_frame = CTkFrame(consult_frame, fg_color=colores["c_amarilloc"], bg_color=colores["c_blanco"], corner_radius=20, width=585, height=640)
        data_frame.place(x=10, y=50)

        hist_frame = CTkFrame(consult_frame, fg_color=colores["c_amarilloc"], bg_color=colores["c_blanco"], corner_radius=20, width=585, height=640)
        hist_frame.place(x=605, y=50)

        cliente_lab = CTkLabel(data_frame, text=" Datos ", font= ('Lovelo Black', 30), text_color=colores["c_azul_gris"])
        cliente_lab.place(x=220, y=15)

        nombre_lab = CTkLabel(data_frame, text=" Nombre: ", font= ('Advent Pro Bold', 20), fg_color=colores["c_amarillob"], corner_radius=30, text_color=colores["c_azulM"])
        nombre_lab.place(x=15,y=60)

        show_nom_lab = CTkLabel(data_frame, text=f" {cliente[1]} ", font= ('Arial', 17), text_color=colores["c_azulM"])
        show_nom_lab.place(x=125,y=60)

        apellido_lab = CTkLabel(data_frame, text=" Apellido: ", font= ('Advent Pro Bold', 20), fg_color=colores["c_amarillob"], corner_radius=30, text_color=colores["c_azulM"])
        apellido_lab.place(x=15,y=100)

        show_apel_lab = CTkLabel(data_frame, text=f" {cliente[2]} ", font= ('Arial', 17), text_color=colores["c_azulM"])
        show_apel_lab.place(x=125,y=100)

        direccion_lab = CTkLabel(data_frame, text=" Dirección: ", font= ('Advent Pro Bold', 20), fg_color=colores["c_amarillob"], corner_radius=30, text_color=colores["c_azulM"])
        direccion_lab.place(x=15,y=140)

        show_direccion_lab = CTkTextbox(data_frame, width=300, height=100, font= ('Arial', 16), text_color=colores["c_azulM"], corner_radius=20)
        show_direccion_lab.insert("0.0", f" {cliente[6]} ")
        show_direccion_lab.configure(state="disabled")
        show_direccion_lab.place(x=15,y=180)

        ocupacion_lab = CTkLabel(data_frame, text=" Ocupación: ", font= ('Advent Pro Bold', 20), fg_color=colores["c_amarillob"], corner_radius=30, text_color=colores["c_azulM"])
        ocupacion_lab.place(x=15,y=300)

        show_ocupacion_lab = CTkTextbox(data_frame, width=300, height=100, font= ('Arial', 16), text_color=colores["c_azulM"], corner_radius=20)
        show_ocupacion_lab.insert("0.0", f" {cliente[8]} ")
        show_ocupacion_lab.configure(state="disabled")
        show_ocupacion_lab.place(x=15,y=340)

        ci_lab = CTkLabel(data_frame, text=" C.I.: ", font= ('Advent Pro Bold', 20), fg_color=colores["c_amarillob"], corner_radius=30, text_color=colores["c_azulM"])
        ci_lab.place(x=340,y=60)

        show_ci_lab = CTkLabel(data_frame, text=f" {cliente[3]} ", font= ('Arial', 18), text_color=colores["c_azulM"])
        show_ci_lab.place(x=410,y=60)

        edad_lab = CTkLabel(data_frame, text=" Edad: ", font= ('Advent Pro Bold', 20), fg_color=colores["c_amarillob"], corner_radius=30, text_color=colores["c_azulM"])
        edad_lab.place(x=340,y=100)

        show_edad_lab = CTkLabel(data_frame, text=f" {cliente[4]} ", font= ('Arial', 18), text_color=colores["c_azulM"])
        show_edad_lab.place(x=430,y=100)

        fecha_lab = CTkLabel(data_frame, text=" Fecha de \n Nacimiento: ", font= ('Advent Pro Bold', 20), fg_color=colores["c_amarillob"], corner_radius=20, text_color=colores["c_azulM"])
        fecha_lab.place(x=330,y=140)

        show_fecha_lab = CTkLabel(data_frame, text=f" {cliente[5]} ", font= ('Arial', 18), text_color=colores["c_azulM"])
        show_fecha_lab.place(x=470,y=150)

        genero_lab = CTkLabel(data_frame, text=" Género: ", font= ('Advent Pro Bold', 20), fg_color=colores["c_amarillob"], corner_radius=30, text_color=colores["c_azulM"])
        genero_lab.place(x=340,y=200)

        show_genero_lab = CTkLabel(data_frame, text=f" {cliente[7]} ", font= ('Arial', 18), text_color=colores["c_azulM"])
        show_genero_lab.place(x=450,y=200)

        telf_lab = CTkLabel(data_frame, text=" Nro. de \n Teléfono: ", font= ('Advent Pro Bold', 20), fg_color=colores["c_amarillob"], corner_radius=20, text_color=colores["c_azulM"])
        telf_lab.place(x=340,y=240)

        show_telf_lab = CTkLabel(data_frame, text=f" {cliente[10]} ", font= ('Arial', 18), text_color=colores["c_azulM"])
        show_telf_lab.place(x=460,y=250)

        telf_em_lab = CTkLabel(data_frame, text=" Nro. de \n Teléfono \n Emergencia : ", font= ('Advent Pro Bold', 20), fg_color=colores["c_amarillob"], corner_radius=15, text_color=colores["c_azulM"])
        telf_em_lab.place(x=340,y=300)

        show_telf_lab = CTkLabel(data_frame, text=f" {cliente[11]} ", font= ('Arial', 18), text_color=colores["c_azulM"])
        show_telf_lab.place(x=350,y=390)

        correo_lab = CTkLabel(data_frame, text=" Correo: ", font= ('Advent Pro Bold', 20), fg_color=colores["c_amarillob"], corner_radius=20, text_color=colores["c_azulM"])
        correo_lab.place(x=20,y=460)

        show_telf_lab = CTkLabel(data_frame, text=f" {cliente[9]} ", font= ('Arial', 18), text_color=colores["c_azulM"])
        show_telf_lab.place(x=120,y=460)

        hist_label = CTkLabel(hist_frame, text=" Historial ", font= ('Lovelo Black', 35), text_color=colores["c_azul_gris"])
        hist_label.place(x=210,y=15)

        altura_lab = CTkLabel(hist_frame, text=" Altura: ", font= ('Advent Pro Bold', 20), fg_color=colores["c_amarillob"], corner_radius=30, text_color=colores["c_azulM"])
        altura_lab.place(x=15,y=60)

        show_altura_lab = CTkLabel(hist_frame, text=f" {historial_l[2]} ", font= ('Arial', 17), text_color=colores["c_azulM"])
        show_altura_lab.place(x=115,y=60)

        peso_lab = CTkLabel(hist_frame, text=" Peso: ", font= ('Advent Pro Bold', 20), fg_color=colores["c_amarillob"], corner_radius=30, text_color=colores["c_azulM"])
        peso_lab.place(x=15,y=100)

        show_peso_lab = CTkLabel(hist_frame, text=f" {historial_l[3]} ", font= ('Arial', 17), text_color=colores["c_azulM"])
        show_peso_lab.place(x=115,y=100)

        deporte_lab = CTkLabel(hist_frame, text=" ¿Practica algún \n deporte?: ", font= ('Advent Pro Bold', 20), fg_color=colores["c_amarillob"], corner_radius=15, text_color=colores["c_azulM"])
        deporte_lab.place(x=15,y=140)

        show_deporte_lab = CTkLabel(hist_frame, text=f" {historial_l[11]} ", font= ('Arial', 17), text_color=colores["c_azulM"])
        show_deporte_lab.place(x=190,y=150)

        enfermedad_lab = CTkLabel(hist_frame, text=" ¿Presenta enfermedad \n crónica?: ", font= ('Advent Pro Bold', 20), fg_color=colores["c_amarillob"], corner_radius=15, text_color=colores["c_azulM"])
        enfermedad_lab.place(x=15,y=210)

        show_enfermedad_lab = CTkLabel(hist_frame, text=f" {historial_l[4]} ", font= ('Arial', 17), text_color=colores["c_azulM"])
        show_enfermedad_lab.place(x=250,y=220)

        alergia_lab = CTkLabel(hist_frame, text=" ¿Presenta alergias?: ", font= ('Advent Pro Bold', 20), fg_color=colores["c_amarillob"], corner_radius=15, text_color=colores["c_azulM"])
        alergia_lab.place(x=15,y=300)

        show_alergia_lab = CTkLabel(hist_frame, text=f" {historial_l[7]} ", font= ('Arial', 17), text_color=colores["c_azulM"])
        show_alergia_lab.place(x=230,y=300)

        accidente_lab = CTkLabel(hist_frame, text=" ¿Tiene antecedentes \n de accidentes \n o patología?: ", font= ('Advent Pro Bold', 20), fg_color=colores["c_amarillob"], corner_radius=15, text_color=colores["c_azulM"])
        accidente_lab.place(x=15,y=400)

        show_accidente_lab = CTkLabel(hist_frame, text=f" {historial_l[9]} ", font= ('Arial', 17), text_color=colores["c_azulM"])
        show_accidente_lab.place(x=230,y=420)

        problemas_lab = CTkLabel(hist_frame, text=" ¿Problemas en los huesos, \n u otros...?: ", font= ('Advent Pro Bold', 20), fg_color=colores["c_amarillob"], corner_radius=15, text_color=colores["c_azulM"])
        problemas_lab.place(x=15,y=510)

        show_problemas_lab = CTkTextbox(hist_frame, width=250, height=40, font= ('Arial', 16), text_color=colores["c_azulM"], corner_radius=20)
        show_problemas_lab.insert("0.0", f" {historial_l[12]} ")
        show_problemas_lab.configure(state="disabled")
        show_problemas_lab.place(x=15,y=570)

        medic_lab = CTkLabel(hist_frame, text=" ¿Toma medicamentos?: ", font= ('Advent Pro Bold', 20), fg_color=colores["c_amarillob"], corner_radius=15, text_color=colores["c_azulM"])
        medic_lab.place(x=300, y=60)

        show_medic_lab = CTkTextbox(hist_frame, width=270, height=70, font= ('Arial', 16), text_color=colores["c_azulM"], corner_radius=20)
        show_medic_lab.insert("0.0", f" {historial_l[6]} ")
        show_medic_lab.configure(state="disabled")
        show_medic_lab.place(x=300,y=100)

        enfermedad_e_lab = CTkLabel(hist_frame, text=" Especificar cuál: ", font= ('Advent Pro Bold', 20), fg_color=colores["c_amarillob"], corner_radius=15, text_color=colores["c_azulM"])
        enfermedad_e_lab.place(x=300, y=180)

        show_enfermedad_e_lab = CTkTextbox(hist_frame, width=270, height=60, font= ('Arial', 16), text_color=colores["c_azulM"], corner_radius=20)
        show_enfermedad_e_lab.insert("0.0", f" {historial_l[5]} ")
        show_enfermedad_e_lab.configure(state="disabled")
        show_enfermedad_e_lab.place(x=300,y=220)

        alergia_e_lab = CTkLabel(hist_frame, text=" Especificar cuál: ", font= ('Advent Pro Bold', 20), fg_color=colores["c_amarillob"], corner_radius=15, text_color=colores["c_azulM"])
        alergia_e_lab.place(x=300,y=290)

        show_alergia_e_lab = CTkTextbox(hist_frame, width=270, height=60, font= ('Arial', 16), text_color=colores["c_azulM"], corner_radius=20)
        show_alergia_e_lab.insert("0.0", f" {historial_l[8]} ")
        show_alergia_e_lab.configure(state="disabled")
        show_alergia_e_lab.place(x=300,y=330)

        accidente_e_lab = CTkLabel(hist_frame, text=" Especificar cuál: ", font= ('Advent Pro Bold', 20), fg_color=colores["c_amarillob"], corner_radius=15, text_color=colores["c_azulM"])
        accidente_e_lab.place(x=300,y=400)

        show_accidente_e_lab = CTkTextbox(hist_frame, width=270, height=60, font= ('Arial', 16), text_color=colores["c_azulM"], corner_radius=20)
        show_accidente_e_lab.insert("0.0", f" {historial_l[10]} ")
        show_accidente_e_lab.configure(state="disabled")
        show_accidente_e_lab.place(x=300,y=440)

        embarazo_lab = CTkLabel(hist_frame, text=" ¿Presenta embarazo? ", font= ('Advent Pro Bold', 20), fg_color=colores["c_amarillob"], corner_radius=15, text_color=colores["c_azulM"])
        embarazo_lab.place(x=300, y=510)

        show_embarazo_lab = CTkLabel(hist_frame, text=f" {historial_l[13]} ", font= ('Arial', 17), text_color=colores["c_azulM"])
        show_embarazo_lab.place(x=390, y=540)

        if historial_l[13] == "si" and self.id_cliente == embarazo_l[0]: 
            embarazo_e_lab = CTkLabel(hist_frame, text=" Fecha de parto: ", font= ('Advent Pro Bold', 20), fg_color=colores["c_amarillob"], corner_radius=15, text_color=colores["c_azulM"])
            embarazo_e_lab.place(x=300, y=590)

            show_embarazo_e_lab = CTkLabel(hist_frame, text=f" {embarazo_l[2]} ", font= ('Arial', 17), text_color=colores["c_azulM"])
            show_embarazo_e_lab.place(x=470, y=590)
    
    def frameConsulClientes(self, root2: CTkToplevel):
        self.frame = CTkFrame(root2, width=900, height=700, bg_color=colores["c_azul_gris"], fg_color=colores["c_azul_gris"])   
        self.frame.place(x=0,y=0)

        self.frameC = CTkFrame(self.frame, width=720, height=370, bg_color=colores["c_amarilloP"], fg_color=colores["c_amarilloP"])
        self.frameC.place(x=100, y=100)
        self.frameC.grid_propagate(False)
        self.frameC.grid_columnconfigure(0, weight=1)
        self.frameC.grid_rowconfigure(0, weight=1)

        self.objetosConsulClientes()
    
    def objetosConsulClientes(self):
        clientes = CTkLabel(self.frame, fg_color=colores["c_azul_gris"], text="Clientes", font= ('Lovelo Black', 35), text_color=colores["c_blanco"])
        clientes.place(x=380, y=10)

        self.lista = Treeview(self.frameC, selectmode="browse", columns=("estado", "nombre", "apellido", "cedula", "edad"))
        self.lista.column("#0", width=140, stretch=True)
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

        barra = CTkScrollbar(self.frameC, orientation="vertical", height=100, minimum_pixel_length=28, button_color=colores["c_azulM"], button_hover_color=colores["c_azulO"], fg_color=colores["c_azul_gris"])
        barra.grid(row=0, column=1, sticky="ns")
        self.lista.config(yscrollcommand=barra.set)
        barra.configure(command=self.lista.yview)

        style = Style(self.frame)
        font_header = ["verdana",18,"bold"]
        font_rows = ["verdana",14,"normal"]
        style.configure("Treeview",background=colores["c_amarillob"], fieldbackground=colores["c_amarillob"], font=font_rows)
        style.configure("Treeview.Heading", font=font_header)
        self.llenar_datos()

        bt_consultar = CTkButton(self.frame, height=40, width=100, text="Consultar", font=('Advent Pro Bold',18), fg_color=colores["c_amarillob"], bg_color=colores["c_azul_gris"], hover_color=colores["c_amarilloL"], text_color=colores["c_vinotintoO"], corner_radius=12, command=self.consult)#
        bt_consultar.place(x=380, y=540) 
