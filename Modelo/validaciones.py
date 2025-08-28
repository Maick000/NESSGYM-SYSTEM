import re

class Username():
    def __init__(self):
        pass

    def validate_user(self, user):
        code = r'^[a-z0-9_-]{3,16}$'
        return re.match(code, user)

class Password():
    def __init__(self):
        pass

    def validate_pas(self, password):
        code = r'^(?=.*[A-Z])(?=.*[a-z])(?=.*\d)(?=.*[$#@!*%])[A-Za-z\d$#@!*%]{8,16}$'
        return re.match(code, password)
    
class Email():
    def __init__(self):
        pass

    def validate_em(self, email):
        code = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,6}$'
        return re.match(code, email)
    
class Numerico():
    def __init__(self):
        pass

    def validar_num(self,num):
        code = r'^\d+$'
        return re.match(code, num)

class Cedula():
    def __init__(self):
        pass

    def validate_ced(self, ci):
        code = r'^\d{7,8}$'
        return re.match(code, ci)
    
class NumericoDecimal():
    def __init__(self):
            pass

    def validate_numeroDecimal(self, numd):
        code= r'^\d+(\.\d+)$'
        return re.match(code, numd)
    
class Tarjeta():
    def __init__(self) -> None:
        pass

    def validate_tarjeta(self, tarjeta):
        code = r'^\d{13,20}$'
        return re.match(code, tarjeta)

class NombreApel():
    def __init__(self) -> None:
        pass

    def validate_nom(self, nom):
        code = r'^[a-zA-ZáéíóúüñÑ\s]{3,45}$'
        return re.match(code, nom)

    def validate_apellido(self, apel):
        code = r'^[a-zA-ZáéíóúüñÑ\s]{3,55}$'
        return re.match(code, apel)
