from Vista.VENT import Ventana
from Vista.MENUINI1 import MenuInicio
from Vista.INS1 import Instrucciones


def inicio_user():
    root = Ventana()
    menu = MenuInicio(root)
    ins = Instrucciones()
    ins.ventInstrucciones(root)
    root.mainloop()
