from vista.menu import callMenu
from controlador.servicios import servicesMenu
import os
if __name__ == "__main__":
    print('ruta1', os.getcwd())
    while True:
        opcion = callMenu()
        print("esta es la opcion", opcion)
        servicesMenu(opcion)
        break
