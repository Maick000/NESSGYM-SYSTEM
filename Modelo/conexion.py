from Modelo.operaciones import Iniciar

validate = Iniciar()

class access():
    def __init__(self):
        pass

    def consult(self, user, password):
        response = validate.verifica_usuario(f"SELECT idUsuario FROM Usuario WHERE nombre_usuario= BINARY '{user}' AND contraseña= BINARY '{password}'")

        if response:
            return response
        else:
            return (False)