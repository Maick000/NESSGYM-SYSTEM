import mysql.connector
from datetime import datetime, date
from dateutil.relativedelta import relativedelta
from Modelo.Meses import meses
import pandas as p
from dotenv import load_dotenv
import os

load_dotenv()

try:
        server= mysql.connector.connect(host = os.getenv("HOST"), 
                                        port = os.getenv("PORT"), 
                                        database = os.getenv("DATABASE"), 
                                        user = os.getenv("USER"), 
                                        password = os.getenv("PASSWORD"), 
                                        charset = os.getenv("CHARSET"))
        
except Exception as exc:
            print(exc)
            
class Iniciar():
    def __init__(self):
        pass

    def verifica_usuario(self, SQL):
        global server
        cursor = server.cursor()
        try:
            cursor.execute(SQL)
            return cursor.fetchall()
        except mysql.connector.Error as error:
            print("Error: {}".format(error))
        cursor.close()

class Registro():
    def __init__(self):
        pass
          
    def inserta_clientes(self, nombre_cliente, apellido_cliente, cedula_cliente, genero_cliente, edad_cliente, fecha_nacimiento_cliente, direccion_cliente, telefono_cliente, telefono_opcional_cliente, ocupacion_cliente, email_cliente):
        global server
        cursor = server.cursor(buffered=True)
        SQL = "INSERT INTO Cliente (nombre_cliente, apellido_cliente, cedula_cliente, genero_cliente, edad_cliente, fecha_nacimiento_cliente, direccion_cliente, telefono_cliente, telefono_opcional_cliente, ocupacion_cliente, email_cliente) VALUES ('{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}');".format(nombre_cliente, apellido_cliente, cedula_cliente, genero_cliente, edad_cliente, fecha_nacimiento_cliente, direccion_cliente, telefono_cliente, telefono_opcional_cliente, ocupacion_cliente, email_cliente) 
        ID = "SELECT LAST_INSERT_ID();"
        cursor.execute(SQL)
        cursor.execute(ID)
        row_comprove = cursor.rowcount
        server.commit()
        self.id_cliente = cursor.fetchone()
        self.id = self.id_cliente[0]
        cursor.close()
        return row_comprove

    def inserta_historial(self, altura_cliente, peso_cliente, enfermedad_cronica_cliente, enfermedad_cronica, mecicamento_cliente, alergias_cliente, tipo_de_alergia, accidente_patologia_cliente, accidente_patologia, deporte_cliente, problemas_cliente, caso_de_embarazo):
        global server
        cursor = server.cursor()
        SQL = "INSERT INTO Cliente_historial(id_historial_cliente, altura_cliente, peso_cliente, enfermedad_cronica_cliente, enfermedad_cronica, mecicamento_cliente, alergias_cliente, tipo_de_alergia, accidente_patologia_cliente, accidente_patologia, deporte_cliente, problemas_cliente, caso_de_embarazo) VALUES ('{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}')".format(self.id, altura_cliente, peso_cliente, enfermedad_cronica_cliente, enfermedad_cronica, mecicamento_cliente, alergias_cliente, tipo_de_alergia, accidente_patologia_cliente, accidente_patologia, deporte_cliente, problemas_cliente, caso_de_embarazo) 
        cursor.execute(SQL)
        row_comprove = cursor.rowcount
        server.commit()
        cursor.close()
        return row_comprove
    
    def inserta_embarazo(self, fecha_parto):
          global server
          cursor = server.cursor()
          SQL = "INSERT INTO Cliente_f(id_cliente, fecha_parto) VALUES ('{}', '{}')".format(self.id, fecha_parto)
          cursor.execute(SQL)
          row_comprove = cursor.rowcount
          server.commit()
          cursor.close()
          return row_comprove
    
    def inserta_pago(self, id, meses_cancelados, monto_cancelado, tipo_moneda, fecha_pago, tipo_pago, num_tarjeta, banco_pago):
        global server
        cursor = server.cursor()
        SQL = "INSERT INTO Pagos(idCliente, meses_cancelados, monto_cancelado, tipo_moneda, fecha_pago, tipo_pago, num_tarjeta, banco_pago) VALUES ('{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}')".format(id, meses_cancelados, monto_cancelado, tipo_moneda, fecha_pago, tipo_pago, num_tarjeta, banco_pago)
        cursor.execute(SQL)
        row_comprove = cursor.rowcount
        server.commit()
        cursor.close()
        return row_comprove

    def inserta_usuario(self, nombre_usuario, contraseña):
        global server
        cursor = server.cursor()
        SQL = "INSERT INTO Usuario(nombre_usuario, contraseña) VALUES ('{}', '{}')".format(nombre_usuario, contraseña)
        cursor.execute(SQL)
        row_comprove = cursor.rowcount
        server.commit()
        cursor.close()
        return row_comprove
    
class Eliminar():
    def __init__(self):
        pass

    def desactivar_registros(self, id_cliente, cedula_cliente):
        global server
        cursor = server.cursor(buffered=True)
        self.id_eliminar = id_cliente
        SQL = "UPDATE Cliente SET estado = 'Desactivo' WHERE idCliente = {} AND cedula_cliente = '{}'".format(self.id_eliminar, cedula_cliente)
        cursor.execute(SQL)
        row_comprove = cursor.rowcount
        server.commit()
        cursor.close()
        self.desactivar_historial()
        self.desactivar_embarazo()
        self.desactivar_pagos()
        return row_comprove
    
    def desactivar_historial(self):
        global server
        cursor = server.cursor()
        SQL = "UPDATE Cliente_historial SET estado = 'Desactivo' WHERE id_historial_cliente = '{}'".format(self.id_eliminar)
        cursor.execute(SQL)
        row_comprove = cursor.rowcount
        server.commit()
        cursor.close()
        return row_comprove
    
    def desactivar_embarazo(self):
        global server
        cursor = server.cursor()
        SQL = "UPDATE Cliente_f SET estado = 'Desactivo' WHERE id_cliente = {}".format(self.id_eliminar)
        cursor.execute(SQL)
        row_comprove = cursor.rowcount
        server.commit()
        cursor.close()
        return row_comprove
    
    def desactivar_pagos(self):
        global server
        cursor = server.cursor()
        SQL = "UPDATE Pagos SET estado = 'Desactivo' WHERE idCliente = {}".format(self.id_eliminar)
        cursor.execute(SQL)
        row_comprove = cursor.rowcount
        server.commit()
        cursor.close()
        return row_comprove
    
    def eliminar_registros(self, id_cliente, cedula_cliente):
        global server
        cursor = server.cursor()
        SQL = "DELETE FROM Cliente WHERE idCliente = {} AND cedula_cliente = '{}'".format(id_cliente, cedula_cliente)
        cursor.execute(SQL)
        row_comprove = cursor.rowcount
        server.commit()
        cursor.close()
        return row_comprove
    
    
    def eliminar_usuarios(self, id, user):
        global server
        cursor = server.cursor()
        SQL = "DELETE FROM Usuario WHERE idUsuario = {} AND nombre_usuario = '{}'".format(id, user)
        cursor.execute(SQL)
        row_comprove = cursor.rowcount
        server.commit()
        cursor.close()
        return row_comprove

class Consultar():
    def __init__(self):
        pass

    def __str__(self):
        datos=self.consultar_estado()        
        reg=""
        for row in datos:
            reg=reg + str(row) + "\n"
        return reg
    
    def consultar_id(self):
        global server
        cursor = server.cursor()
        SQL = "SELECT idCliente FROM Cliente"
        cursor.execute(SQL)
        registros = cursor.fetchall()
        cursor.close()
        return registros

    def consultar_estado(self):
         global server
         cursor = server.cursor()
         SQL = "SELECT * FROM Cliente WHERE estado = 'Activo'"
         cursor.execute(SQL)
         registros = cursor.fetchall()
         cursor.close()
         return registros
    
    def consultar_historial(self, id_cliente):
         global server
         cursor = server.cursor()
         SQL = "SELECT * FROM Cliente_historial WHERE estado = 'Activo' AND id_historial_cliente = '{}'".format(id_cliente)
         cursor.execute(SQL)
         registros = cursor.fetchall()
         cursor.close()
         return registros
    
    def consultar_embarazo(self, id_cliente):
         global server
         cursor = server.cursor()
         SQL = "SELECT * FROM Cliente_f WHERE estado = 'Activo' AND id_cliente = '{}'".format(id_cliente)
         cursor.execute(SQL)
         registros = cursor.fetchall()
         cursor.close()
         return registros
    
    def consultar_usuario(self): 
         global server
         cursor = server.cursor()
         SQL = "SELECT * FROM Usuario WHERE idUsuario > 1;"
         cursor.execute(SQL)
         registros = cursor.fetchall()
         cursor.close()
         return registros
    

class Inactivos():
    def __init__(self):
        pass

    def __str__(self):
        datos=self.consultar_inactivos()        
        reg=""
        for row in datos:
            reg=reg + str(row) + "\n"
        return reg

    def consultar_inactivos(self):
         global server
         cursor = server.cursor()
         SQL = "SELECT * FROM Cliente WHERE estado = 'Desactivo'"
         cursor.execute(SQL)
         registros = cursor.fetchall()
         cursor.close()
         return registros
    
    def activar_registros(self, id_cliente, cedula_cliente):
        global server
        cursor = server.cursor(buffered=True)
        self.id_activar = id_cliente
        SQL = "UPDATE Cliente SET estado = 'Activo' WHERE idCliente = {} AND cedula_cliente = '{}'".format(self.id_activar, cedula_cliente)
        cursor.execute(SQL)
        row_comprove = cursor.rowcount
        server.commit()
        cursor.close()
        self.activar_historial()
        self.activar_embarazo()
        self.activar_pago()
        return row_comprove

    def activar_historial(self):
        global server
        cursor = server.cursor()
        SQL = "UPDATE Cliente_historial SET estado = 'Activo' WHERE id_historial_cliente = {}".format(self.id_activar)
        cursor.execute(SQL)
        row_comprove = cursor.rowcount
        server.commit()
        cursor.close()
        return row_comprove
    
    def activar_embarazo(self):
        global server
        cursor = server.cursor()
        SQL = "UPDATE Cliente_f SET estado = 'Activo' WHERE id_cliente = {}".format(self.id_activar)
        cursor.execute(SQL)
        row_comprove = cursor.rowcount
        server.commit()
        cursor.close()
        return row_comprove
    
    def activar_pago(self):
        global server
        cursor = server.cursor()
        SQL = "UPDATE Pagos SET estado = 'Activo' WHERE idCliente = {}".format(self.id_activar)
        cursor.execute(SQL)
        row_comprove = cursor.rowcount
        server.commit()
        cursor.close()
        return row_comprove

class Actualizar():
    def __init__(self):
        pass

    def modificar_cliente(self, id, nombre, apellido, cedula, edad, fecha, direccion, genero, ocupacion, email, telefono, telefono_opcional):
        global server
        cursor = server.cursor()
        SQL = "UPDATE Cliente SET nombre_cliente='{}', apellido_cliente='{}', cedula_cliente='{}', edad_cliente = '{}', fecha_nacimiento_cliente = '{}', direccion_cliente= '{}', genero_cliente= '{}', ocupacion_cliente = '{}', email_cliente='{}', telefono_cliente='{}', telefono_opcional_cliente='{}' WHERE idCliente = {}".format(nombre, apellido, cedula, edad, fecha, direccion, genero, ocupacion, email, telefono, telefono_opcional, id)
        cursor.execute(SQL)
        row_comprove = cursor.rowcount
        server.commit()
        cursor.close()
        return row_comprove
    
    def modificar_historial(self, id, altura, peso, enfermedad, enfermedad_c, medicamento, alergias, alergia, accidente, accidente_p, deporte, problemas, embarazo):
        global server
        cursor = server.cursor()
        SQL = "UPDATE Cliente_historial SET altura_cliente='{}', peso_cliente='{}', enfermedad_cronica_cliente='{}', enfermedad_cronica='{}', mecicamento_cliente='{}', alergias_cliente='{}', tipo_de_alergia='{}', accidente_patologia_cliente='{}', accidente_patologia='{}', deporte_cliente='{}', problemas_cliente='{}', caso_de_embarazo='{}' WHERE id_historial_cliente = {}".format(altura, peso,enfermedad,enfermedad_c, medicamento,alergias,alergia,accidente, accidente_p,deporte,problemas,embarazo,id)
        cursor.execute(SQL)
        row_comprove = cursor.rowcount
        server.commit()
        cursor.close()
        return row_comprove
    
    def modificar_embarazo(self, id, fechaParto):
        global server
        cursor = server.cursor()
        SQL = "UPDATE Cliente_f SET fecha_parto='{}' WHERE id_cliente = {}".format(fechaParto, id)
        cursor.execute(SQL)
        row_comprove = cursor.rowcount
        server.commit()
        cursor.close()
        return row_comprove
    
class Pagos():
    def __init__(self):
        self.fecha_actual = date.today()
        mes_actual = self.fecha_actual.month
        self.year = self.fecha_actual.year
        self.fecha_mensual = datetime.strptime(f'{self.year}-{mes_actual}-01', '%Y-%m-%d').date()
        self.mes_adelantado = self.fecha_actual + relativedelta(months=1)
        self.mes_adelantado_2 = self.fecha_actual + relativedelta(months=2)
        self.mes_num = (self.fecha_actual.strftime('%m'))
        self.mes_num2 = (self.mes_adelantado.strftime('%m'))
        self.mes_num3 = (self.mes_adelantado_2.strftime('%m'))
        self.mes_palabra = meses[int(self.mes_num)]
        self.mes_2 = meses[int(self.mes_num2)]
        self.mes_3 = meses[int(self.mes_num3)]

    def __str__(self):
        datos=self.consulta_al_dia()        
        reg=""
        for row in datos:
            reg=reg + str(row) + "\n"
        return reg
    
    def consulta_al_dia(self):
        global server
        cursor = server.cursor()
        SQL = "SELECT c.nombre_cliente, c.apellido_cliente, c.cedula_cliente, c.telefono_cliente, p.monto_cancelado, p.fecha_pago FROM Pagos p RIGHT JOIN Cliente c ON p.idCliente = c.idCliente WHERE p.estado='Activo' AND YEAR(p.fecha_pago)={} AND (p.meses_cancelados = '{}' OR p.meses_cancelados ='{}' OR p.meses_cancelados = '{}');".format(self.year, self.mes_palabra, self.mes_2, self.mes_3)
        cursor.execute(SQL)
        registros = cursor.fetchall()
        cursor.close()
        return registros   

    def consulta_al_dia_repetidos(self):
        global server
        cursor = server.cursor()
        SQL = "SELECT nombre_cliente, apellido_cliente, cedula_cliente, telefono_cliente, monto_cancelado, fecha_pago FROM (SELECT c.nombre_cliente, c.apellido_cliente, c.cedula_cliente, c.telefono_cliente, p.monto_cancelado, p.fecha_pago, ROW_NUMBER() OVER (PARTITION BY p.idCliente ORDER BY p.fecha_pago DESC) AS n FROM Pagos p RIGHT JOIN Cliente c ON p.idCliente = c.idCliente WHERE p.estado = 'Activo' AND YEAR(p.fecha_pago)={} AND (p.meses_cancelados = '{}' OR p.meses_cancelados ='{}' OR p.meses_cancelados = '{}')) AS c2 WHERE n = 1;".format(self.year, self.mes_palabra, self.mes_2, self.mes_3)
        cursor.execute(SQL)
        registros = cursor.fetchall()
        cursor.close()
        return registros

    def verifica_repetidos_aldia(self):
            global server
            cursor = server.cursor(buffered=True)
            SQL = "SELECT p.idCliente, c.nombre_cliente, c.apellido_cliente FROM Pagos p RIGHT JOIN Cliente c ON p.idCliente = c.idCliente WHERE p.estado='Activo' AND YEAR(p.fecha_pago)={} AND (p.meses_cancelados = '{}' OR p.meses_cancelados ='{}' OR p.meses_cancelados = '{}');".format(self.year, self.mes_palabra, self.mes_2, self.mes_3)
            cursor.execute(SQL)
            registros = cursor.fetchall()
            datos = p.DataFrame(registros, columns= ['idCliente', 'nombre_cliente', 'apellido_cliente'])
            datos_duplicados = datos[datos.duplicated('idCliente')]
            cursor.close()
            if datos_duplicados.empty: 
                c1 = self.consulta_al_dia()
                return c1
            else:
                c2 = self.consulta_al_dia_repetidos()    
                return c2         
    
    def consulta_atrasados(self):
            global server
            cursor = server.cursor()
            SQL = "SELECT c.nombre_cliente, c.apellido_cliente, c.cedula_cliente, c.telefono_cliente, p.meses_cancelados, p.fecha_pago FROM Pagos p LEFT JOIN Cliente c ON p.idCliente = c.idCliente WHERE p.estado='Activo' AND c.idCliente NOT IN (SELECT idCliente FROM Pagos WHERE estado='Activo' AND YEAR(fecha_pago)={} AND (meses_cancelados = '{}' OR meses_cancelados ='{}' OR meses_cancelados = '{}'));".format(self.year, self.mes_palabra, self.mes_2, self.mes_3)
            cursor.execute(SQL)
            registros = cursor.fetchall()
            cursor.close()
            return registros

    def consulta_atrasados_repetidos(self):
        global server 
        cursor = server.cursor()
        SQL = "SELECT nombre_cliente, apellido_cliente, cedula_cliente, telefono_cliente, meses_cancelados, fecha_pago FROM (SELECT c.nombre_cliente, c.apellido_cliente, c.cedula_cliente, c.telefono_cliente, p.meses_cancelados, p.fecha_pago, ROW_NUMBER() OVER (PARTITION BY p.idCliente ORDER BY p.fecha_pago DESC) AS n FROM Pagos p LEFT JOIN Cliente c ON p.idCliente = c.idCliente WHERE p.estado='Activo' AND c.idCliente NOT IN (SELECT idCliente FROM Pagos WHERE estado='Activo' AND YEAR(fecha_pago)={} AND (meses_cancelados = '{}' OR meses_cancelados ='{}' OR meses_cancelados = '{}'))) AS c2 WHERE n = 1;".format(self.year, self.mes_palabra, self.mes_2, self.mes_3)
        cursor.execute(SQL)
        registros = cursor.fetchall()
        cursor.close()
        return registros

    def verifica_repetidos_atrasados(self):
        global server
        cursor = server.cursor(buffered=True)
        SQL = "SELECT p.idCliente, c.nombre_cliente, c.apellido_cliente FROM Pagos p LEFT JOIN Cliente c ON p.idCliente = c.idCliente WHERE p.estado='Activo' AND c.idCliente NOT IN (SELECT idCliente FROM Pagos WHERE estado='Activo' AND YEAR(fecha_pago)={} AND (meses_cancelados = '{}' OR meses_cancelados ='{}' OR meses_cancelados = '{}'));".format(self.year, self.mes_palabra, self.mes_2, self.mes_3)
        cursor.execute(SQL)
        registros = cursor.fetchall()
        datos = p.DataFrame(registros, columns= ['idCliente', 'nombre_cliente', 'apellido_cliente'])
        datos_duplicados = datos[datos.duplicated('idCliente')]
        cursor.close()
        if datos_duplicados.empty: 
            c1 = self.consulta_atrasados()
            return c1
        else:
            c2 = self.consulta_atrasados_repetidos() 
            return c2
    
    def consulta_meses(self, id):
        global server
        cursor = server.cursor()
        fecha_actual = self.fecha_actual
        meses_anteriores = fecha_actual + relativedelta(months=-3)
        SQL = "SELECT * FROM Pagos WHERE estado = 'Activo' AND idCliente = {} AND fecha_pago >= '{}' AND fecha_pago <= '{}';".format(id, meses_anteriores, fecha_actual)
        cursor.execute(SQL)
        registros = cursor.fetchall()
        cursor.close()
        return registros