from tkinter import END, messagebox
from customtkinter import CTkFrame, CTkButton, CTkLabel, CTkToplevel, CTkEntry, CTkOptionMenu, StringVar, CTk
from Vista.Colores import colores
from Modelo.operaciones import Registro, Actualizar, Consultar
from datetime import datetime
from Modelo.validaciones import Email, Cedula, Numerico, NumericoDecimal, NombreApel
ventana_abierta = False
r = Registro()
a = Actualizar()
c = Consultar()

val_nomapel = NombreApel()
val_email = Email()
val_ced = Cedula()
Val_num = Numerico()
val_numdec = NumericoDecimal()

id = c.consultar_id()

class RegistroCliente():
    def __init__(self, root) -> None:
        self.root=root
        pass

    def registroCliente(self):
        global ventana_abierta 
        if not ventana_abierta:
            ventana_abierta = True
            emergente = CTkToplevel()
            emergente.geometry("900x660")
            emergente.title("Registrar Cliente")
            self.frameRegistro(emergente)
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
    
    def frameRegistro(self, root2: CTkToplevel):
        self.frame = CTkFrame(root2, width=900, height=660, bg_color=colores["c_amarilloP"], fg_color=colores["c_amarilloP"])
        self.frame.place(x=0,y=0)
        self.objetosRegistro(self.frame)
    
    def embarazo(self):
        self.emb_c_lab = CTkLabel(self.frame, text=" Especificar fecha de parto: ", font= ('Advent Pro Bold', 15), text_color=colores["c_azulM"])
        self.emb_c_lab.place(x=15, y=618)

        self.emb_c_entr = CTkEntry(self.frame, placeholder_text= "fecha de parto: 00-00-00", font= ('Advent Pro Bold', 16),placeholder_text_color=colores["c_rojo"], bg_color=colores["c_amarilloP"], fg_color=colores["c_amarillob"], border_color=colores["c_amarilloL"], corner_radius=10, width=400, height=35)
        self.emb_c_entr.place(x=180, y=618)

        self.bt_guardar_e = CTkButton(self.frame, text="Guardar", bg_color=colores["c_blanco"], fg_color= colores["c_azulO"], hover_color=colores["c_azulM"], font=('Advent Pro Bold',18), text_color=colores["c_blanco"], width=100, height=40, command = self.llenar_embarazo)
        self.bt_guardar_e.place(x=590,y=615)
        self.bt_borrar_e = CTkButton(self.frame, text="Borrar", bg_color=colores["c_blanco"], fg_color= colores["c_rojoc"], hover_color=colores["c_vinotinto"], font=('Advent Pro Bold',18), text_color=colores["c_blanco"], width=100, height=40, command = self.limpiar_embarazo)
        self.bt_borrar_e.place(x=700,y=615)
    
    def llenar_embarazo(self):
        self.fecha_emb = self.emb_c_entr.get()
        self.fecha_emb_valid = datetime.strptime(self.fecha_emb, "%d-%m-%y").date()
        try:
            r.inserta_embarazo(self.fecha_emb_valid)
            messagebox.showinfo("Insertar", 'Registro realizado correctamente.')
        except Exception as exc:
            messagebox.showerror("Error", f"Error: {exc}")

    def llenar_datos(self):
        self.fecha = self.fech_ent.get()
        self.fecha_valid = datetime.strptime(self.fecha, "%d-%m-%y").date()
        nombre= self.nom_ent.get()
        apellido= self.apel_ent.get()
        cedula = self.ci_ent.get()
        email = self.correo_ent.get()
        telefono = self.telf_ent.get()
        telefono_em = self.telf_em_ent.get()
        edad = self.edad_ent.get() 

        if (not val_nomapel.validate_nom(nombre)) or (not val_nomapel.validate_apellido(apellido)):
            messagebox.showerror("Registros", "Nombre o apellido fuera de rango, solo puede contener caracteres.")

        if not val_ced.validate_ced(cedula): 
            messagebox.showerror("Registros", 'Cedula solo puede contener numeros, un máximo de 8')
            
        if not val_email.validate_em(email):
            messagebox.showerror("Registros", 'El correo debe contener el caracter especial @ y el dominio (.com)')
            
        if not Val_num.validar_num(telefono) or not Val_num.validar_num(telefono_em):
            messagebox.showerror("Registros", 'Ambos telefonos deben contener solo numeros, un máximo de 12')
        
        if not Val_num.validar_num(edad):
            messagebox.showerror("Registros", 'La edad solo puede contener numeros')
 
        if val_ced.validate_ced(cedula) and val_email.validate_em(email) and Val_num.validar_num(telefono) and Val_num.validar_num(telefono_em) and Val_num.validar_num(edad) and val_nomapel.validate_apellido(apellido) and val_nomapel.validate_nom(nombre):
            try:
                r.inserta_clientes(self.nom_ent.get(), self.apel_ent.get(),self.ci_ent.get(),self.genero,self.edad_ent.get(),self.fecha_valid,self.dir_ent.get(), self.telf_ent.get(),self.telf_em_ent.get(), self.ocup_ent.get(), self.correo_ent.get())
                messagebox.showinfo("Insertar", 'Cliente registrado correctamente.')
            except Exception as exc:
                messagebox.showerror("Error", f"Error: {exc}")

    def llenar_historial(self):
        self.enfermedad = self.enfCro_ent.get().lower()
        self.alergia = self.aler_entr.get().lower()
        self.accidente = self.acci_entr.get().lower()
        self.deporte = self.deport_ent.get().lower()
        self.embarazo_e = self.emb_entr.get().lower()
        altura = self.alt_ent.get()
        peso = self.peso_ent.get()
        
        if not val_numdec.validate_numeroDecimal(altura):
            messagebox.showerror("Registros", 'La altura solo puede contener numeros decimales escritos con punto (.)')
        
        if not val_numdec.validate_numeroDecimal(peso):
            messagebox.showerror("Registros", 'Peso solo puede contener numeros decimales escritos con punto (.)')
        
        if val_numdec.validate_numeroDecimal(altura) and val_numdec.validate_numeroDecimal(peso):
            try:
                r.inserta_historial(self.alt_ent.get(), self.peso_ent.get(), self.enfermedad, self.enfCro_c_ent.get(), self.medic_ent.get(), self.alergia, self.aler_c_entr.get(),self.accidente,self.acci_c_entr.get(), self.deporte, self.prob_g_entr.get(), self.embarazo_e)
                messagebox.showinfo("Insertar", 'Historial de cliente registrado correctamente.')
                if self.embarazo_e == "si":
                    self.embarazo()
            except Exception as exc:
                messagebox.showerror("Error", f"Error: {exc}")    

    def limpiar_clientes(self):
        self.nom_ent.delete(0,END)
        self.apel_ent.delete(0,END)
        self.ci_ent.delete(0,END)
        self.edad_ent.delete(0,END)
        self.fech_ent.delete(0,END)
        self.gen_ent.set("")
        self.dir_ent.delete(0,END)
        self.ocup_ent.delete(0,END)
        self.telf_ent.delete(0,END)
        self.telf_em_ent.delete(0,END)
        self.correo_ent.delete(0,END)
    
    def limpiar_historial(self):
        self.alt_ent.delete(0,END)
        self.peso_ent.delete(0,END)
        self.deport_ent.delete(0,END)
        self.medic_ent.delete(0,END)
        self.enfCro_ent.delete(0,END)
        self.enfCro_c_ent.delete(0,END)
        self.aler_entr.delete(0,END)
        self.aler_c_entr.delete(0,END)
        self.acci_entr.delete(0,END)
        self.acci_c_entr.delete(0,END)
        self.prob_g_entr.delete(0,END)
        self.emb_entr.delete(0,END)

    def limpiar_embarazo(self):
        self.emb_c_entr.delete(0,END)

    def get_list(self, choice):
        self.genero = choice

    def labelsRegistro(self, registro_frame: CTkFrame):
        self.nom_lab = CTkLabel(registro_frame, text=" Nombre: ", font= ('Advent Pro Bold', 15), text_color=colores["c_azulM"])
        self.apel_lab = CTkLabel(registro_frame, text=" Apellido: ", font= ('Advent Pro Bold', 15), text_color=colores["c_azulM"])
        self.ced_lab = CTkLabel(registro_frame, text=" C.I: ", font= ('Advent Pro Bold', 15), text_color=colores["c_azulM"])
        self.edad_lab = CTkLabel(registro_frame, text=" Edad: ", font= ('Advent Pro Bold', 15), text_color=colores["c_azulM"])

        self.fech_lab = CTkLabel(registro_frame, text=" Fecha: ", font= ('Advent Pro Bold', 15), text_color=colores["c_azulM"])
        self.gen_lab = CTkLabel(registro_frame, text=" Género: ", font= ('Advent Pro Bold', 15), text_color=colores["c_azulM"])
        self.dir_lab = CTkLabel(registro_frame, text=" Dirección: ", font= ('Advent Pro Bold', 15), text_color=colores["c_azulM"])
        self.ocup_lab = CTkLabel(registro_frame, text=" Ocupación: ", font= ('Advent Pro Bold', 15), text_color=colores["c_azulM"])

        self.telfo_lab = CTkLabel(registro_frame, text=" Teléfono: ", font= ('Advent Pro Bold', 15), text_color=colores["c_azulM"])
        self.telfo_em_lab = CTkLabel(registro_frame, text=" Teléfono de Emergencia: ", font= ('Advent Pro Bold', 15), text_color=colores["c_azulM"])
        self.correo_lab = CTkLabel(registro_frame, text=" Correo Electrónico: ", font= ('Advent Pro Bold', 15), text_color=colores["c_azulM"])

        self.alt_lab = CTkLabel(registro_frame, text=" Altura: ", font= ('Advent Pro Bold', 15), text_color=colores["c_azulM"])
        self.peso_lab = CTkLabel(registro_frame, text=" Peso: ", font= ('Advent Pro Bold', 15), text_color=colores["c_azulM"])
        self.dept_lab = CTkLabel(registro_frame, text=" ¿Practica algún deporte? ", font= ('Advent Pro Bold', 15), text_color=colores["c_azulM"])
        self.med_lab = CTkLabel(registro_frame, text=" ¿Toma medicamentos? ", font= ('Advent Pro Bold', 15), text_color=colores["c_azulM"])

        self.probGene_lab = CTkLabel(registro_frame, text=" Problemas Generales: ", font= ('Advent Pro Bold', 15), text_color=colores["c_azulM"])
        self.emb_lab = CTkLabel(registro_frame, text=" ¿Presentó o presenta embarazo? ", font= ('Advent Pro Bold', 15), text_color=colores["c_azulM"])

        self.nom_lab.place(x=15,y=44)
        self.apel_lab.place(x=257,y=44)
        self.ced_lab.place(x=500,y=44)
        self.edad_lab.place(x=742,y=44)

        self.fech_lab.place(x=15,y=103)
        self.gen_lab.place(x=162,y=103)
        self.dir_lab.place(x=292,y=103)
        self.ocup_lab.place(x=575,y=103)

        self.telfo_lab.place(x=15,y=160)
        self.telfo_em_lab.place(x=295,y=160)
        self.correo_lab.place(x=575,y=160)

        self.alt_lab.place(x=15,y=295) 
        self.peso_lab.place(x=135,y=295) 
        self.dept_lab.place(x=255,y=295)
        self.med_lab.place(x=490, y=295)

        self.probGene_lab.place(x=15,y=550)
        self.emb_lab.place(x=580, y=550)

    def objetosRegistro(self, registro_frame: CTkFrame):
        self.labelsRegistro(registro_frame)
        self.reg_lab = CTkLabel(registro_frame, text=" REGISTRO ", font= ('Lovelo Black', 35), text_color=colores["c_azulM"])

        self.nom_ent = CTkEntry(registro_frame, placeholder_text= " Nombre ", font= ('Advent Pro Bold', 16), placeholder_text_color=colores["c_rojo"], bg_color=colores["c_amarilloP"], fg_color=colores["c_amarillob"], border_color=colores["c_amarilloL"], corner_radius=10, width=235, height=35)

        self.apel_ent = CTkEntry(registro_frame, placeholder_text= " Apellido ", font= ('Advent Pro Bold', 16), placeholder_text_color=colores["c_rojo"], bg_color=colores["c_amarilloP"], fg_color=colores["c_amarillob"], border_color=colores["c_amarilloL"], corner_radius=10, width=235, height=35)

        self.ci_ent = CTkEntry(registro_frame, placeholder_text= " C.I ", font= ('Advent Pro Bold', 16), placeholder_text_color=colores["c_rojo"], bg_color=colores["c_blanco"], fg_color=colores["c_amarillob"], border_color=colores["c_amarilloL"], corner_radius=10, width=235, height=35)

        self.edad_ent = CTkEntry(registro_frame, placeholder_text= " Edad ", font= ('Advent Pro Bold', 16), placeholder_text_color=colores["c_rojo"], bg_color=colores["c_amarilloP"], fg_color=colores["c_amarillob"], border_color=colores["c_amarilloL"], corner_radius=10, width=138, height=35)

        self.fech_ent = CTkEntry(registro_frame, placeholder_text= "Dia-Mes-Año", font= ('Advent Pro Bold', 16), placeholder_text_color=colores["c_rojo"], bg_color=colores["c_amarilloP"], fg_color=colores["c_amarillob"], border_color=colores["c_amarilloL"], corner_radius=10, width=138, height=35)

        var = StringVar()
        self.gen_ent = CTkOptionMenu(registro_frame, values=["Femenino", "Masculino"], fg_color=colores["c_amarillob"], bg_color=colores["c_amarilloP"], text_color=colores["c_rojo"], button_color=colores["c_amarillob"], button_hover_color=colores["c_amarillo"], dropdown_fg_color=colores["c_amarilloc"], dropdown_hover_color=colores["c_amarillob"], dropdown_font= ('Advent Pro Bold', 16), font= ('Advent Pro Bold', 16), width=120, height=35, variable = var, command= self.get_list)

        self.dir_ent = CTkEntry(registro_frame, placeholder_text= " Dirección ", font= ('Advent Pro Bold', 16), placeholder_text_color=colores["c_rojo"], bg_color=colores["c_amarilloP"], fg_color=colores["c_amarillob"], border_color=colores["c_amarilloL"], corner_radius=10, width=273, height=35)

        self.ocup_ent = CTkEntry(registro_frame, placeholder_text= " Ocupación ", font= ('Advent Pro Bold', 16),placeholder_text_color=colores["c_rojo"], bg_color=colores["c_amarilloP"], fg_color=colores["c_amarillob"], border_color=colores["c_amarilloL"], corner_radius=10, width=305, height=35)

        self.telf_ent = CTkEntry(registro_frame, placeholder_text= " Teléfono ", font= ('Advent Pro Bold', 16),placeholder_text_color=colores["c_rojo"], bg_color=colores["c_amarilloP"], fg_color=colores["c_amarillob"], border_color=colores["c_amarilloL"], corner_radius=10, width=273, height=35)

        self.telf_em_ent = CTkEntry(registro_frame, placeholder_text= "Teléfono de Emergencia", font= ('Advent Pro Bold', 16),placeholder_text_color=colores["c_rojo"], bg_color=colores["c_amarilloP"], fg_color=colores["c_amarillob"], border_color=colores["c_amarilloL"], corner_radius=10, width=273, height=35)

        self.correo_ent = CTkEntry(registro_frame, placeholder_text= "Correo Electrónico", font= ('Advent Pro Bold', 16),placeholder_text_color=colores["c_rojo"], bg_color=colores["c_amarilloP"], fg_color=colores["c_amarillob"], border_color=colores["c_amarilloL"], corner_radius=10, width=305, height=35)

        self.hist_label = CTkLabel(registro_frame, text=" Historial ", font= ('Lovelo Black', 35), text_color=colores["c_azulM"])

        self.alt_ent = CTkEntry(registro_frame, placeholder_text= " Altura ", font= ('Advent Pro Bold', 16), placeholder_text_color=colores["c_rojo"], bg_color=colores["c_amarilloP"], fg_color=colores["c_amarillob"], border_color=colores["c_amarilloL"], corner_radius=10, width=110, height=35)

        self.peso_ent = CTkEntry(registro_frame, placeholder_text= " Peso ", font= ('Advent Pro Bold', 16),placeholder_text_color=colores["c_rojo"], bg_color=colores["c_amarilloP"], fg_color=colores["c_amarillob"], border_color=colores["c_amarilloL"], corner_radius=10, width=110, height=35)

        self.deport_ent = CTkEntry(registro_frame, placeholder_text= " Si/No ", font= ('Advent Pro Bold', 16),placeholder_text_color=colores["c_rojo"], bg_color=colores["c_amarilloP"], fg_color=colores["c_amarillob"], border_color=colores["c_amarilloL"], corner_radius=10, width=225, height=35)

        self.medic_ent = CTkEntry(registro_frame, placeholder_text= " Especificar cual/es", font= ('Advent Pro Bold', 16),placeholder_text_color=colores["c_rojo"], bg_color=colores["c_amarilloP"], fg_color=colores["c_amarillob"], border_color=colores["c_amarilloL"], corner_radius=10, width=392, height=35)

        self.enfCro_lab = CTkLabel(registro_frame, text="¿Presenta alguna enfermedad crónica?", font= ('Advent Pro Bold', 15), text_color=colores["c_azulM"])

        self.enfCro_ent = CTkEntry(registro_frame, placeholder_text= " Si/No", font= ('Advent Pro Bold', 16),placeholder_text_color=colores["c_rojo"], bg_color=colores["c_amarilloP"], fg_color=colores["c_amarillob"], border_color=colores["c_amarilloL"], corner_radius=10, width=100, height=35)

        self.enfCro_c_ent = CTkEntry(registro_frame, placeholder_text= "Especificar que enfermedad", font= ('Advent Pro Bold', 16),placeholder_text_color=colores["c_rojo"], bg_color=colores["c_amarilloP"], fg_color=colores["c_amarillob"], border_color=colores["c_amarilloL"], corner_radius=10, width=546, height=35)

        self.aler_lab = CTkLabel(registro_frame, text="¿Presenta alguna alergia?", font= ('Advent Pro Bold', 15), text_color=colores["c_azulM"])

        self.aler_entr = CTkEntry(registro_frame, placeholder_text= " Si/No", font= ('Advent Pro Bold', 16), placeholder_text_color=colores["c_rojo"], bg_color=colores["c_amarilloP"], fg_color=colores["c_amarillob"], border_color=colores["c_amarilloL"], corner_radius=10, width=100, height=35)

        self.aler_c_entr = CTkEntry(registro_frame, placeholder_text= "Especificar que alergias posee", font= ('Advent Pro Bold', 16),placeholder_text_color=colores["c_rojo"], bg_color=colores["c_amarilloP"], fg_color=colores["c_amarillob"], border_color=colores["c_amarilloL"], corner_radius=10, width=545, height=35)

        self.acci_lab = CTkLabel(registro_frame, text="¿Tiene antecedentes de accidentes o patología?", font= ('Advent Pro Bold', 15), text_color=colores["c_azulM"])

        self.acci_entr = CTkEntry(registro_frame, placeholder_text= " Si/No", font= ('Advent Pro Bold', 16),placeholder_text_color=colores["c_rojo"], bg_color=colores["c_amarilloP"], fg_color=colores["c_amarillob"], border_color=colores["c_amarilloL"], corner_radius=10, width=100, height=35)

        self.acci_c_entr = CTkEntry(registro_frame, placeholder_text= "Especificar accidentes o patología", font= ('Advent Pro Bold', 16),placeholder_text_color=colores["c_rojo"], bg_color=colores["c_amarilloP"], fg_color=colores["c_amarillob"], border_color=colores["c_amarilloL"], corner_radius=10, width=545, height=35)

        self.prob_g_entr = CTkEntry(registro_frame, placeholder_text= "Problemas en los huesos, extremidades, articulaciones, otros...", font= ('Advent Pro Bold', 16),placeholder_text_color=colores["c_rojo"], bg_color=colores["c_amarilloP"], fg_color=colores["c_amarillob"], border_color=colores["c_amarilloL"], corner_radius=10, width=556, height=35)

        self.emb_entr = CTkEntry(registro_frame, placeholder_text= " Si/No", font= ('Advent Pro Bold', 16),placeholder_text_color=colores["c_rojo"], bg_color=colores["c_amarilloP"], fg_color=colores["c_amarillob"], border_color=colores["c_amarilloL"], corner_radius=10, width=310, height=35)
        self.emb_entr.place(x=580, y=575)

        self.bt_guardar_r = CTkButton(registro_frame, text="Guardar", bg_color=colores["c_amarilloP"], fg_color= colores["c_azulO"], hover_color=colores["c_azulM"], font=('Advent Pro Bold',18), text_color=colores["c_blanco"], width=110, height=40, command = self.llenar_datos)

        self.bt_borrar_r = CTkButton(registro_frame, text="Borrar", bg_color=colores["c_amarilloP"], fg_color= colores["c_rojoc"], hover_color=colores["c_vinotinto"], font=('Advent Pro Bold',18), text_color=colores["c_blanco"], width=110, height=40, command = self.limpiar_clientes)

        self.bt_guardar_h= CTkButton(registro_frame, text="Guardar", bg_color=colores["c_amarilloP"], fg_color= colores["c_azulO"], hover_color=colores["c_azulM"], font=('Advent Pro Bold',18), text_color=colores["c_blanco"], width=110, height=50, command = self.llenar_historial)

        self.bt_borrar_h = CTkButton(registro_frame, text="Borrar", bg_color=colores["c_amarilloP"], fg_color= colores["c_rojoc"], hover_color=colores["c_vinotinto"], font=('Advent Pro Bold',18), text_color=colores["c_blanco"], width=110, height=50, command= self.limpiar_historial)

        self.reg_lab.place(x=350, y=5)
        self.nom_ent.place(x=15,y=70)
        self.apel_ent.place(x=257,y=70)
        self.ci_ent.place(x=500,y=70)
        self.edad_ent.place(x=742,y=70)

        self.fech_ent.place(x=15,y=128)
        self.gen_ent.place(x=162,y=128)
        self.dir_ent.place(x=292,y=128)
        self.ocup_ent.place(x=575,y=128)

        self.telf_ent.place(x=15,y=183)
        self.telf_em_ent.place(x=295,y=183)
        self.correo_ent.place(x=575,y=183)

        self.hist_label.place(x=345,y=257)
        self.alt_ent.place(x=15,y=320)
        self.peso_ent.place(x=135,y=320)
        self.deport_ent.place(x=255,y=320)

        self.medic_ent.place(x=490, y=320)

        self.enfCro_lab.place(x=15,y=355)
        self.enfCro_ent.place(x=15,y=385)
        self.enfCro_c_ent.place(x=125, y=385)

        self.aler_lab.place(x=15,y=420)
        self.aler_entr.place(x=15,y=450)
        self.aler_c_entr.place(x=125,y=450)

        self.acci_lab.place(x=15,y=485)
        self.acci_entr.place(x=15,y=515)
        self.acci_c_entr.place(x=125,y=515)

        self.prob_g_entr.place(x=15,y=575)

        self.bt_guardar_r.place(x=650, y=223)
        self.bt_borrar_r.place(x=767,y=223)

        self.bt_guardar_h.place(x=727,y=380)
        self.bt_borrar_h.place(x=727,y=440)

    def setRegistro(self, nom, apel, ci, edad, fechaN, dir, gen, ocup, correo, telf, telfop, alt, peso, enfCro, enfCroC, medic, alerg, alergC, acci, acciC, deport, probG, emb):
        self.nom_ent.insert(0, nom)
        self.apel_ent.insert(0, apel)
        self.ci_ent.insert(0, ci)
        self.edad_ent.insert(0, edad)
        self.fech_ent.insert(0, fechaN)
        self.gen_ent.set(gen)
        self.dir_ent.insert(0, dir)
        self.ocup_ent.insert(0, ocup)
        self.telf_ent.insert(0, telf)
        self.telf_em_ent.insert(0, telfop)
        self.correo_ent.insert(0, correo)
        self.alt_ent.insert(0, alt)
        self.peso_ent.insert(0, peso)
        self.enfCro_ent.insert(0, enfCro)
        self.enfCro_c_ent.insert(0, enfCroC)
        self.medic_ent.insert(0, medic)
        self.aler_entr.insert(0, alerg)
        self.aler_c_entr.insert(0, alergC)
        self.acci_entr.insert(0, acci)
        self.acci_c_entr.insert(0, acciC)
        self.deport_ent.insert(0, deport)
        self.prob_g_entr.insert(0, probG)
        self.emb_entr.insert(0, emb)

    def setEmbarazo(self, embC):
        self.embarazo()
        self.emb_c_entr.insert(0, embC) 

    def botones_modifica(self, id):
        self.id_modificar = id
        self.bt_guardar_r.configure(command=self.modifica_registro)
        self.bt_guardar_h.configure(command=self.modifica_historial)
        
    def boton_modificar_embarazo(self, id):
        self.id_modificar = id
        self.bt_guardar_r.configure(command=self.modifica_registro)
        self.bt_guardar_h.configure(command=self.modifica_historial)
        self.bt_guardar_e.configure(command=self.modifica_embarazo)

    def modifica_registro(self):
        self.fecha = self.fech_ent.get()
        self.fecha_validar = datetime.strptime(self.fecha, "%Y-%m-%d").date()
        self.genero = self.gen_ent.get().title()
        cedula = self.ci_ent.get()
        email = self.correo_ent.get()
        telefono = self.telf_ent.get()
        telefono_em = self.telf_em_ent.get()
        edad = self.edad_ent.get()

        if not val_ced.validate_ced(cedula):
            messagebox.showerror("Registros", 'Cedula solo puede contener numeros, un máximo de 8')
            
        if not val_email.validate_em(email):
            messagebox.showerror("Registros", 'El correo debe contener el caracter especial @ y el dominio (.com)')
            
        if not Val_num.validar_num(telefono) or not Val_num.validar_num(telefono_em):
            messagebox.showerror("Registros", 'Ambos telefonos deben contener solo numeros, un máximo de 12')
        
        if not Val_num.validar_num(edad):
            messagebox.showerror("Registros", 'La edad solo puede contener numeros')
 
        if val_ced.validate_ced(cedula) and val_email.validate_em(email) and Val_num.validar_num(telefono) and Val_num.validar_num(telefono_em) and Val_num.validar_num(edad):
            try:
                a.modificar_cliente(self.id_modificar, self.nom_ent.get(), self.apel_ent.get(),self.ci_ent.get(), self.edad_ent.get(), self.fecha_validar, self.dir_ent.get(), self.genero, self.ocup_ent.get(), self.correo_ent.get(), self.telf_ent.get(), self.telf_em_ent.get())
                messagebox.showinfo("Modificar", 'Registro modificado correctamente.')
            except Exception as exc:
                messagebox.showerror("Error", f"Error: {exc}")
        
    def modifica_historial(self):
        self.enfermedad = self.enfCro_ent.get().lower()
        self.alergia = self.aler_entr.get().lower()
        self.accidente = self.acci_entr.get().lower()
        self.deporte = self.deport_ent.get().lower()
        self.embarazo_e = self.emb_entr.get().lower()
        alturam = self.alt_ent.get()
        pesom = self.peso_ent.get()
       
        if not val_numdec.validate_numeroDecimal(alturam):
            messagebox.showerror("Registros", 'La altura solo puede contener numeros decimales escritos con punto (.)')
        
        if not val_numdec.validate_numeroDecimal(pesom):
            messagebox.showerror("Registros", 'Peso solo puede contener numeros decimales escritos con punto (.)')
        
        if val_numdec.validate_numeroDecimal(alturam) and val_numdec.validate_numeroDecimal(pesom):
            try:
                a.modificar_historial(self.id_modificar, self.alt_ent.get(), self.peso_ent.get(), self.enfermedad, self.enfCro_c_ent.get(), self.medic_ent.get(), self.alergia, self.aler_c_entr.get(),self.accidente,self.acci_c_entr.get(), self.deporte, self.prob_g_entr.get(), self.embarazo_e)
                messagebox.showinfo("Modificar", 'Historial de cliente modificado correctamente.')
            except Exception as exc:
                messagebox.showerror("Error", f"Error: {exc}")

    def modifica_embarazo(self):
        self.fecha_emb = self.emb_c_entr.get()
        self.fecha_emb_valid = datetime.strptime(self.fecha_emb, "%Y-%m-%d").date()
        try:
            a.modificar_embarazo(self.id_modificar, self.fecha_emb_valid)
            messagebox.showinfo("Modificar", 'Registro modificado correctamente.')
        except Exception as exc:
            messagebox.showerror("Error", f"Error: {exc}")
