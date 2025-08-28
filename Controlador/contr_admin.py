from Vista.VENT import Ventana
from Vista.MENUINI1 import MenuInicio_Admin
from Vista.INS1 import Instrucciones


def inicio_admin():
    root = Ventana()
    menu = MenuInicio_Admin(root)
    ins = Instrucciones()
    ins.ventInstrucciones(root)
    root.mainloop()
