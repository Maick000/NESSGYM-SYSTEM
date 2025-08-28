from customtkinter import CTk, CTkFrame, CTkButton, CTkLabel, CTkToplevel
from Vista.Colores import colores
from Vista.CoMensualidad import ConsultaMensualidades
from Vista.CoMesesPago import ConsultaMesesPagos
ventana_abierta = False

class ConsultaPagos():
    def __init__(self, root: CTk) -> None:
        self.root=root
        pass

    def consultarPagos(self):
        global ventana_abierta 
        if not ventana_abierta:
            ventana_abierta = True
            self.emergente = CTkToplevel()
            self.emergente.geometry("900x600")
            self.emergente.title("Consultar Pagos")

            self.emergente.resizable(False,False)
            self.emergente.focus_force()
            self.emergente.focus_set()
            self.emergente.transient(self.root)
            self.emergente.grab_set()

            self.frameConsulPagos(self.emergente)
            self.emergente.protocol("WM_DELETE_WINDOW", lambda: self.cerrar_emergente(self.emergente))
    
    def cerrar_emergente(self, em: CTkToplevel):
        global ventana_abierta
        ventana_abierta = False 
        em.destroy() 

    def frameConsulPagos(self, root2: CTkToplevel):
        self.rot = root2
        self.frame = CTkFrame(root2, width=900, height=600, bg_color=colores["c_azulO"], fg_color=colores["c_azulO"])   
        self.frame.place(x=0,y=0)
        self.objetosConPagos()

    def objetosConPagos(self):
        consulta = CTkLabel(self.frame, fg_color=colores["c_azulO"], text="Consultar\nPagos", font= ('Lovelo Black', 50), text_color=colores["c_amarillob"])
        consulta.place(x=310, y=30)

        consulta_mens= ConsultaMensualidades(self.rot)
        consulta_pagos = ConsultaMesesPagos(self.rot)
        
        self.bt_atrasados = CTkButton(self.frame, text="Clientes al día / atrasados", font=('Lovelo Black',25), fg_color=colores["c_rojo"], hover_color=colores["c_vinotinto"], bg_color= colores["c_azulO"], text_color=colores["c_blanco"], width= 360, height=210, command=consulta_mens.consultarPagos)

        self.bt_pagos = CTkButton(self.frame, text= "Mes / meses pagados", font=('Lovelo Black',25), fg_color=colores["c_amarilloc"], hover_color=colores["c_amarillob"], bg_color= colores["c_azulO"], text_color=colores["c_azulO"], width= 360, height=210, command=consulta_pagos.consultarMesesPagos)

        self.bt_atrasados.place(x=30, y=230)
        self.bt_pagos.place(x=500, y=230)
